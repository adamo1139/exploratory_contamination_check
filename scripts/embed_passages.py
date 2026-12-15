"""Embed passage windows across CUDA replicas and stream exact top-k search on GPU."""

import argparse
import hashlib
import json
import os
import sqlite3

import numpy as np
from audit_stages import model_cache
from embed_questions import MODELS, distributed_embeddings, gpu_groups, partition, checkpoint_path
from pathlib import Path
from prepare_passages import DEFAULT

MODELS_USED = ('qwen8', 'kalm12')
PREFIX = (
    'Instruct: Retrieve passages containing the same specific information, '
    'including translations and paraphrases in any language.\nQuery: '
)


def inputs(root):
    meta = json.loads((root / 'manifest.json').read_text())
    n = meta['eval_windows']
    mode = meta.get('encoding', 'asymmetric-v1')
    if mode not in ('asymmetric-v1', 'symmetric-body-v1'):
        raise ValueError(f'Unsupported passage encoding: {mode}')
    texts = []

    with sqlite3.connect((root / 'inventory.db').resolve().as_uri() + '?mode=ro', uri=True) as db:
        for i, side, text in db.execute('SELECT id,side,text FROM chunks ORDER BY id'):
            if i != len(texts) + 1 or side != ('eval' if i <= n else 'train'):
                raise ValueError('Inventory order mismatch')
            if mode == 'symmetric-body-v1':
                text = ' '.join(text.split())
            elif side == 'eval':
                text = PREFIX + text
            texts.append(text)
    if not n or not meta['train_windows'] or len(texts) != n + meta['train_windows']:
        raise ValueError('Unexpected window counts')
    return texts, n, signature(texts, n)


def signature(texts, n):
    digest = hashlib.sha256()
    for text in texts:
        data = text.encode()
        digest.update(len(data).to_bytes(8, 'big'))
        digest.update(data)
    digest.update(str(n).encode())
    return digest.hexdigest()


def reuse_plan(source, model, batch, workers, texts, n, old):
    # Reconstruct the historical stripes, including mixed eval/train blocks.
    if not 0 < old <= n:
        raise ValueError('Missing base_eval_windows. Run scripts/prepare_all_passages.py first.')
    original = texts[:old] + texts[n:]
    with np.load(source / f'{model}.npz') as prev:
        ids, scores = prev['ids'], prev['scores']
        if (
            str(prev['key']) != signature(original, old)
            or str(prev['revision']) != MODELS[model][1]
            or ids.shape != (old, min(5, len(texts) - n))
            or scores.shape != ids.shape
            or ids.min() <= old
            or ids.max() > len(original)
            or not np.isfinite(scores).all()
        ):
            raise ValueError('Original rankings do not match this inventory')
    folder = source / 'vectors' / 'passage_fp16' / model
    plan = []
    for chunks in partition(original, workers):
        for indices in chunks:
            path = checkpoint_path(folder, model, batch, [original[i] for i in indices])
            if not path.is_file():
                raise ValueError(f'Missing {path}. Check original batch and replica count.')
            # Negative indices mark old eval rows, whose rankings are already known.
            if any(i >= old for i in indices):
                plan.append((path, [(n - old) + (i - old) if i >= old else -1 for i in indices]))
    return plan, scores, ids + (n - old)


def blocks(plan, n):
    for path, ids in plan:
        x = np.load(path, allow_pickle=False)
        if x.ndim != 2 or len(x) != len(ids) or x.dtype != np.float16:
            raise ValueError(f'Bad checkpoint {path}')
        ids = np.asarray(ids)
        query = (ids >= 0) & (ids < n)
        yield ids[query], x[query], ids[ids >= n], x[ids >= n]


