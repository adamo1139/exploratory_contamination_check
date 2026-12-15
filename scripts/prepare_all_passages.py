"""Extend a symmetric positive inventory with all published candidate passages."""

import argparse
import hashlib
import json
from pathlib import Path
import sqlite3

from audit_stages import data_dir
from prepare_passages import DEFAULT, WIKI, BOARDS, Inventory, schema, parquet, fetch

SOURCE = DEFAULT.with_name('passages_body')
ALL = DEFAULT.with_name('passages_all')


def board_files(name, spec):
    if name.startswith(WIKI + '/'):
        task, lang = name.split('/')
        folder = data_dir() / WIKI
        return (
            task,
            lang,
            [
                sorted((folder / f'{lang}-{kind}').glob('test*.parquet'))
                for kind in ('qrels', 'corpus', 'top_ranked')
            ],
        )
    from huggingface_hub import HfApi

    lang, split, *_ = BOARDS[name]
    repo, rev = spec['repo'], spec['revision']
    folder = data_dir() / 'mteb' / name / rev
    # Some releases store the candidate set separately from positive qrels.
    names = HfApi().list_repo_files(repo, repo_type='dataset', revision=rev)
    ranked = sorted(
        n
        for n in names
        if n.split('/')[0] in ('top_ranked', 'top-ranked')
        and n.endswith('.parquet')
        and Path(n).stem.split('-')[0] in (split, 'top_ranked')
    )
    return (
        name,
        lang,
        [fetch(repo, rev, files, folder) for files in (spec['labels'], spec['corpus'], ranked)],
    )


def extend_board(bank, task, lang, spec, files):
    import math

    labels, corpus, ranked = files
    positive = {
        (q, c): (score, doc)
        for q, c, score, doc in bank.db.execute(
            'SELECT qid,cid,score,doc FROM evaluation WHERE task=? AND lang=?', (task, lang)
        )
    }
    scores = {}
    for q, c, s in parquet(
        labels, ['query-id query_id qid', 'corpus-id corpus_id doc_id docid', 'score relevance']
    ):
        key = str(q), str(c)
        if key in scores or not math.isfinite(float(s)):
            raise ValueError(f'{task}: duplicate or invalid label {key}')
        scores[key] = float(s)
    queries = {q for q, c in scores}
    if (
        len(queries) != spec['queries']
        or len(positive) != spec['references']
        or {k: s for k, s in scores.items() if s > 0} != {k: v[0] for k, v in positive.items()}
    ):
        raise ValueError(f'{task}/{lang}: labels disagree with positive inventory')
    if ranked:
        seen = set()
        for q, ids in parquet(ranked, ['query-id query_id qid', 'corpus-ids corpus_ids doc_ids']):
            q = str(q)
            if q not in queries or not isinstance(ids, list):
                raise ValueError(f'{task}: unexpected ranked list for {q}')
            seen.add(q)
            for c in ids:
                scores.setdefault((q, str(c)), None)
        if seen != queries:
            raise ValueError(f'{task}: incomplete ranked lists')
    wanted = {}
    for (q, c), s in scores.items():
        wanted.setdefault(c, []).append((q, s))
    for c, text in parquet(corpus, ['_id id corpus-id corpus_id', 'text']):
        c = str(c)
        if c not in wanted:
            continue
        if not text.strip():
            raise ValueError(f'{task}: blank passage {c}')
        doc = bank.add(text)
        for q, s in wanted.pop(c):
            if (q, c) in positive:
                if doc != positive[q, c][1]:
                    raise ValueError(f'{task}: changed positive passage {c}')
                continue
            bank.db.execute(
                'INSERT INTO evaluation VALUES(?,?,?,?,?,?)', (doc, task, lang, q, c, s)
            )
    if wanted:
        raise ValueError(f'{task}: missing candidate documents {list(wanted)[:5]}')
    negative = sum(s is not None and s <= 0 for s in scores.values())
    unknown = sum(s is None for s in scores.values())
    print(
        task,
        lang,
        len(positive),
        'positive',
        negative,
        'negative',
        unknown,
        'unjudged',
        len(bank.chunks),
        'windows so far',
        flush=True,
    )
    if not negative and not unknown:
        raise ValueError(f'{task}: no distractors. Check the pinned candidate lists.')
    return dict(
        spec,
        references=len(scores),
        negative_refs=negative,
        unjudged_refs=unknown,
        ranked_files=[p.name for p in ranked],
    )


