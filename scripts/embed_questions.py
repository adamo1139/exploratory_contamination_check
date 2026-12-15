"""CUDA question retrieval and a separate, aligned translation-recovery experiment."""

import argparse
import csv
import hashlib
import json
import os
from pathlib import Path

import numpy as np

from audit_stages import data_dir, model_cache, require_embeddings

MODELS = {
    'bge': ('BAAI/bge-m3', '5617a9f61b028005a4858fdac845db406aefb181'),
    'kalm12': (
        'tencent/KaLM-Embedding-Gemma3-12B-2511',
        'abc75fb06c81986159d6b226281ca3453726250e',
    ),
    'qwen8': ('Qwen/Qwen3-Embedding-8B', '1d8ad4ca9b3dd8059ad90a75d4983776a23d44af'),
}
BELEBELE = 'c8e56b6fb6e58e7000e648ffb8828375ac7c059b'
LANGS = dict(
    zip(
        'en bg bn cs da de fa fi hi it nl no pt ro sr sv'.split(),
        (
            'eng_Latn bul_Cyrl ben_Beng ces_Latn dan_Latn deu_Latn pes_Arab fin_Latn '
            'hin_Deva ita_Latn nld_Latn nob_Latn por_Latn ron_Latn srp_Cyrl swe_Latn'
        ).split(),
    )
)
INSTRUCTION = (
    'Instruct: Given a question, retrieve questions in any language asking '
    'for the same fact about the same entity with the same constraints.\nQuery: '
)


def parallel_questions(folder):
    aligned = {}
    for lang, dialect in LANGS.items():
        with (folder / f'{dialect}.jsonl').open() as f:
            rows = [json.loads(line) for line in f]
        index = {(r['link'], r['question_number']): r for r in rows}
        if len(rows) != 900 or len(index) != 900:
            raise ValueError(f'Unexpected or duplicate question keys in {dialect}')
        if lang == 'en':
            keys = list(index)
            answers = [index[k]['correct_answer_num'] for k in keys]
        if index.keys() != set(keys) or [index[k]['correct_answer_num'] for k in keys] != answers:
            raise ValueError(f'Alignment mismatch in {dialect}')
        aligned[lang] = [index[k]['question'] for k in keys]
    return aligned


def metrics(indices):
    positions = indices == np.arange(len(indices))[:, None]
    return [float(positions[:, :k].any(axis=1).mean()) for k in (1, 5, 20)]


def encoder(name, snapshot, batch_size, shard):
    import torch
    from transformers import AutoModel, AutoTokenizer

    repo = snapshot
    kwargs = dict(local_files_only=True)
    if name == 'bge':
        repo, revision = MODELS[name]
        kwargs = dict(revision=revision, cache_dir=snapshot)
    bge = name == 'bge'
    tok = AutoTokenizer.from_pretrained(repo, padding_side='right' if bge else 'left', **kwargs)
    dtype = torch.float16 if bge else torch.bfloat16
    devices = {'': 0}
    if shard:
        from accelerate import init_empty_weights, infer_auto_device_map
        from transformers import AutoConfig

        with init_empty_weights():
            skeleton = AutoModel.from_config(AutoConfig.from_pretrained(repo, **kwargs))
        budget = {
            i: max(0, torch.cuda.mem_get_info(i)[0] - 4 * 1024**3)
            for i in range(torch.cuda.device_count())
        }
        devices = infer_auto_device_map(
            skeleton,
            max_memory=budget,
            dtype=dtype,
            no_split_module_classes=skeleton._no_split_modules or [],
        )
        if any(device not in budget for device in devices.values()):
            raise RuntimeError('Model exceeds GPU memory budget. CPU offload disabled.')
    model = AutoModel.from_pretrained(repo, dtype=dtype, device_map=devices, **kwargs).eval()
    if not all(p.is_cuda for p in model.parameters()):
        raise RuntimeError('Expected every model parameter on CUDA')
    device = model.get_input_embeddings().weight.device

    @torch.inference_mode()
    def embed(texts):
        order = sorted(range(len(texts)), key=lambda i: len(texts[i]))
        output = None
        for start in range(0, len(order), batch_size):
            ids = order[start : start + batch_size]
            inputs = tok([texts[i] for i in ids], padding=True, return_tensors='pt')
            if inputs.input_ids.shape[1] > (512 if bge else 2048):
                raise ValueError('Input exceeds batch length guard. Inspect before truncating.')
            inputs = inputs.to(device)
            if not bge and not inputs.attention_mask[:, -1].all():
                raise ValueError('Last-token pooling requires left padding')
            extra = {} if bge else {'use_cache': False}
            hidden = model(**inputs, **extra).last_hidden_state
            vec = torch.nn.functional.normalize(hidden[:, 0 if bge else -1].float(), dim=1)
            if output is None:
                output = torch.empty((len(texts), vec.shape[1]), device='cuda:0')
            output[ids] = vec.to(output.device)
        if not torch.isfinite(output).all():
            raise ValueError('Non-finite embedding')
        return output

    return embed


