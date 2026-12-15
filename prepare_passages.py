"""Build an independent full-passage inventory and find normalized duplicates."""

import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
import sqlite3
import unicodedata

from audit_stages import data_dir
from prepare_mteb import BOARDS, ROOT, TRAIN_INPUT, digest, select_files

WIKI = 'WikipediaRerankingMultilingual'
WIKI_REV = '803771c366038ed587b21e3d8fe25f8f73134fad'
TRAIN_REV = 'e9955f283acb389c6f7774621c1c60cca3aa27c2'
DEFAULT = data_dir() / 'passages'


def windows(text, size=1100, overlap=180):
    # UTF-8 byte budget works across scripts without a model-specific tokenizer.
    raw = text.encode()
    start = 0
    while start < len(raw):
        end = min(start + size, len(raw))
        if end < len(raw):
            while raw[end] & 192 == 128:
                end -= 1
            cut = max(raw.rfind(c, end - 200, end) for c in (b' ', b'\n'))
            if cut > start + overlap:
                end = cut + 1
        yield start, raw[start:end].decode()
        if end == len(raw):
            break
        start = end - overlap
        while raw[start] & 192 == 128:
            start -= 1


def normalized(text):
    return ' '.join(unicodedata.normalize('NFKC', text).casefold().split())


def schema(db):
    db.executescript("""
        CREATE TABLE docs(id INTEGER PRIMARY KEY, side TEXT, text TEXT, norm BLOB);
        CREATE TABLE chunks(id INTEGER PRIMARY KEY, side TEXT, text TEXT);
        CREATE TABLE locations(chunk INTEGER, doc INTEGER, byte_start INTEGER);
        CREATE TABLE train(doc INTEGER, train_id INTEGER, file TEXT, line INTEGER, passage INTEGER);
        CREATE TABLE evaluation(doc INTEGER, task TEXT, lang TEXT, qid TEXT, cid TEXT, score REAL);
    """)


class Inventory:
    def __init__(self, db, side):
        self.db, self.side = db, side
        self.docs, self.chunks = {}, {}

    def add(self, text):
        key = hashlib.sha256(text.encode()).digest()
        if key in self.docs:
            return self.docs[key]
        norm = hashlib.sha256(normalized(text).encode()).digest()
        doc = self.db.execute(
            'INSERT INTO docs VALUES(NULL,?,?,?)', (self.side, text, norm)
        ).lastrowid
        self.docs[key] = doc
        self.add_windows(doc, text)
        return doc

    def add_windows(self, doc, text, base=0):
        for offset, chunk in windows(text):
            key = hashlib.sha256(chunk.encode()).digest()
            if key not in self.chunks:
                self.chunks[key] = self.db.execute(
                    'INSERT INTO chunks VALUES(NULL,?,?)', (self.side, chunk)
                ).lastrowid
            self.db.execute(
                'INSERT INTO locations VALUES(?,?,?)', (self.chunks[key], doc, base + offset)
            )


def fetch(repo, rev, names, folder):
    from huggingface_hub import hf_hub_download

    for name in names:
        if not (folder / name).is_file():
            hf_hub_download(repo, name, repo_type='dataset', revision=rev, local_dir=folder)
    return [folder / n for n in names]


def training(db, groups):
    refs = {}
    for tid, (_, sources) in enumerate(groups):
        for name, line, dataset, row in sources:
            refs.setdefault(name, {})[line] = tid, dataset, row
    folder = data_dir() / 'chopper_demo'
    fetch('wiiiktor/chopper_demo', TRAIN_REV, refs, folder)
    bank = Inventory(db, 'train')
    skipped = 0
    for name, lines in sorted(refs.items()):
        with (folder / name).open() as f:
            for n, line in enumerate(f, 1):
                r = json.loads(line)
                tid, dataset, row = lines.pop(n)
                if (r['dataset'], r['row']) != (dataset, row):
                    raise ValueError(f'Training order mismatch {name}:{n}')
                for i, p in enumerate(r['passages']):
                    if not p['text'].strip():
                        skipped += 1
                        continue
                    db.execute(
                        'INSERT INTO train VALUES(?,?,?,?,?)',
                        (bank.add(p['text']), tid, name, n, i),
                    )
        if lines:
            raise ValueError(f'Incomplete training file {name}')
        print(name, len(bank.docs), 'unique passages', len(bank.chunks), 'windows', flush=True)
    return skipped


