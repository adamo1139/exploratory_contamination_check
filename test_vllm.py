import csv
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

import numpy as np
import judge_pairs as j
from serve_judge import commands, replica_env
from evaluate_matches import export


class LocalJudgeTests(unittest.TestCase):
    def test_union_resume_and_export(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            train = [[str(i), []] for i in range(8)]
            queries = [['de', 'q0', 'Test'], ['en', 'q0', 'Test']]
            (root / 'questions.json').write_text(json.dumps([train, queries]))
            for model, offset in [('kalm12', 0), ('qwen8', 3)]:
                np.savez(
                    root / f'{model}_top20.npz',
                    ids=np.tile(np.arange(5) + offset, (2, 1)),
                    scores=np.tile(np.arange(5)[::-1] / 5, (2, 1)),
                )
            tasks = list(j.pending(root, j.MODEL, {}))
            self.assertEqual(len(tasks), 8)
            db = sqlite3.connect(':memory:')
            self.addCleanup(db.close)
            db.execute('create table verdicts (key text primary key, label text)')
            servers = []

            def answer(base, model, item):
                servers.append(base)
                key, row = item
                return key, 'SAME' if row['train_id'] == 3 else 'DIFFERENT'

            with patch.object(j, 'call', side_effect=answer):
                j.submit(iter(tasks), db, ['a', 'b'], j.MODEL, 2)
            self.assertCountEqual(servers, list('abababab'))
            done = dict(db.execute('select * from verdicts'))
            self.assertEqual(list(j.pending(root, j.MODEL, done)), [])
            result = export(root, root, j.MODEL, done)
            self.assertEqual(result['matched_queries'], 2)
            self.assertEqual(result['distinct_query_train_pairs'], 16)
            with (root / 'review.csv').open() as stream:
                rows = list(csv.DictReader(stream))
            self.assertEqual(len(rows), 2)
            self.assertEqual((rows[0]['kalm12_rank'], rows[0]['qwen8_rank']), ('4', '1'))

    def test_server_layout(self):
        launches = list(commands())
        self.assertEqual([devices for devices, _, _ in launches], ['0,1,2,3', '4,5,6,7'])
        self.assertEqual(j.JUDGE_CONCURRENCY, 512)
        for port, (devices, cmd, _) in enumerate(launches, 8000):
            self.assertEqual(
                replica_env(devices),
                dict(CUDA_VISIBLE_DEVICES=devices, NCCL_P2P_LEVEL='SYS', VLLM_SKIP_P2P_CHECK='1'),
            )
            self.assertIn(j.MODEL, cmd)
            self.assertIn('W8A8', j.MODEL)
            for option, value in [
                ('--port', str(port)),
                ('--tensor-parallel-size', '1'),
                ('--pipeline-parallel-size', '4'),
                ('--max-num-seqs', '256'),
            ]:
                self.assertEqual(cmd[cmd.index(option) + 1], value)

    def test_api_contract(self):
        with patch.object(j.LOCAL, 'session', create=True) as session:
            response = session.post.return_value
            response.status_code = 200
            choice = {'finish_reason': 'stop', 'message': {'content': 'DIFFERENT'}}
            response.json.return_value = {'model': j.MODEL, 'choices': [choice]}
            item = ('k', dict(test_question='a', train_question='b'))
            self.assertEqual(j.call('test', j.MODEL, item), ('k', 'DIFFERENT'))
            self.assertFalse(
                session.post.call_args.kwargs['json']['chat_template_kwargs']['enable_thinking']
            )
            choice['finish_reason'] = 'length'
            with self.assertRaises(ValueError):
                j.call('test', j.MODEL, item)
