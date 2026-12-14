"""CUDA question retrieval and a separate, aligned translation-recovery experiment."""

import argparse
import csv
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


def encoder(name, cache, batch_size, shard):
    import torch
    from transformers import AutoModel, AutoTokenizer

    repo, rev = MODELS[name]
    kwargs = dict(revision=rev, cache_dir=cache)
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
    def embed(texts, query=False):
        prefix = INSTRUCTION if query and not bge else ''
        order = sorted(range(len(texts)), key=lambda i: len(texts[i]))
        output = None
        for start in range(0, len(order), batch_size):
            ids = order[start : start + batch_size]
            inputs = tok([prefix + texts[i] for i in ids], padding=True, return_tensors='pt')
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
            if start % (batch_size * 100) == 0:
                print(start, '/', len(order), flush=True)
        if not torch.isfinite(output).all():
            raise ValueError('Non-finite embedding')
        return output

    return embed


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
    if model == 'kalm12':
        require_embeddings('qwen8')
    if not Path('results/questions.json').is_file():
        parser.error('Missing results/questions.json from audit.py')
    os.environ.setdefault('USE_TF', '0')
    os.environ.setdefault('HF_HOME', str(root / 'hf'))
    os.environ.setdefault('CUDA_VISIBLE_DEVICES', '0,1' if model == 'kalm12' else '0')
    import torch

    if not torch.cuda.is_available():
        raise SystemExit('CUDA is required. No CPU fallback.')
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
    embed = encoder(model, cache, args.batch, model == "kalm12")
    if model == 'bge':
        # Use the original training vectors. Leave the existing top-20 file untouched.
        original = np.load(out / 'bge.npy', mmap_mode='r')
        if original.shape != (len(train) + len(queries), 1024):
            raise ValueError('BGE cache shape mismatch')
        bank = torch.tensor(original[: len(train)], device='cuda:0')
    else:
        bank = embed([q for q, refs in train])
        test = embed([q for lang, qid, q in queries], query=True)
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
    english = embed(controls.pop('en'))
    control_bank = torch.cat((english, bank))
    del bank
    rows = []
    for lang, texts in controls.items():
        _, indices = search(embed(texts, query=True), control_bank)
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
