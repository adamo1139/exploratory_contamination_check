from contextlib import chdir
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

import prepare_passages as p
import embed_passages as e
import judge_passages as j


class PassageTests(unittest.TestCase):
    def test_select_task_from_global_rankings(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            np.savez(root / 'qwen8.npz', ids=[[3, 4], [4, 3]],
                     scores=[[.9, .8], [.7, .6]], key='body', revision=e.MODELS['qwen8'][1])
            rows = np.array([1])
            ranks = j.rankings(root, 2, 2, 'body', ('qwen8',), 'task', rows)
            self.assertEqual([(a, b) for a, b, _ in j.pairs(ranks, rows)], [(2, 4), (2, 3)])
            with self.assertRaises(ValueError):
                j.rankings(root, 2, 2, 'wrong', ('qwen8',), 'task', rows)

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.db = sqlite3.connect(self.root / 'inventory.db')
        self.addCleanup(self.db.close)
        p.schema(self.db)
        self.bank = p.Inventory(self.db, 'eval')
        self.files = []
        for i, table in enumerate(
            [
                {'_id': ['1', '2'], 'text': ['q1', 'q2']},
                {'query-id': ['1', '2', '1'], 'corpus-id': ['a', 'a', 'b'], 'score': [1, 2, 0]},
                {'_id': ['a', 'b'], 'text': ['Hello  World', 'Other']},
            ]
        ):
            path = self.root / f'{i}.parquet'
            pq.write_table(pa.table(table), path)
            self.files.append([path])
        self.expected = {'1': 'q1', '2': 'q2'}

    def add(self, negatives=False):
        return p.add_board(self.bank, 'Example', 'en', self.expected, self.files, negatives)

    def test_manifest_keeps_query_files_and_count(self):
        task = 'StackOverflowDupQuestions'
        out = self.root / 'scan'
        with chdir(self.root):
            p.ROOT.mkdir(parents=True)
            wiki = Path('results/questions.json')
            wiki.write_text('[[], []]')
            other = p.ROOT / 'questions.json'
            other.write_text(
                json.dumps([[], [['en', task + '/' + q, t] for q, t in self.expected.items()]])
            )
            source = dict(
                repo='mteb/' + task,
                split='test',
                revision='rev',
                queries=['queries/test.parquet'],
                labels=['data/test.parquet'],
                sha256={},
            )
            manifest = dict(original=p.digest(wiki), sha256=p.digest(other), boards={task: source})
            (p.ROOT / 'manifest.json').write_text(json.dumps(manifest))
            with (
                patch.object(p, 'TRAIN_INPUT', manifest['original']),
                patch('huggingface_hub.HfApi') as api,
                patch.object(p, 'fetch', side_effect=self.files + [[]]),
                patch('sys.argv', ['prepare_passages.py', '--root', str(out), '--boards', task]),
            ):
                info = api.return_value.dataset_info.return_value
                info.sha = 'rev'
                info.siblings = [unittest.mock.Mock(rfilename='corpus/test.parquet')]
                p.main()
        board = json.loads((out / 'manifest.json').read_text())['boards'][task]
        self.assertEqual(board['queries'], 2)
        self.assertEqual(board['query_files'], source['queries'])
        self.assertEqual(board['references'], 2)

    def test_alignment(self):
        self.expected['1'] = 'changed'
        with self.assertRaisesRegex(ValueError, 'changed'):
            self.add()
        self.expected['1'] = 'q1'
        self.files[2] = []
        with self.assertRaisesRegex(ValueError, 'missing documents'):
            self.add()

    def test_distractors(self):
        self.assertEqual(self.add(True)['references'], 3)
        self.assertEqual(len(self.bank.docs), 2)

    def test_windows(self):
        raw = ('漢字🌏 test عáb ' * 500).encode()
        end = 0
        for start, text in p.windows(raw.decode()):
            part = text.encode()
            self.assertLessEqual(len(part), 1100)
            self.assertLessEqual(start, end)
            self.assertGreater(start + len(part), end)
            self.assertEqual(part, raw[start : start + len(part)])
            end = start + len(part)
        self.assertEqual(end, len(raw))

    def test_review(self):
        self.assertEqual(self.add()['references'], 2)
        self.assertEqual(len(self.bank.chunks), 1)
        f = self.root / 'chopper_demo' / 'ctx.jsonl'
        f.parent.mkdir()
        f.write_text(
            json.dumps(
                dict(
                    dataset='x',
                    row=4,
                    passages=[{'text': v} for v in ['hello world', 'hello world', 'other', '']],
                )
            )
            + '\n'
        )
        with patch.object(p, 'data_dir', return_value=self.root):
            self.assertEqual(p.training(self.db, [['unused', [['ctx.jsonl', 1, 'x', 4]]]]), 1)
        p.exact(self.db, self.root / 'exact.csv')
        with (self.root / 'exact.csv').open() as f:
            self.assertEqual([r['verbatim'] for r in csv.DictReader(f)], ['0', '0'])
        self.db.commit()
        (self.root / 'manifest.json').write_text(json.dumps(dict(eval_windows=1, train_windows=2)))
        texts, n, key = e.inputs(self.root)
        self.assertEqual(texts, [e.PREFIX + 'Hello  World', 'hello world', 'other'])
        for name, ids in zip(e.MODELS_USED, [[2, 3], [3, 2]]):
            np.savez(
                self.root / f'{name}.npz',
                ids=[ids],
                scores=[[0.9, 0.8]],
                key=key,
                revision=e.MODELS[name][1],
            )
        with self.assertRaises(ValueError):
            j.rankings(self.root, n, 2, 'stale')
        ranks = j.rankings(self.root, n, 2, key)
        self.assertEqual(
            [(a, b, r[0], r[2]) for a, b, r in j.pairs(ranks)], [(1, 2, 1, 2), (1, 3, 2, 1)]
        )

        def run(*args):
            with patch('sys.argv', ['judge_passages.py', '--root', str(self.root), *args]):
                j.main()

        answer = dict(
            choice='SAME', probabilities=dict(SAME=0.9, PARTIAL=0, DIFFERENT=0.1, UNCERTAIN=0)
        )
        with patch.object(
            j.j, 'post', return_value=dict(model=j.MODEL, answers=dict(equivalence=answer))
        ) as post:
            run('--preview')
            post.assert_not_called()
            run('--run', '--limit', '1')
            self.assertEqual(
                post.call_args.args[2]['state'],
                dict(passage_A='Hello  World', passage_B='hello world'),
            )
            run('--export')
            folder = next((self.root / 'bison').iterdir())
            for name, count in [('train_refs', 2), ('evaluation_refs', 2), ('review', 1)]:
                with (folder / (name + '.csv')).open() as f:
                    self.assertEqual(len(list(csv.DictReader(f))), count)
            with (folder / 'boards.csv').open() as f:
                row = next(csv.DictReader(f))
                self.assertEqual(
                    (row['same_queries'], row['same_corpus_ids'], row['pending_global']),
                    ('2', '1', '1'),
                )
            run('--run', '--workers', '2')
            run('--run')
            self.assertEqual(post.call_count, 2)

    def test_block_indices(self):
        path = self.root / 'x.npy'
        np.save(path, np.array([[3], [0], [2], [1]], dtype=np.float16))
        a, x, b, y = next(e.blocks([(path, [3, 0, 2, 1])], 2))
        np.testing.assert_array_equal(a, [0, 1])
        np.testing.assert_array_equal(b, [3, 2])
        np.testing.assert_array_equal(a, x[:, 0])
        np.testing.assert_array_equal(b, y[:, 0])


class BodyTests(unittest.TestCase):
    def test_title_and_query_group(self):
        import compare_passage_bodies as b

        with tempfile.TemporaryDirectory() as tmp, sqlite3.connect(':memory:') as db:
            p.schema(db)
            ev = p.Inventory(db, 'eval')
            tr = p.Inventory(db, 'train')
            for lang, text in [('en', 'This is a body.'), ('sr', 'This is another body.')]:
                db.execute(
                    "INSERT INTO evaluation VALUES(?, 'example', ?, 'q', 'c', 1)",
                    (ev.add(text), lang),
                )
            for tid, text in enumerate(
                [
                    'Title\nThis is a body.',
                    'Title\nTHIS IS A BODY. ',
                    'Other\nThis is another body!',
                    'Unrelated\nThis is a body. More.',
                ]
            ):
                db.execute("INSERT INTO train VALUES(?,?, 'file', 1, 0)", (tr.add(text), tid))
            b.report(
                db,
                Path(tmp),
                {('example', 'en', 'q', 0): 'Equivalent', ('example', 'sr', 'q', 2): 'Retained'},
            )
            with open(Path(tmp) / 'body_summary.csv') as f:
                self.assertEqual(list(csv.reader(f))[1][2:], ['2', '1', '1', '2', '1'])
            with open(Path(tmp) / 'body_matches.csv') as f:
                self.assertCountEqual(
                    [r['match'] for r in csv.DictReader(f)],
                    ['verbatim', 'normalized', 'word_tokens'],
                )

    def test_symmetric_rebuild(self):
        import prepare_body_passages as b

        self.assertEqual(b.body_start('An opening sentence.\nMore text', False), 0)
        self.assertEqual(b.body_start('Title\n  ', True), 0)
        self.assertEqual(b.body_start('<src>en</src>\nText', False), 14)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            db = sqlite3.connect(root / 'inventory.db')
            p.schema(db)
            p.Inventory(db, 'eval').add('Same text')
            bank = p.Inventory(db, 'train')
            for i, text in enumerate(
                ['Žlutý\nSame text', 'Other\nSame text', 'An opening sentence.\nMore text']
            ):
                db.execute(
                    "INSERT INTO train VALUES(?,?, 'file', ?, 0)", (bank.add(text), i, i + 1)
                )
            groups = [
                ['q', [['file', i + 1, source, i]]]
                for i, source in enumerate(['hpq', 'hotpot', 'triviaqa'])
            ]
            meta = b.rebuild(db, dict(eval_windows=1), groups)
            self.assertEqual(meta['train_windows'], 2)
            self.assertEqual(
                db.execute('SELECT byte_start FROM locations WHERE doc=2').fetchone()[0],
                len('Žlutý\n'.encode()),
            )
            self.assertEqual(
                db.execute('SELECT count(*) FROM locations WHERE chunk=2').fetchone()[0], 2
            )
            db.commit()
            db.close()
            (root / 'manifest.json').write_text(json.dumps(meta))
            texts, n, key = e.inputs(root)
            self.assertEqual(texts, ['Same text', 'Same text', 'An opening sentence. More text'])
