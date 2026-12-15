import csv
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from next_wikipedia import prepare
from snapshot_wikipedia import records


class ReviewQueueTests(unittest.TestCase):
    def test_resume_preserves_batch_positions(self):
        def write(path, rows):
            with path.open('w', newline='') as stream:
                writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
                writer.writeheader()
                writer.writerows(rows)

        with TemporaryDirectory() as folder:
            previous, current = (Path(folder) / name for name in ('old', 'new'))
            for root, done in [(previous, 1), (current, 3)]:
                root.mkdir()
                (root / 'status.json').write_text(json.dumps(
                    dict(run='a', total=3, k=5, done=done)))
            rows = [dict(eval_window=i, train_window=5, choice='SAME', eval_text='x',
                         train_text='y', review='SAME', reason='match') for i in range(3)]
            write(previous / 'adjudication.csv', rows[:1])
            write(current / 'review.csv', rows)
            prepare(current, previous)
            delta = current / 'delta'
            queue = delta / 'pending.csv'
            initial = queue.read_bytes()
            decisions = list(records(delta / 'review.csv'))
            decisions[1].update(review='DIFFERENT', reason='different entity')
            write(delta / 'review.csv', decisions)
            prepare(current, previous)
            self.assertEqual(queue.read_bytes(), initial)
            self.assertEqual(list(records(delta / 'review.csv')), decisions)
            self.assertEqual(list(records(delta / 'remaining.csv')), decisions[2:])
