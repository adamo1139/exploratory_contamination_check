"""Embed only the nine additional boards and search the original Chopper vector bank."""

import argparse
import json
import os

import numpy as np
from audit_stages import data_dir, model_cache
from embed_questions import MODELS, INSTRUCTION, distributed_embeddings, gpu_groups, search
from prepare_mteb import ROOT, TRAIN_INPUT, digest


def inputs(root, model):
    spec = json.loads((root / 'manifest.json').read_text())
    path = root / 'questions.json'
    if spec['original'] != TRAIN_INPUT or digest(path) != spec['sha256']:
        raise ValueError('Prepared input changed. Check the original training order.')
    _, queries = json.loads(path.read_text())
    source = data_dir() / 'vectors' / f'{model}.npy'
    vectors = np.load(source, mmap_mode='r')
    n = spec['training_rows']
    if vectors.ndim != 2 or len(vectors) != n + spec['wiki_rows'] or vectors.dtype != np.float16:
        raise ValueError(f'Unexpected Wikipedia vector cache: {source}')
    return [INSTRUCTION + q for _, _, q in queries], vectors[:n]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    models = {MODELS[n][0]: n for n in ('qwen8', 'kalm12')}
    parser.add_argument('--model', choices=models, required=True)
    parser.add_argument('--batch', type=int, default=16)
    parser.add_argument('--check', action='store_true', help='Only check local inputs, no GPU use')
    args = parser.parse_args()
    if args.batch < 1:
        parser.error('Batch size must be positive')
    model = models[args.model]
    texts, original = inputs(ROOT, model)
    print(args.model, 'queries', len(texts), 'Chopper training vectors', original.shape, flush=True)
    if args.check:
        return
    os.environ.setdefault('USE_TF', '0')
    os.environ.setdefault('TOKENIZERS_PARALLELISM', 'false')
    os.environ.setdefault('HF_HOME', str(data_dir() / 'hf'))
    import torch

    groups = gpu_groups(model, torch.cuda.device_count(), os.getenv('CUDA_VISIBLE_DEVICES'))
    print('GPU assignments:', ' | '.join(groups), flush=True)
    new = distributed_embeddings(
        model, groups, texts, args.batch, data_dir() / 'mteb', model_cache()
    )
    if new.shape != (len(texts), original.shape[1]):
        raise ValueError('Embedding dimension mismatch')
    # Only training rows from the cached FP16 matrix. Renormalize after promotion.
    bank = torch.tensor(original, device='cuda:0', dtype=torch.float32)
    bank = torch.nn.functional.normalize(bank, dim=1)
    scores, ids = search(torch.from_numpy(new).to('cuda:0'), bank)
    if not np.isfinite(scores).all():
        raise ValueError('Invalid similarities')
    tmp = ROOT / f'{model}_top20.part.npz'
    np.savez(tmp, scores=scores, ids=ids)
    tmp.replace(ROOT / f'{model}_top20.npz')
    print('Saved rankings in', ROOT)


if __name__ == '__main__':
    main()
