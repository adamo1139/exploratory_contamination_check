"""Prepare the other nine Chopper boards from query and relevance Parquet files only."""

import argparse
import csv
import hashlib
from fnmatch import fnmatchcase
import json
from pathlib import Path
import re

from audit_stages import data_dir

ROOT = Path('results/mteb')
ORIGINAL = Path('results/questions.json')
TRAIN_INPUT = 'a0207c7b3b919c9a75e8ddb12def2c7053bfa3781650a684bf96177beb4968fa'
# Board -> language, split, Hub snapshot, query count where known from dataset stats.
BOARDS = {
    'StackOverflowDupQuestions': ('en', 'test', '59a2f28b426c15633c5d1cc9e2d2c214f1dcdc3c', 2992),
    'RuBQReranking': ('ru', 'test', 'f2eac2f1f82445938af650c2a285a34dd77a16eb', 1551),
    'VoyageMMarcoReranking': ('ja', 'test', 'aa3e01884f561ba47abc3c118af3a9792303c5e8', 2048),
    'AlloprofReranking': ('fr', 'test', '66ccc2cba45fc0fb34ce03fbf7ba3a945f65bb1f', None),
    'AskUbuntuDupQuestions': ('en', 'test', '74be56d07b2def3cd1275eb27bb55c6f53bbbcbd', 361),
    'SyntecReranking': ('fr', 'test', None, 100),
    'T2Reranking': ('zh', 'dev', '01af479ed1dd2399546dc7bcc913f3088eaa2aef', 5908),
    'HotpotQAHardNegatives': ('en', 'test', 'c35ab010ceabeead189cfa05ff5c415512f90289', None),
    'HotpotQA-PLHardNegatives': ('pl', 'test', '5e60f7c366d400eb813602f0f72b9e2ca839f132', None),
}


def repository(task):
    return 'mteb/' + (
        'HotpotQA_test_top_250_only_w_correct-v2' if task == 'HotpotQAHardNegatives' else task
    )


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path, data):
    tmp = path.with_suffix('.tmp')
    tmp.write_text(json.dumps(data, ensure_ascii=False), encoding='utf-8')
    tmp.replace(path)


def select_files(names, split, configs=(), *, task=None):
    def declared(config):
        for item in configs:
            if item.get('config_name') != config:
                continue
            files = item.get('data_files', [])
            if isinstance(files, dict):
                files = [dict(split=k, path=v) for k, v in files.items()]
            matches = set()
            for entry in files:
                if entry['split'] != split:
                    continue
                paths = entry['path']
                for pattern in [paths] if isinstance(paths, str) else paths:
                    matches.update(
                        n
                        for n in names
                        if n.endswith('.parquet') and fnmatchcase(n, pattern.removeprefix('./'))
                    )
            return sorted(matches)
        return []

    def shards(folder, stem):
        return sorted(
            n for n in names if re.fullmatch(rf'{folder}/{stem}(?:-\d+-of-\d+)?\.parquet', n)
        )

    queries = declared('queries') or shards('queries', split) or shards('queries', 'queries')
    labels = (
        shards('data', split)
        or shards('qrels', split)
        or shards('default', split)
        or declared('default')
        or declared('qrels')
        or shards('relevant_docs', split)
        or shards('relevant-docs', split)
    )
    # The pinned T2 snapshot contains only the dev query shard.
    if (
        task == 'T2Reranking'
        and split == 'dev'
        and not labels
        and queries == ['queries/dev-00000-of-00001.parquet']
    ):
        return queries, []
    if not queries or not labels or set(queries).intersection(labels):
        raise ValueError(
            f'Cannot select query/qrel shards for {split}: {names[:30]}, configs={configs}'
        )
    return queries, labels