def extend(db, meta, loader=board_files, *, only=None):
    if meta.get('encoding') != 'symmetric-body-v1' or meta['include_negatives']:
        raise ValueError('Expected the symmetric positive-only inventory')
    selected = {
        name: spec
        for name, spec in meta['boards'].items()
        if only is None or name.split('/', 1)[0] == only
    }
    if not selected:
        raise ValueError(f'No source boards for {only!r}')
    n = meta['eval_windows']
    schema(db)
    db.executescript(
        """
        INSERT INTO docs SELECT * FROM base.docs;
        INSERT INTO chunks SELECT * FROM base.chunks WHERE side='eval';
        INSERT INTO locations SELECT * FROM base.locations WHERE chunk IN (SELECT id FROM chunks);
        CREATE TABLE removed_prefix(doc INTEGER PRIMARY KEY,byte_length INTEGER);
        INSERT INTO removed_prefix SELECT * FROM base.removed_prefix;
    """
    )
    # Keep every base window in its original position for checkpoint reuse.
    # Only the selected task gets query references and new candidate windows.
    if only is None:
        db.execute('INSERT INTO evaluation SELECT * FROM base.evaluation')
    else:
        db.execute('INSERT INTO evaluation SELECT * FROM base.evaluation WHERE task=?', (only,))
    bank = Inventory(db, 'eval')
    for table, lookup in [('docs', bank.docs), ('chunks', bank.chunks)]:
        for i, text in db.execute(f"SELECT id,text FROM {table} WHERE side='eval'"):
            lookup[hashlib.sha256(text.encode()).digest()] = i
    if len(bank.chunks) != n or db.execute('SELECT max(id) FROM chunks').fetchone()[0] != n:
        raise ValueError('Invalid source window order')
    boards = {}
    for name, spec in selected.items():
        task, lang, files = loader(name, spec)
        boards[name] = extend_board(bank, task, lang, spec, files)
    m = len(bank.chunks)
    # Training document IDs remain stable. Only training window IDs shift.
    db.execute(
        "INSERT INTO chunks SELECT id+?,side,text FROM base.chunks WHERE side='train'", (m - n,)
    )
    db.execute(
        'INSERT INTO locations SELECT chunk+?,doc,byte_start FROM base.locations WHERE chunk>?',
        (m - n, n),
    )
    db.execute('INSERT INTO train SELECT * FROM base.train')
    db.executescript(
        """CREATE INDEX loc ON locations(chunk);
        CREATE INDEX ev ON evaluation(doc);
        CREATE INDEX tr ON train(doc);
        CREATE INDEX norms ON docs(side,norm);"""
    )
    return dict(meta, boards=boards, include_negatives=True, base_eval_windows=n, eval_windows=m)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, default=SOURCE)
    parser.add_argument('--root', type=Path, default=ALL)
    parser.add_argument('--only', help='Prepare one task across all its languages')
    a = parser.parse_args()
    a.root.mkdir(exist_ok=True, parents=True)
    if (a.root / 'inventory.db').exists():
        parser.error('Output inventory exists. Reuse it or choose another root.')
    meta = json.loads((a.source / 'manifest.json').read_text())
    tmp = a.root / 'inventory.part'
    tmp.unlink(missing_ok=True)
    db = sqlite3.connect(tmp, uri=True)
    try:
        db.execute(
            'ATTACH DATABASE ? AS base',
            ((a.source / 'inventory.db').resolve().as_uri() + '?mode=ro',),
        )
        meta = extend(db, meta, only=a.only)
        db.commit()
    finally:
        db.close()
    (a.root / 'manifest.json').write_text(json.dumps(meta, indent=2))
    tmp.replace(a.root / 'inventory.db')
    print(a.root, meta['eval_windows'] - meta['base_eval_windows'], 'additional windows')


if __name__ == '__main__':
    main()
