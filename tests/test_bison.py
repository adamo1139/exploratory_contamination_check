import csv
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch
import numpy as np

import judge_bison as b
import judge_pairs as j
import serve_bison as server
from compare_judges import compare


class TestBison(unittest.TestCase):
    def test_servers(self):
        launches = list(server.commands())
        self.assertEqual([x[0] for x in launches], ['0,1,2,3', '4,5,6,7'])
        for port, (_, cmd, _) in enumerate(launches, 8000):
            self.assertIn('baselabs/bison-1', cmd)
            for flag, value in [
                ('--pipeline-parallel-size', '4'),
                ('--tensor-parallel-size', '1'),
                ('--port', str(port)),
                ('--dtype', 'bfloat16'),
            ]:
                self.assertEqual(cmd[cmd.index(flag) + 1], value)

    def test_only_judge_cache(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            embed = root / 'models--Qwen--Qwen3-Embedding-8B'
            embed.mkdir()
            old = root / ('models--' + j.MODEL.replace('/', '--'))
            old.mkdir()
            server.remove_qwen(root)
            self.assertFalse(old.exists())
            self.assertTrue(embed.exists())
            old.symlink_to(embed)
            with self.assertRaises(SystemExit):
                server.remove_qwen(root)

    def test_full_union(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / 'questions.json').write_text(
                json.dumps(
                    [
                        [[str(i), []] for i in range(10)],
                        [['de', 'q', 'Frage'], ['en', 'q', 'Frage']],
                    ]
                )
            )
            for enc, offset in [('qwen8', 0), ('kalm12', 5)]:
                np.savez(
                    root / f'{enc}_top20.npz',
                    ids=np.tile(np.arange(5) + offset, (2, 1)),
                    scores=np.tile(np.arange(5)[::-1], (2, 1)),
                )

            def open_db(folder):
                folder.mkdir(parents=True)
                db = sqlite3.connect(folder / 'progress.sqlite')
                self.addCleanup(db.close)
                db.execute('create table verdicts(key text primary key,label text)')
                return db

            out = b.directory(root)
            db = open_db(out)

            # No Qwen checkpoint exists at scoring time.
            def post(base, route, payload):
                self.assertEqual(route, '/systemone')
                self.assertEqual(set(payload['state']), {'question_A', 'question_B'})
                label = 'SAME' if payload['state']['question_B'] == '3' else 'DIFFERENT'
                return dict(
                    model=b.MODEL,
                    answers=dict(
                        equivalence=dict(
                            choice=label, probabilities={l: float(l == label) for l in j.LABELS}
                        )
                    ),
                )

            tasks = j.pending(root, b.MODEL, set(), b.body)
            with patch.object(j, 'post', side_effect=post) as mock:
                j.submit(tasks, db, ['a', 'b'], b.MODEL, 2, request=b.request)
                self.assertEqual(mock.call_count, 10)
            done = dict(db.execute('select * from verdicts'))
            self.assertFalse(list(j.pending(root, b.MODEL, done, b.body)))
            qdb = open_db(j.output_dir(root, j.MODEL))
            qdb.executemany(
                'insert into verdicts values (?,?)',
                [(k, 'DIFFERENT') for k, _ in j.pending(root, j.MODEL, {})],
            )
            qdb.commit()
            summary = compare(root, 1, 123)
            self.assertEqual(summary['pairs'], 20)
            self.assertEqual(summary['qwen_rows_bison_columns']['DIFFERENT']['SAME'], 2)
            with (out / 'blind.csv').open() as stream:
                sample = list(csv.DictReader(stream))
            self.assertEqual(len(sample), 2)
            self.assertNotIn('qwen', sample[0])
            self.assertNotIn('bison', sample[0])
