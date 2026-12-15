"""Re-window a completed inventory for symmetric body-to-body embedding."""

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sqlite3

from prepare_passages import DEFAULT, Inventory, TRAIN_INPUT, digest

TITLED = {
    'hotpot',
    'hpq',
    'musique',
    'mqu',
    'wiki1hop',
    'wiki2hop',
    'w2',
    'hop1',
    'hop2',
    'hop3',
    'hop4',
    'qasper',
}


def body_start(text, titled):
    first, sep, body = text.partition('\n')
    if not sep or not first.strip() or not body.strip():
        return 0
    if re.fullmatch(r'<src>.*</src>', first.strip()) or (titled and len(first.strip()) <= 200):
        return len(first) + 1
    return 0


def rebuild(db, meta, groups):
    # Work on a private copy. Keep original IDs, texts and source references.
    n = meta['eval_windows']
    if (
        db.execute("SELECT COUNT(*) FROM chunks WHERE side='eval' AND id<=?", (n,)).fetchone()[0]
        != n
    ):
        raise ValueError('Expected evaluation windows first')
    db.execute(
        'CREATE TEMP TABLE titled(file TEXT,line INTEGER,PRIMARY KEY(file,line)) WITHOUT ROWID'
    )
    db.executemany(
        'INSERT INTO titled VALUES(?,?)',
        ((f, line) for _, refs in groups for f, line, ds, _ in refs if ds in TITLED),
    )
    db.execute('CREATE TEMP TABLE strip_title(doc INTEGER PRIMARY KEY)')
    db.execute(
        'INSERT OR IGNORE INTO strip_title SELECT t.doc FROM train t JOIN titled s USING(file,line)'
    )
    db.execute('DROP INDEX IF EXISTS loc')
    db.execute('DELETE FROM locations WHERE chunk>?', (n,))
    db.execute("DELETE FROM chunks WHERE side='train'")
    db.execute('CREATE TABLE removed_prefix(doc INTEGER PRIMARY KEY, byte_length INTEGER)')
    bank = Inventory(db, 'train')
    counts = Counter()
    for doc, text, titled in db.execute("""SELECT d.id,d.text,s.doc IS NOT NULL FROM docs d
          LEFT JOIN strip_title s ON d.id=s.doc WHERE d.side='train' ORDER BY d.id"""):
        start = body_start(text, titled)
        offset = len(text[:start].encode())
        if start:
            db.execute('INSERT INTO removed_prefix VALUES(?,?)', (doc, offset))
        counts['stripped' if start else 'unchanged'] += 1
        bank.add_windows(doc, text[start:], offset)
        if sum(counts.values()) % 100000 == 0:
            print(dict(counts), len(bank.chunks), 'windows', flush=True)
    if not bank.chunks:
        raise ValueError('Empty training bank')
    db.execute('CREATE INDEX loc ON locations(chunk)')
    return dict(
        meta, encoding='symmetric-body-v1', train_windows=len(bank.chunks), body_counts=dict(counts)
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, default=DEFAULT)
    parser.add_argument('--root', type=Path, default=DEFAULT.with_name('passages_body'))
    args = parser.parse_args()
    root = args.root
    root.mkdir(exist_ok=True, parents=True)
    if (root / 'inventory.db').exists():
        parser.error('Output inventory exists. Reuse it for embedding or select a new --root.')
    questions = Path('results/questions.json')
    if digest(questions) != TRAIN_INPUT:
        parser.error('Expected original results/questions.json')
    meta = json.loads((args.source / 'manifest.json').read_text())
    tmp = root / 'inventory.part'
    tmp.unlink(missing_ok=True)
    uri = (args.source / 'inventory.db').resolve().as_uri() + '?mode=ro'
    db = sqlite3.connect(tmp)
    try:
        with sqlite3.connect(uri, uri=True) as src:
            src.backup(db)
        meta = rebuild(db, meta, json.loads(questions.read_text())[0])
        db.commit()
    finally:
        db.close()
    (root / 'manifest.json').write_text(json.dumps(meta, indent=2))
    tmp.replace(root / 'inventory.db')
    print(
        root,
        meta['body_counts'],
        meta['eval_windows'],
        'eval windows',
        meta['train_windows'],
        'train windows',
    )


if __name__ == '__main__':
    main()