def gpu_groups(model, count, visible):
    devices = visible.split(',') if visible is not None else list(map(str, range(count)))
    devices = [d.strip() for d in devices]
    if not count:
        raise SystemExit('CUDA is required. No CPU fallback.')
    if len(devices) != count or len(set(devices)) != count:
        raise SystemExit('Check CUDA_VISIBLE_DEVICES against the available GPUs.')
    width = 2 if model == 'kalm12' else 1
    if count % width:
        raise SystemExit('KaLM requires an even number of visible GPUs.')
    return [','.join(devices[i : i + width]) for i in range(0, count, width)]


def embedding_inputs(train, queries, controls):
    texts = [q for q, refs in train]
    texts.extend(INSTRUCTION + q for lang, qid, q in queries)
    for lang, questions in controls.items():
        prefix = '' if lang == 'en' else INSTRUCTION
        texts.extend(prefix + q for q in questions)
    return texts


def partition(texts, workers, size=1024):
    # Stripe adjacent lengths across replicas, keeping similar lengths in each batch.
    order = sorted(range(len(texts)), key=lambda i: len(texts[i]))
    for rank in range(workers):
        ids = order[rank::workers]
        yield [ids[i : i + size] for i in range(0, len(ids), size)]


def checkpoint_path(folder, model, batch, block):
    # Hash ordered inputs including instructions so a changed dataset cannot reuse stale rows.
    payload = json.dumps(['last-token-v1', MODELS[model], batch, block], ensure_ascii=False)
    return folder / (hashlib.sha256(payload.encode()).hexdigest() + '.npy')


def save_block(path, vectors):
    tmp = path.with_suffix('.part.npy')
    np.save(tmp, vectors)
    tmp.replace(path)


def run_worker(rank, groups, queue, completed, total, model, snapshot, batch, half):
    import time

    devices = groups[rank]
    os.environ['CUDA_VISIBLE_DEVICES'] = devices
    os.environ['HF_HUB_OFFLINE'] = '1'
    import torch

    torch.set_num_threads(1)
    if torch.cuda.device_count() != len(devices.split(',')):
        raise RuntimeError(f'Cannot access GPUs {devices}')
    embed = encoder(model, snapshot, batch, model == 'kalm12')
    started = time.monotonic()
    rows = 0
    for path, texts in iter(queue.get, None):
        vectors = embed(texts)
        save_block(path, (vectors.half() if half else vectors).cpu().numpy())
        rows += len(texts)
        rate = rows / max(time.monotonic() - started, 1e-6)
        with completed.get_lock():
            completed.value += 1
            print(
                f'GPUs {devices}: saved {completed.value}/{total} pending blocks globally, '
                f'{rate:.1f} rows/s on this replica',
                flush=True,
            )


def merge_blocks(plan, count):
    merged = None
    for path, ids in plan:
        block = np.load(path, allow_pickle=False)
        if merged is None:
            merged = np.empty((count, block.shape[1]), dtype=np.float32)
        if block.shape != (len(ids), merged.shape[1]) or block.dtype != np.float32:
            raise ValueError(f'Invalid checkpoint: {path}')
        merged[ids] = block
    return merged


def distributed_embeddings(model, groups, texts, batch, root, cache, *, passage_blocks=False):
    import torch.multiprocessing as mp
    from huggingface_hub import snapshot_download

    folder = root / 'vectors' / ('passage_fp16' if passage_blocks else 'checkpoints') / model
    folder.mkdir(parents=True, exist_ok=True)
    jobs, plan = [], []
    scheduled = set()
    if not groups:
        raise ValueError('At least one GPU group is required')
    # Preserve the original stripes and hashes. Only execution order changes.
    for chunks in partition(texts, len(groups)):
        for ids in chunks:
            block = [texts[i] for i in ids]
            path = checkpoint_path(folder, model, batch, block)
            plan.append((path, ids))
            if not path.exists() and path not in scheduled:
                jobs.append((path, block))
                scheduled.add(path)
    active = groups[: len(jobs)]
    # Estimate cost by total characters, so short tail blocks run later.
    jobs.sort(key=lambda job: sum(map(len, job[1])), reverse=True)
    print(
        f'{len(scheduled)} new blocks, {len(plan)} total, {len(active)} active replicas', flush=True
    )
    if jobs:
        repo, revision = MODELS[model]
        snapshot = snapshot_download(
            repo,
            revision=revision,
            cache_dir=cache,
            allow_patterns=['*.json', '*.model', '*.txt', '*.jinja', '*.safetensors'],
            ignore_patterns=['*/*'],
        )
        # A single producer sends each block once, avoiding a copy of the
        # whole corpus in every spawned process. One sentinel per replica.
        ctx = mp.get_context('spawn')
        queue = ctx.Queue()
        completed = ctx.Value('q', 0)
        try:
            for job in jobs:
                queue.put(job)
            for _ in active:
                queue.put(None)
            args = (active, queue, completed, len(jobs), model, snapshot, batch, passage_blocks)
            mp.spawn(run_worker, args=args, nprocs=len(active), join=True)
            if completed.value != len(jobs):
                raise RuntimeError('Workers exited before all checkpoints were saved')
        finally:
            # On interruption no consumers may remain to drain the pipe.
            queue.cancel_join_thread()
            queue.close()
    return plan if passage_blocks else merge_blocks(plan, len(texts))


