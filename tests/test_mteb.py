import csv
import json
from pathlib import Path
import tempfile
import sqlite3
import unittest
from unittest.mock import patch

import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq

import embed_mteb as e
import prepare_mteb as p
import evaluate_mteb as report
import judge_bison as b
import judge_pairs as j


class MTEBTests(unittest.TestCase):
    def test_t2_query_only_snapshot(self):
        shard = 'queries/dev-00000-of-00001.parquet'
        names = ['.gitattributes', 'README.md', shard]
        configs = [
            dict(config_name='queries', data_files=[dict(split='dev', path='queries/dev-*')])
        ]
        task = 'T2Reranking'
        self.assertEqual(p.select_files(names, 'dev', configs, task=task), ([shard], []))
        with self.assertRaises(ValueError):
            p.select_files(names, 'dev', configs, task='Other')
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / 'dev.parquet'
            ids = [f'dev_query{i}' for i in range(5908)]
            pq.write_table(pa.table({'_id': ids, 'text': ['问题'] * len(ids)}), path)
            rows = p.read_queries(task, [path], [])
            self.assertEqual(len(rows), 5908)
            self.assertEqual(rows[0], ['zh', 'T2Reranking/dev_query0', '问题'])
            with self.assertRaises(ValueError):
                p.read_queries('HotpotQAHardNegatives', [path], [])
            pq.write_table(pa.table({'_id': ids[:1], 'text': ['问题']}), path)
            with self.assertRaisesRegex(ValueError, 'expected 5908'):
                p.read_queries(task, [path], [])

    def test_dev_qrels_from_card(self):
        query = 'queries/dev-00000-of-00001.parquet'
        label = 'judgments/dev-00000-of-00001.parquet'
        names = [query, label, 'judgments/test.parquet', 'corpus/dev.parquet']
        configs = [
            dict(
                config_name='default',
                data_files=[
                    dict(split='dev', path='judgments/dev-*'),
                    dict(split='test', path='judgments/test.parquet'),
                ],
            )
        ]
        self.assertEqual(p.select_files(names, 'dev', configs), ([query], [label]))
        with self.assertRaises(ValueError):
            p.select_files(names, 'test', configs)
        with self.assertRaises(ValueError):
            p.select_files(names, 'dev', [dict(config_name='default', data_files={'dev': query})])

    def test_splits(self):
        names = [
            'queries/test-00000-of-00001.parquet',
            'queries/dev-00000-of-00001.parquet',
            'data/dev-00000-of-00001.parquet',
            'qrels/test.parquet',
            'corpus/dev.parquet',
        ]
        self.assertEqual(p.select_files(names, 'dev'), ([names[1]], [names[2]]))
        self.assertEqual(p.select_files(names, 'test'), ([names[0]], [names[3]]))
        self.assertEqual(len(p.BOARDS), 9)
        self.assertEqual(p.BOARDS['T2Reranking'][1], 'dev')
        self.assertIn('top_250', p.repository('HotpotQAHardNegatives'))
        with self.assertRaises(ValueError):
            p.select_files(names, 'train')

    def test_qrels_filter(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            q, qrels = root / 'queries.parquet', root / 'qrels.parquet'
            pq.write_table(pa.table({'id': [12, 15], 'text': ['Question?', 'unused']}), q)
            pq.write_table(pa.table({'query_id': ['12', '12']}), qrels)
            self.assertEqual(
                p.read_queries('HotpotQA-PLHardNegatives', [q], [qrels]),
                [['pl', 'HotpotQA-PLHardNegatives/12', 'Question?']],
            )
            pq.write_table(pa.table({'query_id': ['12', '16']}), qrels)
            with self.assertRaises(ValueError):
                p.read_queries('HotpotQA-PLHardNegatives', [q], [qrels])

    def test_nine_boards(self):
        with tempfile.TemporaryDirectory() as d:
            folder = Path(d)
            original = folder / 'original.json'
            root = folder / 'suite'
            train = [[str(i), [['file', 1, 'hpq' if i == 1 else 'rr_fr', i]]] for i in range(10)]
            p.write_json(original, [train, [['en', 'a', 'Wikipedia question']]])
            q, qrels = folder / 'queries.parquet', folder / 'qrels.parquet'
            pq.write_table(pa.table({'_id': ['test_query1'], 'text': ['1?']}), q)
            pq.write_table(pa.table({'query-id': ['test_query1']}), qrels)
            boards = {
                name: (lang, split, rev, 1) for name, (lang, split, rev, _) in p.BOARDS.items()
            }

            def fixture(name, cache):
                return dict(split=boards[name][1]), [q], [qrels]

            with patch.multiple(
                p,
                BOARDS=boards,
                ORIGINAL=original,
                TRAIN_INPUT=p.digest(original),
                ROOT=root,
                fetch=fixture,
            ):
                p.prepare()
            _, queries = json.loads((root / 'questions.json').read_text())
            self.assertEqual(len(set(x[1] for x in queries)), 9)
            (folder / 'vectors').mkdir()
            np.save(folder / 'vectors/qwen8.npy', np.ones((11, 3), dtype=np.float16))
            with (
                patch.object(e, 'data_dir', return_value=folder),
                patch.object(e, 'TRAIN_INPUT', p.digest(original)),
            ):
                texts, bank = e.inputs(root, 'qwen8')
                self.assertEqual(bank.shape, (10, 3))
                self.assertEqual(texts, [e.INSTRUCTION + '1?'] * 9)
            for name, start in [('qwen8', 0), ('kalm12', 3)]:
                np.savez(
                    root / f'{name}_top20.npz',
                    ids=np.tile(np.arange(5) + start, (9, 1)),
                    scores=np.tile(np.arange(5)[::-1] / 5, (9, 1)),
                )
            tasks = list(j.pending(root, b.MODEL, set(), b.body))
            self.assertEqual(len(tasks), 8)
            out = b.directory(root)
            out.mkdir(parents=True)
            with sqlite3.connect(out / 'progress.sqlite') as db:
                db.execute('create table verdicts(key text primary key,label text)')
                for key, row in tasks:
                    label = 'SAME' if row['train_id'] == 1 else 'DIFFERENT'
                    db.execute(
                        'insert into verdicts values (?,?)',
                        (
                            key,
                            json.dumps(
                                dict(
                                    choice=label,
                                    probabilities={
                                        choice: int(choice == label) for choice in j.LABELS
                                    },
                                )
                            ),
                        ),
                    )
            summary = report.evaluate(root)
            self.assertEqual(len(summary), 9)
            self.assertEqual(sum(r['pairs'] for r in summary), 72)
            self.assertTrue(
                all(
                    r['normalized_queries']
                    == r['flagged_queries']
                    == r['hotpot_source_queries']
                    == 1
                    for r in summary
                )
            )
            self.assertFalse((folder / 'bison').exists())
            with (out / 'pairs.csv').open() as f:
                self.assertEqual(len(list(csv.DictReader(f))), 72)