def parquet(files, columns):
    import pyarrow.parquet as pq

    for path in files:
        pf = pq.ParquetFile(path)
        fields = []
        for aliases in columns:
            match = next((c for c in aliases.split() if c in pf.schema_arrow.names), None)
            if not match:
                raise ValueError(f'{path}: expected {aliases}, found {pf.schema_arrow.names}')
            fields.append(match)
        for batch in pf.iter_batches(columns=fields, batch_size=4096):
            for row in batch.to_pylist():
                if any(row[c] is None for c in fields):
                    raise ValueError(f'Null field in {path}')
                yield tuple(row[c] for c in fields)


def add_board(bank, task, lang, expected, files, negatives):
    queries, labels, corpus = files
    values = {}
    for q, text in parquet(queries, ['_id id query-id query_id', 'text']):
        q = str(q)
        if q in values:
            raise ValueError(f'{task}: duplicate query {q}')
        values[q] = text
    if not expected or any(values.get(q) != text for q, text in expected.items()):
        raise ValueError(f'{task}: query text or ID changed')
    wanted = {}
    seen = set()
    for q, c, score in parquet(
        labels, ['query-id query_id qid', 'corpus-id corpus_id doc_id docid', 'score relevance']
    ):
        q, c, score = str(q), str(c), float(score)
        if q not in expected or not math.isfinite(score) or (q, c) in seen:
            raise ValueError(f'{task}: unexpected or duplicate qrel {q}/{c}')
        seen.add((q, c))
        if score > 0 or negatives:
            wanted.setdefault(c, []).append((q, score))
    if {q for q, c in seen} != set(expected):
        raise ValueError(f'{task}: qrel IDs do not cover the original queries')
    positives = set()
    refs = 0
    loaded = set()
    for c, text in parquet(corpus, ['_id id corpus-id corpus_id', 'text']):
        c = str(c)
        if c in loaded:
            raise ValueError(f'{task}: repeated corpus ID {c}')
        if c not in wanted:
            continue
        if not text.strip():
            raise ValueError(f'{task}: empty corpus text {c}')
        loaded.add(c)
        doc = bank.add(text)
        for q, score in wanted.pop(c):
            bank.db.execute(
                'INSERT INTO evaluation VALUES(?,?,?,?,?,?)', (doc, task, lang, q, c, score)
            )
            refs += 1
            if score > 0:
                positives.add(q)
    if wanted or not refs:
        raise ValueError(f'{task}: missing documents {list(wanted)[:5]} or no selected qrels')
    print(task, lang, refs, 'references', len(positives), 'positive queries', flush=True)
    return dict(queries=len(expected), positive_queries=len(positives), references=refs)


def mteb_files(task, spec, out):
    from huggingface_hub import HfApi

    repo, split = spec['repo'], spec['split']
    # The original T2 revision is query-only. Pin the first complete replacement.
    lock = out / 't2_revision.txt'
    replacement = not spec['labels']
    rev = (
        (lock.read_text().strip() if lock.exists() else 'main') if replacement else spec['revision']
    )
    info = HfApi().dataset_info(repo, revision=rev)
    names = [s.rfilename for s in info.siblings]
    if replacement:
        queries, labels = select_files(names, split, (info.card_data or {}).get('configs', []))
    else:
        queries, labels = spec['queries'], spec['labels']
    docs = sorted(n for n in names if n.startswith('corpus/') and n.endswith('.parquet'))
    selected = [n for n in docs if Path(n).stem.split('-')[0] in (split, 'corpus')]
    if not selected:
        raise ValueError(f'{repo}: cannot select corpus for {split} from {docs[:10]}')
    folder = data_dir() / 'mteb' / task / info.sha
    files = [fetch(repo, info.sha, n, folder) for n in (queries, labels, selected)]
    if not replacement:
        for n, h in spec['sha256'].items():
            if digest(folder / n) != h:
                raise ValueError(f'Changed cached parquet {n}')
    return files, dict(
        repo=repo, revision=info.sha, corpus=selected, query_files=queries, labels=labels
    )


