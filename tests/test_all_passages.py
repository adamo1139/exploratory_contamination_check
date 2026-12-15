import csv
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch
import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq

import embed_passages as e
import prepare_all_passages as a
import prepare_passages as p
import judge_passages as j
import compare_passage_bodies as b


class AllPassagesTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.new = self.root / 'all'
        self.new.mkdir()
        db = sqlite3.connect(self.root / 'inventory.db')
        p.schema(db)
        db.execute('CREATE TABLE removed_prefix(doc INTEGER PRIMARY KEY,byte_length INTEGER)')
        evals = p.Inventory(db, 'eval')
        train = p.Inventory(db, 'train')
        for q in ['a', 'b']:
            db.execute("INSERT INTO evaluation VALUES(?, 'task','en',?,?,1)", (evals.add(q), q, q))
        for i, t in enumerate(['a', 'negative', 'another', 'example']):
            db.execute("INSERT INTO train VALUES(?,?, 'file',1,0)", (train.add(t), i))
        db.commit()
        db.close()
        self.meta = dict(
            encoding='symmetric-body-v1',
            include_negatives=False,
            eval_windows=2,
            train_windows=4,
            boards={'task': dict(queries=2, references=2)},
        )
        (self.root / 'manifest.json').write_text(json.dumps(self.meta))
        self.files = []
        for i, table in enumerate(
            [
                {
                    'query-id': ['a', 'b', 'a', 'b'],
                    'corpus-id': ['a', 'b', 'b', 'x'],
                    'score': [1, 1, 0, 0],
                },
                {'_id': ['a', 'b', 'x', 'y'], 'text': ['a', 'b', 'negative', 'unjudged']},
                {'query-id': ['a', 'b'], 'corpus-ids': [['a', 'b', 'y'], ['b', 'x']]},
            ]
        ):
            path = self.root / f'{i}.parquet'
            pq.write_table(pa.table(table), path)
            self.files.append([path])
        self.db = sqlite3.connect(self.new / 'inventory.db')
        self.addCleanup(self.db.close)
        self.db.execute('ATTACH DATABASE ? AS base', (str(self.root / 'inventory.db'),))

    def extend(self):
        meta = a.extend(self.db, self.meta, lambda name, spec: ('task', 'en', self.files))
        self.db.commit()
        (self.new / 'manifest.json').write_text(json.dumps(meta))
        return meta

    def test_inventory(self):
        meta = self.extend()
        self.assertEqual(meta['eval_windows'], 4)
        self.assertEqual(meta['boards']['task']['unjudged_refs'], 1)
        self.assertEqual(meta['boards']['task']['negative_refs'], 2)
        self.assertEqual(self.db.execute('SELECT COUNT(*) FROM base.evaluation').fetchone()[0], 2)
        self.assertEqual(self.db.execute('SELECT COUNT(*) FROM evaluation').fetchone()[0], 5)
        self.assertEqual(
            self.db.execute('SELECT min(chunk) FROM locations JOIN train USING(doc)').fetchone()[0],
            5,
        )
        b.report(self.db, self.new, {})
        with (self.new / 'body_summary.csv').open() as f:
            rows = {r['positive']: r for r in csv.DictReader(f)}
        self.assertEqual(rows['any']['normalized'], '2')
        self.assertEqual(rows['0']['normalized'], '1')
        self.db.execute('CREATE TABLE verdicts(key TEXT PRIMARY KEY,label TEXT)')
        self.db.execute('ATTACH DATABASE ? AS inv', (str(self.new / 'inventory.db'),))
        for i in [1, 2, 4]:
            self.db.execute(
                'INSERT INTO verdicts VALUES(?,?)',
                (
                    f'{i}/5',
                    json.dumps(dict(choice='SAME', probabilities={'SAME': 1, 'PARTIAL': 0})),
                ),
            )
        self.db.commit()
        j.export(self.new, self.db, [(np.ones((4, 1)), np.full((4, 1), 5))])
        with (self.new / 'queries.csv').open() as f:
            self.assertEqual(
                list(csv.reader(f))[1][3:], ['1', '1', '1', '1', '0', '0', '0', '0', '1', '1']
            )

    def test_missing_corpus(self):
        self.files[1] = []
        with self.assertRaisesRegex(ValueError, 'missing candidate'):
            self.extend()

    def test_only_new_windows(self):
        self.extend()
        old, n, key = e.inputs(self.root)
        folder = self.root / 'vectors' / 'passage_fp16' / 'qwen8'
        folder.mkdir(parents=True)
        for blocks in e.partition(old, 2):
            for ids in blocks:
                path = e.checkpoint_path(folder, 'qwen8', 8, [old[i] for i in ids])
                np.save(path, np.array(ids, dtype=np.float16)[:, None])
        ids = np.array([[3, 4, 5, 6], [6, 5, 4, 3]])
        np.savez(
            self.root / 'qwen8.npz',
            ids=ids,
            scores=np.ones_like(ids),
            key=key,
            revision=e.MODELS['qwen8'][1],
        )

        def embed(model, groups, texts, *args, **kwargs):
            self.assertEqual(texts, ['negative', 'unjudged'])
            path = self.new / 'new.npy'
            np.save(path, np.array([[10], [11]], dtype=np.float16))
            return [(path, [0, 1])]

        def search(plan, count, k):
            self.assertEqual(count, 2)
            query, train = {}, {}
            for x, v, y, w in e.blocks(plan, count):
                query.update(zip(x, v[:, 0]))
                train.update(zip(y, w[:, 0]))
            self.assertEqual(query, {0: 10, 1: 11})
            self.assertEqual(train, {2: 2, 3: 3, 4: 4, 5: 5})
            return np.zeros_like(ids), ids[::-1]

        with (
            patch(
                'sys.argv',
                [
                    'embed_passages.py',
                    '--model',
                    'qwen8',
                    '--root',
                    str(self.new),
                    '--reuse',
                    str(self.root),
                    '--source-replicas',
                    '2',
                ],
            ),
            patch.object(e, 'gpu_groups', return_value=['0']),
            patch.object(e, 'distributed_embeddings', side_effect=embed),
            patch.object(e, 'search', side_effect=search),
        ):
            e.main()
        with np.load(self.new / 'qwen8.npz') as data:
            np.testing.assert_array_equal(data['ids'], np.vstack([ids, ids[::-1]]) + 2)
        texts, n, key = e.inputs(self.new)
        with self.assertRaisesRegex(ValueError, 'rankings'):
            e.reuse_plan(self.root, 'qwen8', 8, 2, texts[:-1] + ['wrong'], n, 2)

    def test_by_board_shared_windows_and_resume(self):
        import passage_boards
        from types import SimpleNamespace

        self.extend()
        self.db.execute("UPDATE evaluation SET task='first' WHERE cid='y'")
        self.db.execute(
            "INSERT INTO evaluation SELECT doc,'task',lang,'b',cid,0 FROM evaluation WHERE cid='y'"
        )
        self.db.commit()
        args = SimpleNamespace(root=self.new, model='qwen8', first=['first'])
        seen = []

        def embed(rows):
            seen.extend(rows)
            return []

        def search(plan, count, k):
            self.assertEqual(count, 1)
            self.assertEqual(plan, [('base', [-1, 1, 2, 3, 4])])
            return np.array([[0.9]]), np.array([[2 if len(seen) == 1 else 4]])

        def run():
            return passage_boards.run(
                args,
                ['negative', 'unjudged'],
                4,
                'key',
                [('base', [-1, 2, 3, 4, 5])],
                np.ones((2, 1)),
                np.array([[5], [6]]),
                embed,
                search,
                'rev',
            )

        _, ids = run()
        self.assertEqual(ids.tolist(), [[5], [6], [7], [5]])
        args.first = ['task']
        np.testing.assert_array_equal(run()[1], ids)
        self.assertEqual(seen, ['unjudged', 'negative'])
        with (self.new / 'boards/qwen8/first.csv').open() as f:
            row = next(csv.DictReader(f))
            self.assertEqual(row['role'], 'unjudged')
            self.assertEqual(row['training_window'], 'a')

    def test_only_one_board_qwen_then_bison(self):
        self.extend()
        self.db.execute("UPDATE evaluation SET task='other' WHERE cid='x'")
        self.db.execute(
            "INSERT INTO evaluation SELECT doc,'other',lang,qid,cid,score FROM evaluation WHERE cid='a'"
        )
        self.db.commit()
        prior = np.array([[3, 4, 5, 6], [4, 3, 5, 6]])
        args = ['--root', str(self.new), '--only', 'task']
        with (
            patch(
                'sys.argv',
                ['embed_passages.py', *args, '--model', 'qwen8', '--reuse', str(self.root)],
            ),
            patch.object(
                e, 'reuse_plan', return_value=([], np.ones_like(prior, dtype=float), prior + 2)
            ),
            patch.object(e, 'gpu_groups', return_value=['0']),
            patch.object(e, 'distributed_embeddings', return_value=[]) as embed,
            patch.object(e, 'search', return_value=(np.ones((1, 4)), np.array([[2, 3, 4, 5]]))),
        ):
            e.main()
            self.assertEqual(embed.call_args.args[2], ['unjudged'])
        self.assertFalse((self.new / 'qwen8.npz').exists())

        def judge(mode, *options):
            with patch('sys.argv', ['judge_passages.py', *args, '--qwen-only', mode, *options]):
                j.main()

        def response(base, endpoint, payload):
            labels = payload['questions']['equivalence']['criteria']
            self.assertEqual(set(labels), {'SAME', 'PARTIAL', 'DIFFERENT', 'UNCERTAIN'})
            choice = 'SAME' if payload['state']['passage_A'] == 'a' else 'PARTIAL'
            answer = dict(
                choice=choice, probabilities={label: float(label == choice) for label in labels}
            )
            return dict(model=j.MODEL, answers=dict(equivalence=answer))

        with patch.object(j.j, 'post', side_effect=response) as post:
            judge('--preview')
            post.assert_not_called()
            judge('--run', '--top-k', '3')
            self.assertEqual(post.call_count, 9)
            judge('--run')
            judge('--run')
            self.assertEqual(post.call_count, 12)
            judge('--export')
            judge('--run', '--top-k', '1')
            self.assertEqual(post.call_count, 12)
            judge('--export', '--top-k', '1')
        out = next((self.new / 'bison').iterdir()) / 'task' / 'qwen8'
        with (out / 'top1' / 'review.csv').open() as f:
            self.assertEqual([r['qwen8_rank'] for r in csv.DictReader(f)], ['1'] * 3)
        with (out / 'review.csv').open() as f:
            rows = list(csv.DictReader(f))
            self.assertEqual({r['eval_window'] for r in rows}, {'1', '2', '4'})
            self.assertTrue(all(not r['kalm12_rank'] for r in rows))
            self.assertEqual({r['p_PARTIAL'] for r in rows}, {'0.0', '1.0'})
        with (out / 'queries.csv').open() as f:
            hits = {
                r['qid']: (r['any_hit'], r['partial_hit'], r['union_hit'])
                for r in csv.DictReader(f)
            }
            self.assertEqual(hits, {'a': ('1', '1', '1'), 'b': ('0', '1', '1')})
        with (out / 'boards.csv').open() as f:
            positive = next(r for r in csv.DictReader(f) if r['relevant'] == '1')
            self.assertEqual(
                [positive[k] for k in ('same_queries', 'partial_queries', 'union_queries')],
                ['1', '1', '2'],
            )
        for name in ('evaluation_refs', 'queries', 'boards'):
            with (out / (name + '.csv')).open() as f:
                self.assertEqual({r['task'] for r in csv.DictReader(f)}, {'task'})

    def test_prepare_only_skips_unrelated_boards(self):
        spec = self.meta['boards']['task']
        self.meta['boards'] = {
            'HotpotQAHardNegatives': {},
            a.WIKI + '/en': spec,
            a.WIKI + '/nl': spec,
        }
        self.db.execute('UPDATE base.evaluation SET task=?', (a.WIKI,))
        self.db.execute(
            "INSERT INTO base.evaluation SELECT doc,task,'nl',qid,cid,score FROM base.evaluation"
        )
        self.db.execute(
            "INSERT INTO base.evaluation VALUES(1,'HotpotQAHardNegatives','en','z','z',1)"
        )
        self.db.commit()
        calls = []

        def loader(name, spec):
            task, lang = name.split('/')
            calls.append(name)
            return task, lang, self.files

        meta = a.extend(self.db, self.meta, loader, only=a.WIKI)
        self.assertEqual(calls, [a.WIKI + '/en', a.WIKI + '/nl'])
        self.assertEqual(list(meta['boards']), calls)
        self.assertEqual(
            self.db.execute('SELECT DISTINCT task FROM evaluation').fetchall(), [(a.WIKI,)]
        )
        self.assertEqual(self.db.execute('SELECT COUNT(*) FROM evaluation').fetchone()[0], 10)
        self.assertEqual(meta['base_eval_windows'], 2)
        self.assertEqual(meta['eval_windows'], 4)

    def test_prepare_unknown_task(self):
        with self.assertRaisesRegex(ValueError, 'No source boards'):
            a.extend(self.db, self.meta, only='typo')
