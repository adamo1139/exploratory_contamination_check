"""Compare complete Bison and Qwen runs and draw a blinded, stratified review sample."""

import argparse
import csv
import json
import random
import sqlite3
from collections import defaultdict

import judge_bison as b
import judge_pairs as j


def read(path):
    with sqlite3.connect(path.resolve().as_uri() + '?mode=ro', uri=True) as db:
        return dict(db.execute('select key,label from verdicts'))


def compare(root, size, seed):
    out = b.directory(root)
    if (out / 'blind.csv').exists():
        with (out / 'blind.csv').open(newline='') as f:
            if any(row['independent_label'] or row['notes'] for row in csv.DictReader(f)):
                raise SystemExit(
                    'Existing blind.csv contains annotations. Keep a separate copy before regenerating.'
                )
    scores = read(out / 'progress.sqlite')
    qwen = read(j.output_dir(root, j.MODEL) / 'progress.sqlite')
    groups = defaultdict(list)
    unique = set()
    queries = defaultdict(set)
    fields = [
        'language',
        'query_id',
        'train_id',
        'test_question',
        'train_question',
        'qwen8_rank',
        'qwen8_score',
        'kalm12_rank',
        'kalm12_score',
        'qwen',
        'bison',
        *['p_' + label for label in j.LABELS],
    ]
    tmp = out / 'pairs.part.csv'
    with tmp.open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        for key, row in j.pairs(root, b.MODEL, b.body):
            a, c = row['test_question'], row['train_question']
            qkey = j.fingerprint(j.body(j.MODEL, a, c))
            if key not in scores or qkey not in qwen:
                raise SystemExit('Incomplete judgments. Resume the missing run before comparing.')
            unique.add(key)
            answer = json.loads(scores[key])
            qlabel, blabel = qwen[qkey], answer['choice']
            qid = row['language'], row['query_id']
            queries[qid].add(blabel)
            row.update(
                qwen=qlabel,
                bison=blabel,
                **{'p_' + label: p for label, p in answer['probabilities'].items()}
            )
            writer.writerow(row)
            groups[qlabel, blabel].append((qid[0], qid[1], row['train_id'], a, c))
    tmp.replace(out / 'pairs.csv')
    matrix = {q: {l: len(groups[q, l]) for l in j.LABELS} for q in j.LABELS}
    summary = dict(
        queries=len(queries),
        unique_bison_requests=len(unique),
        pairs=sum(map(len, groups.values())),
        bison_matched_queries=sum('SAME' in s for s in queries.values()),
        bison_verdicts={l: sum(matrix[q][l] for q in j.LABELS) for l in j.LABELS},
        qwen_rows_bison_columns=matrix,
        seed=seed,
        per_cell_limit=size,
    )
    rng = random.Random(seed)
    sample = []
    for (q, l), rows in sorted(groups.items()):
        n = min(size, len(rows))
        for r in rng.sample(rows, n):
            sample.append((*r, q, l, len(rows), n))
    rng.shuffle(sample)
    with (out / 'blind.csv').open('w', newline='') as f, (out / 'answer_key.csv').open(
        'w', newline=''
    ) as g:
        blind, lookup = csv.writer(f), csv.writer(g)
        blind.writerow(['id', 'test_question', 'train_question', 'independent_label', 'notes'])
        lookup.writerow(
            ['id', 'language', 'query_id', 'train_id', 'qwen', 'bison', 'population', 'sample_size']
        )
        for i, (lang, qid, tid, a, c, q, l, total, n) in enumerate(sample, 1):
            blind.writerow([i, a, c, '', ''])
            lookup.writerow([i, lang, qid, tid, q, l, total, n])
    report = json.dumps(summary, indent=2)
    (out / 'summary.json').write_text(report + '\n')
    print(report, out)
    return summary


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--per-cell', type=int, default=50)
    args = parser.parse_args()
    if args.per_cell < 1:
        parser.error('per-cell must be positive')
    compare(b.ROOT, args.per_cell, 20261215)