def exact(db, path):
    with path.open('w', newline='') as f:
        w = csv.writer(f)
        w.writerow(
            [
                'task',
                'language',
                'query_id',
                'corpus_id',
                'score',
                'eval_doc',
                'train_doc',
                'characters',
                'verbatim',
            ]
        )
        w.writerows(
            db.execute("""SELECT e.task,e.lang,e.qid,e.cid,e.score,d.id,t.id,length(d.text),d.text=t.text
        FROM evaluation e JOIN docs d ON d.id=e.doc JOIN docs t ON t.norm=d.norm AND t.side='train'""")
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=DEFAULT)
    parser.add_argument('--boards', nargs='+', choices=[WIKI, *BOARDS], default=[WIKI, *BOARDS])
    parser.add_argument('--include-negatives', action='store_true')
    a = parser.parse_args()
    out = a.root
    out.mkdir(exist_ok=True, parents=True)
    if (out / 'inventory.db').exists():
        parser.error('Inventory already exists. Use a fresh --root for different inputs.')
    wiki = Path('results/questions.json')
    if digest(wiki) != TRAIN_INPUT:
        parser.error('Expected original results/questions.json')
    groups, questions = json.loads(wiki.read_text())
    if set(a.boards) - {WIKI}:
        spec = json.loads((ROOT / 'manifest.json').read_text())
        if digest(ROOT / 'questions.json') != spec['sha256'] or spec['original'] != TRAIN_INPUT:
            parser.error('Check results/mteb/manifest.json')
        _, other = json.loads((ROOT / 'questions.json').read_text())
    tmp = out / 'inventory.part'
    tmp.unlink(missing_ok=True)
    db = sqlite3.connect(tmp)
    schema(db)
    bank = Inventory(db, 'eval')
    meta = dict(include_negatives=a.include_negatives, boards={}, training_revision=TRAIN_REV)
    for task in dict.fromkeys(a.boards):
        if task == WIKI:
            from huggingface_hub import snapshot_download

            folder = data_dir() / WIKI
            if len(list(folder.glob('*-*/test*.parquet'))) != 64:
                snapshot_download(
                    'mteb/' + WIKI,
                    repo_type='dataset',
                    revision=WIKI_REV,
                    allow_patterns=['*/test*.parquet'],
                    local_dir=folder,
                )
            for lang in sorted(set(lang for lang, q, t in questions)):
                files = [
                    sorted((folder / f'{lang}-{k}').glob('test*.parquet'))
                    for k in ('queries', 'qrels', 'corpus')
                ]
                expected = {q: t for code, q, t in questions if code == lang}
                counts = add_board(bank, task, lang, expected, files, a.include_negatives)
                meta['boards'][task + '/' + lang] = dict(revision=WIKI_REV, **counts)
        else:
            files, source = mteb_files(task, spec['boards'][task], out)
            expected = {q.split('/', 1)[1]: t for _, q, t in other if q.startswith(task + '/')}
            counts = add_board(bank, task, BOARDS[task][0], expected, files, a.include_negatives)
            if task == 'T2Reranking':
                (out / 't2_revision.txt').write_text(source['revision'])
            meta['boards'][task] = dict(**source, **counts)
    meta['eval_windows'] = len(bank.chunks)
    del bank
    meta['blank_training_refs'] = training(db, groups)
    db.executescript("""CREATE INDEX norms ON docs(side,norm);
        CREATE INDEX loc ON locations(chunk);
        CREATE INDEX tr ON train(doc);
        CREATE INDEX ev ON evaluation(doc);""")
    meta['train_windows'] = db.execute("SELECT COUNT(*) FROM chunks WHERE side='train'").fetchone()[
        0
    ]
    exact(db, out / 'exact.csv')
    db.close()
    (out / 'manifest.json').write_text(json.dumps(meta, indent=2))
    tmp.replace(out / 'inventory.db')
    print(
        out, meta['eval_windows'], 'evaluation windows', meta['train_windows'], 'training windows'
    )


if __name__ == '__main__':
    main()
