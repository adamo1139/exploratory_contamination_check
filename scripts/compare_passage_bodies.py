"""Find full evaluation texts in training with or without a leading title line."""

import argparse
import csv
from collections import defaultdict
from pathlib import Path
import re
import sqlite3

from prepare_passages import DEFAULT, WIKI, normalized


def reviewed_pairs():
    pairs = {}
    with open('docs/mteb_review/shortlist.csv') as f:
        for r in csv.DictReader(f):
            task, qid = r['query_id'].split('/', 1)
            pairs[task, r['language'], qid, int(r['train_id'])] = r['screen']
    with open('docs/wikipedia/combined.csv') as f:
        for r in csv.DictReader(f):
            if r['retained_pair'] == 'True':
                pairs[WIKI, r['language'], r['query_id'], int(r['train_id'])] = 'Retained'
    return pairs


def variants(text):
    yield 'full', '', text
    first, sep, body = text.partition('\n')
    if sep and 0 < len(first.strip()) <= 200 and body.strip():
        yield 'body', first.rstrip('\r'), body


def tokens(text):
    return ' '.join(re.findall(r'\w+', text))


def matches(db):
    # Index the smaller side. Check literal equality before lossy normalization.
    index = defaultdict(list)
    for doc, text in db.execute("SELECT id,text FROM docs WHERE side='eval'"):
        norm = normalized(text)
        key = tokens(norm)
        if key or norm:
            index[key or norm].append((doc, text, norm))
    for train, text in db.execute("SELECT id,text FROM docs WHERE side='train'"):
        found = set()
        for scope, prefix, target in variants(text):
            norm = normalized(target)
            key = tokens(norm)
            for doc, original, cleaned in index.get(key or norm, ()):
                if doc in found:
                    continue
                found.add(doc)
                mode = (
                    'verbatim'
                    if original == target
                    else 'normalized'
                    if norm == cleaned
                    else 'word_tokens'
                )
                yield doc, train, scope, mode, prefix, original


def report(db, root, pairs):
    totals = defaultdict(set)
    hits = defaultdict(lambda: [set() for _ in range(4)])
    for task, lang, qid, positive in db.execute(
        'SELECT DISTINCT task,lang,qid,score>0 FROM evaluation'
    ):
        totals[task, 'unjudged' if positive is None else str(positive)].add((lang, qid))
        totals[task, 'any'].add((lang, qid))
    with (root / 'body_matches.csv').open('w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(
            [
                'task',
                'lang',
                'qid',
                'cid',
                'score',
                'eval_doc',
                'train_doc',
                'scope',
                'match',
                'removed_line',
                'characters',
                'train_id',
                'file',
                'line',
                'passage',
                'same_group_review',
                'evaluation_text',
            ]
        )
        for doc, train, scope, mode, prefix, original in matches(db):
            for task, lang, qid, cid, score, tid, file, line, pos in db.execute(
                """
                SELECT e.task,e.lang,e.qid,e.cid,e.score,t.train_id,t.file,t.line,t.passage
                FROM evaluation e CROSS JOIN train t WHERE e.doc=? AND t.doc=?""",
                (doc, train),
            ):
                review = pairs.get((task, lang, qid, tid), '')
                writer.writerow(
                    [
                        task,
                        lang,
                        qid,
                        cid,
                        score,
                        doc,
                        train,
                        scope,
                        mode,
                        prefix,
                        len(original),
                        tid,
                        file,
                        line,
                        pos,
                        review,
                        original,
                    ]
                )
                sets = hits[task, 'unjudged' if score is None else str(int(score > 0))]
                for i, yes in enumerate(
                    (
                        mode == 'verbatim',
                        mode != 'word_tokens',
                        True,
                        review and mode != 'word_tokens',
                    )
                ):
                    if yes:
                        sets[i].add((lang, qid))
                        hits[task, 'any'][i].add((lang, qid))
    with (root / 'body_summary.csv').open('w', newline='') as f:
        writer = csv.writer(f)
        header = [
            'task',
            'positive',
            'queries',
            'verbatim',
            'normalized',
            'word_tokens',
            'normalized_same_group',
        ]
        writer.writerow(header)
        print(*header)
        for key, all_ids in sorted(totals.items()):
            row = [*key, len(all_ids), *map(len, hits[key])]
            writer.writerow(row)
            print(*row)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=DEFAULT)
    root = parser.parse_args().root
    with sqlite3.connect((root / 'inventory.db').resolve().as_uri() + '?mode=ro', uri=True) as db:
        report(db, root, reviewed_pairs())