def search(query, bank):
    import torch

    scores, ids = [], []
    for block in query.split(256):
        s, j = (block @ bank.T).topk(20)
        scores.append(s.cpu())
        ids.append(j.cpu())
    return torch.cat(scores).numpy(), torch.cat(ids).numpy()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    aliases = {repo: name for name, (repo, _) in MODELS.items()}
    parser.add_argument('--model', required=True, choices=aliases)
    parser.add_argument(
        '--dry-run',
        action='store_true',
        help='Show GPU assignments without downloading or loading models',
    )
    parser.add_argument('--batch', type=int, default=16)
    parser.add_argument(
        '--check-data', action='store_true', help='Only inspect local aligned questions'
    )
    args = parser.parse_args()
    if args.batch < 1:
        parser.error('Batch size must be positive')
    root = data_dir()
    cache = model_cache()
    folder = root / 'belebele' / 'data'
    if args.check_data:
        print({lang: len(rows) for lang, rows in parallel_questions(folder).items()})
        return
    model = aliases[args.model]
    os.environ.setdefault('USE_TF', '0')
    os.environ.setdefault('HF_HOME', str(root / 'hf'))
    os.environ.setdefault('TOKENIZERS_PARALLELISM', 'false')
    import torch

    groups = gpu_groups(model, torch.cuda.device_count(), os.getenv('CUDA_VISIBLE_DEVICES'))
    if model == 'bge':
        groups = groups[:1]
    print('GPU assignments:', ' | '.join(groups), flush=True)
    if args.dry_run:
        return
    if model == 'kalm12':
        require_embeddings('qwen8')
    if not Path('results/questions.json').is_file():
        parser.error('Missing results/questions.json from experiments/audit.py')
    if not all((folder / f'{v}.jsonl').exists() for v in LANGS.values()):
        from huggingface_hub import snapshot_download

        snapshot_download(
            'facebook/belebele',
            revision=BELEBELE,
            repo_type='dataset',
            local_dir=folder.parent,
            allow_patterns=[f'data/{v}.jsonl' for v in LANGS.values()],
        )
    controls = parallel_questions(folder)
    out = Path('results')
    train, queries = json.loads((out / 'questions.json').read_text())
    if model == 'bge':
        embed = encoder(model, cache, args.batch, False)
        # Use the original training vectors. Leave the existing top-20 file untouched.
        original = np.load(out / 'bge.npy', mmap_mode='r')
        if original.shape != (len(train) + len(queries), 1024):
            raise ValueError('BGE cache shape mismatch')
        bank = torch.tensor(original[: len(train)], device='cuda:0')
    else:
        inputs = embedding_inputs(train, queries, controls)
        merged = distributed_embeddings(model, groups, inputs, args.batch, root, cache)
        # All replicas exit before the global search. Preserve FP32 until ranking is complete.
        vectors_gpu = torch.from_numpy(merged).to('cuda:0')
        bank, test, *aligned = vectors_gpu.split(
            [len(train), len(queries), *(len(rows) for rows in controls.values())]
        )
        control_vectors = dict(zip(controls, aligned))
        scores, ids = search(test, bank)
        folder = root / 'vectors'
        folder.mkdir(parents=True, exist_ok=True)
        tmp = folder / f'{model}.part.npy'
        vectors = np.lib.format.open_memmap(
            tmp, mode='w+', dtype=np.float16, shape=(len(train) + len(queries), bank.shape[1])
        )
        offset = 0
        for source in (bank, test):
            for block in source.split(2048):
                vectors[offset : offset + len(block)] = block.half().cpu().numpy()
                offset += len(block)
        vectors.flush()
        del vectors
        tmp.replace(folder / f'{model}.npy')
        tmp = out / f'{model}_top20.part.npz'
        np.savez(tmp, scores=scores, ids=ids)
        tmp.replace(out / f'{model}_top20.npz')
        del test
    # English references occupy positions 0..899 only in this temporary index.
    if model == 'bge':
        control_vectors = {lang: embed(rows) for lang, rows in controls.items()}
    english = control_vectors.pop('en')
    control_bank = torch.cat((english, bank))
    del bank
    rows = []
    for lang, vectors in control_vectors.items():
        _, indices = search(vectors, control_bank)
        values = metrics(indices)
        print(lang, 'recall@1/5/20', values, flush=True)
        rows.append([lang, *values])
    rows.append(['mean', *np.mean([r[1:] for r in rows], axis=0)])
    tmp = out / f'{model}_belebele.part.csv'
    with tmp.open('w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['language', 'recall_1', 'recall_5', 'recall_20'])
        writer.writerows(rows)
    tmp.replace(out / f'{model}_belebele.csv')
    print(rows[-1])


if __name__ == '__main__':
    main()