def fetch(task, cache):
    from huggingface_hub import HfApi, hf_hub_download

    repo = repository(task)
    _, split, pin, _ = BOARDS[task]
    cache.mkdir(parents=True, exist_ok=True)
    lock = cache / (task + '.json')
    if lock.exists():
        spec = json.loads(lock.read_text())
        if spec['repo'] != repo or spec['split'] != split or (pin and spec['revision'] != pin):
            raise ValueError(f'Inconsistent cached manifest: {lock}')
    else:
        info = HfApi().dataset_info(repo, revision=pin or 'main')
        configs = (info.card_data or {}).get('configs') or []
        queries, labels = select_files(
            [s.rfilename for s in info.siblings], split, configs, task=task
        )
        spec = dict(repo=repo, revision=info.sha, split=split, queries=queries, labels=labels)
    paths = {}
    for name in spec['queries'] + spec['labels']:
        path = cache / task / spec['revision'] / name
        if not path.is_file():
            hf_hub_download(
                repo,
                name,
                repo_type='dataset',
                revision=spec['revision'],
                local_dir=cache / task / spec['revision'],
            )
        paths[name] = path
    hashes = {n: digest(p) for n, p in paths.items()}
    if hashes != spec.get('sha256', hashes):
        raise ValueError(f'Changed cached parquet for {task}')
    spec['sha256'] = hashes
    write_json(lock, spec)
    return spec, [paths[n] for n in spec['queries']], [paths[n] for n in spec['labels']]


def read_queries(task, query_files, label_files):
    import pyarrow.parquet as pq

    lang, split, _, expected = BOARDS[task]
    if not label_files and task != 'T2Reranking':
        raise ValueError(f'Missing relevance judgments for {task}')
    wanted = set()
    for f in label_files:
        cols = pq.ParquetFile(f).schema_arrow.names
        col = next(c for c in ('query-id', 'query_id', 'qid') if c in cols)
        wanted.update(str(v) for v in pq.read_table(f, columns=[col])[col].to_pylist())
    rows = {}
    for f in query_files:
        cols = pq.ParquetFile(f).schema_arrow.names
        col = next(c for c in ('_id', 'id', 'query-id', 'query_id') if c in cols)
        for row in pq.read_table(f, columns=[col, 'text']).to_pylist():
            qid = str(row[col])
            if label_files and qid not in wanted:
                continue
            if row[col] is None or qid in rows or not (row['text'] or '').strip():
                raise ValueError(f'Invalid or repeated query {task}/{qid}')
            rows[qid] = row['text']
    if not rows or (label_files and rows.keys() != wanted) or (expected and len(rows) != expected):
        raise ValueError(
            f'{task}/{split}: {len(rows)} queries, {len(wanted)} qrel IDs, expected {expected}'
        )
    return [[lang, task + '/' + qid, text] for qid, text in rows.items()]


def normalized(text):
    return ' '.join(re.findall(r'\w+', text.lower()))


def prepare():
    if digest(ORIGINAL) != TRAIN_INPUT:
        raise SystemExit('Expected the original results/questions.json from the Wikipedia run.')
    train, wiki = json.loads(ORIGINAL.read_text())
    lookup = {normalized(text): i for i, (text, _) in enumerate(train)}
    cache = data_dir() / 'mteb'
    manifest = {}
    queries = []
    exact = []
    for task in BOARDS:
        spec, qfiles, lfiles = fetch(task, cache)
        rows = read_queries(task, qfiles, lfiles)
        queries.extend(rows)
        count = 0
        for lang, qid, text in rows:
            tokenized = normalized(text)
            if tokenized and tokenized in lookup:
                i = lookup[tokenized]
                exact.append(
                    [lang, qid, i, text, train[i][0], json.dumps(train[i][1], ensure_ascii=False)]
                )
                count += 1
        manifest[task] = dict(
            **spec,
            language=BOARDS[task][0],
            count=len(rows),
            normalized_matches=count,
            selection='qrel_ids' if lfiles else 'all_split_queries',
        )
        print(task, spec['split'], len(rows), 'normalized matches', count, flush=True)
    ROOT.mkdir(parents=True, exist_ok=True)
    path = ROOT / 'questions.json'
    data = [train, queries]
    if path.exists() and json.loads(path.read_text()) != data:
        raise SystemExit(
            'Different query set already prepared. Archive results/mteb before changing its inputs.'
        )
    write_json(path, data)
    with (ROOT / 'normalized_matches.csv').open('w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(
            ['language', 'query_id', 'train_id', 'query', 'train_question', 'train_refs']
        )
        writer.writerows(exact)
    write_json(
        ROOT / 'manifest.json',
        dict(
            boards=manifest,
            sha256=digest(path),
            original=TRAIN_INPUT,
            wiki_rows=len(wiki),
            training_rows=len(train),
        ),
    )
    print('Total', len(queries), 'queries across', len(manifest), 'boards')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--list', action='store_true', help='List boards offline')
    if parser.parse_args().list:
        for name, (lang, split, rev, _) in BOARDS.items():
            print(name, lang, split, repository(name), rev or 'lock on first download')
    else:
        prepare()
