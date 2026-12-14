import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np

import embed_questions as e


class EmbeddingTests(unittest.TestCase):
    def test_device_groups(self):
        self.assertEqual(e.gpu_groups('qwen8', 8, None), list('01234567'))
        self.assertEqual(e.gpu_groups('kalm12', 8, None), ['0,1', '2,3', '4,5', '6,7'])
        self.assertEqual(e.gpu_groups('kalm12', 4, '7,3,6,2'), ['7,3', '6,2'])
        for count, mask in [(0, None), (3, None), (2, '0,0'), (2, '0')]:
            with self.assertRaises(SystemExit):
                e.gpu_groups('kalm12', count, mask)

    def test_query_instruction_and_order(self):
        texts = e.embedding_inputs(
            [('train', [])], [('fr', '1', 'test')], {'en': ['ref'], 'fr': ['ctrl']}
        )
        self.assertEqual(texts, ['train', e.INSTRUCTION + 'test', 'ref', e.INSTRUCTION + 'ctrl'])

    def test_balanced_partition(self):
        texts = ['a' * i for i in reversed(range(103))]
        parts = list(e.partition(texts, 8, size=4))
        rows = [[i for block in part for i in block] for part in parts]
        self.assertCountEqual([i for part in rows for i in part], range(len(texts)))
        self.assertEqual([len(part) for part in rows], [13] * 7 + [12])
        for stripe in zip(*rows):
            self.assertEqual(max(stripe) - min(stripe), 7)

    @patch('huggingface_hub.snapshot_download', return_value='/mock')
    @patch('torch.multiprocessing.spawn')
    def test_resume_and_global_order(self, spawn, download):
        texts = [str(i) + 'x' * (i % 7) for i in range(8201)]

        def simulate(worker, args, nprocs, join):
            jobs, model, snapshot, batch = args
            self.assertEqual(snapshot, '/mock')
            self.assertEqual(len(jobs), nprocs)
            for device, blocks in jobs:
                for path, block in blocks:
                    e.save_block(
                        path, np.array([[int(t.rstrip('x'))] for t in block], dtype=np.float32)
                    )

        spawn.side_effect = simulate
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            def run():
                return e.distributed_embeddings('qwen8', list('01234567'), texts, 16, root, root)

            np.testing.assert_array_equal(run()[:, 0], np.arange(len(texts)))
            self.assertEqual(spawn.call_args.kwargs['nprocs'], 8)
            download.assert_called_once()
            # Simulate a missing block and an interrupted write.
            path = next(root.rglob('*.npy'))
            path.rename(path.with_suffix('.part.npy'))
            np.testing.assert_array_equal(run()[:, 0], np.arange(len(texts)))
            self.assertEqual(spawn.call_args.kwargs['nprocs'], 1)
            spawn.reset_mock()
            download.reset_mock()
            np.testing.assert_array_equal(run()[:, 0], np.arange(len(texts)))
            spawn.assert_not_called()
            download.assert_not_called()
            texts[0] = '9'
            self.assertEqual(run()[0, 0], 9)
            spawn.assert_called_once()
