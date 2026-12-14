from collections import Counter
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import validate_judge as v


class ValidationTests(unittest.TestCase):
    def test_cases_and_order(self):
        cases = v.load_cases()
        self.assertEqual(
            Counter(c['expected'] for c in cases), dict(SAME=32, DIFFERENT=32, UNCERTAIN=16)
        )
        with patch.object(v.judge, 'call', return_value=(1, 'DIFFERENT')) as call:
            rows = list(map(v.predict, enumerate(cases)))
        self.assertEqual(Counter(r['port'] for r in rows), {8000: 40, 8001: 40})
        self.assertEqual(call.call_count, 160)
        for i, case in enumerate(cases):
            forward, reverse = call.call_args_list[2 * i : 2 * i + 2]
            self.assertEqual(forward.args[0], reverse.args[0])
            a, b = case['test_question'], case['train_question']
            for request, left, right in [(forward, a, b), (reverse, b, a)]:
                self.assertEqual(request.args[2][1], dict(test_question=left, train_question=right))

    def test_metrics_and_isolation(self):
        rows = [
            dict(case, case_id=i, port=8000, forward=case['expected'], reverse=case['expected'])
            for i, case in enumerate(v.load_cases())
        ]
        next(r for r in rows if r['expected'] == 'DIFFERENT')['forward'] = 'SAME'
        with tempfile.TemporaryDirectory() as tmp, patch('builtins.print'):
            out = Path(tmp)
            v.report(rows, out)
            self.assertEqual({p.name for p in out.iterdir()}, {'verdicts.tsv', 'summary.json'})
            result = json.loads((out / 'summary.json').read_text())
            self.assertEqual(result['order_disagreements'], 1)
            self.assertEqual(result['forward']['same_precision'], 32 / 33)
            self.assertEqual(result['reverse']['accuracy'], 1)
            self.assertEqual(result['forward']['false_same'], 1)