def search(plan, n, k):
    import torch

    # Keep evaluation rows in host RAM. Stream training blocks twice to avoid
    # allocating an additional full training matrix during the merge.
    queries = None
    for ids, x, _, _ in blocks(plan, n):
        if queries is None:
            queries = np.empty((n, x.shape[1]), np.float16)
        queries[ids] = x
    best = torch.full((n, k), -torch.inf, device='cuda')
    indices = torch.zeros((n, k), dtype=torch.long, device='cuda')

    def send(x):
        return torch.nn.functional.normalize(
            torch.as_tensor(x, device='cuda', dtype=torch.float32), dim=1
        )

    pending = []
    for i, (_, _, ids, x) in enumerate(blocks(plan, n), 1):
        if len(ids):
            pending.append((ids, x))
        if (len(pending) < 64 and i < len(plan)) or not pending:
            continue
        labels = torch.as_tensor(np.concatenate([a for a, b in pending]) + 1, device='cuda')
        bank = send(np.concatenate([b for a, b in pending]))
        pending.clear()
        for start in range(0, n, 2048):
            sl = slice(start, start + 2048)
            vals, loc = (send(queries[sl]) @ bank.T).topk(min(k, len(bank)))
            joined = torch.cat([indices[sl], labels[loc]], dim=1)
            scores, order = torch.cat([best[sl], vals], dim=1).topk(k)
            indices[sl] = joined.gather(1, order)
            best[sl] = scores
        print('Search blocks', i, '/', len(plan), flush=True)
    if not torch.isfinite(best).all() or (indices <= n).any():
        raise ValueError('Invalid passage ranking')
    return best.cpu().numpy(), indices.cpu().numpy()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=DEFAULT)
    parser.add_argument('--model', choices=MODELS_USED, required=True)
    parser.add_argument('--batch', type=int, default=8)
    parser.add_argument('--reuse', type=Path, help='Completed symmetric positive-only run')
    parser.add_argument('--source-batch', type=int, default=8)
    parser.add_argument('--source-replicas', type=int)
    parser.add_argument('--check', action='store_true')
    parser.add_argument('--by-board', action='store_true')
    parser.add_argument('--first', nargs='+', default=[], help='Benchmarks to process first')
    parser.add_argument('--only', help='Search one task and stop, saving its complete top-k')
    a = parser.parse_args()
    if a.only:
        if a.first:
            parser.error('--only and --first are mutually exclusive')
        a.by_board = True
    if a.by_board and not a.reuse:
        parser.error('--by-board requires --reuse')
    if a.first and not a.by_board:
        parser.error('--first requires --by-board')
    if (
        a.batch < 1
        or a.source_batch < 1
        or (a.source_replicas is not None and a.source_replicas < 1)
    ):
        parser.error('Positive batch size required')
    texts, n, key = inputs(a.root)
    print(n, 'evaluation windows and', len(texts) - n, 'training windows')
    old = 0
    base = []
    if a.reuse:
        old = json.loads((a.root / 'manifest.json').read_text()).get('base_eval_windows', 0)
        replicas = a.source_replicas or (8 if a.model == 'qwen8' else 4)
        base, prior_scores, prior_ids = reuse_plan(
            a.reuse, a.model, a.source_batch, replicas, texts, n, old
        )
        print('Reusing', old, 'rankings and', len(texts) - n, 'training vectors')
    pending = texts[old:n] if a.reuse else texts
    k = min(5, len(texts) - n)
    del texts
    print(
        'Inventory rows before task selection:' if a.only else 'Embedding rows:',
        len(pending),
        'FP16 GiB per 4096 dimensions:',
        round(len(pending) * 8192 / 2**30, 2),
    )
    if a.check:
        return

    def embed(rows):
        os.environ.setdefault('USE_TF', '0')
        os.environ.setdefault('TOKENIZERS_PARALLELISM', 'false')
        import torch

        groups = gpu_groups(a.model, torch.cuda.device_count(), os.getenv('CUDA_VISIBLE_DEVICES'))
        print('GPU assignments', groups, flush=True)
        return distributed_embeddings(
            a.model, groups, rows, a.batch, a.root, model_cache(), passage_blocks=True
        )

    if a.by_board:
        import passage_boards

        scores, ids = passage_boards.run(
            a, pending, n, key, base, prior_scores, prior_ids, embed, search, MODELS[a.model][1]
        )
        if a.only:
            return
    elif pending:
        plan = embed(pending)
        del pending
        scores, ids = search(plan + base, n - old, k)
        if old:
            scores = np.concatenate([prior_scores, scores])
            ids = np.concatenate([prior_ids, ids + old])
    else:
        scores, ids = prior_scores, prior_ids
    tmp = a.root / f'{a.model}.part.npz'
    np.savez(tmp, scores=scores, ids=ids, key=key, revision=MODELS[a.model][1])
    tmp.replace(a.root / f'{a.model}.npz')


if __name__ == '__main__':
    main()
