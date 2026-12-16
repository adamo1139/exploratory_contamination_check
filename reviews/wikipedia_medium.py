"""Prepare and summarize the second Wikipedia passage review without changing the first."""
import argparse
from collections import Counter, defaultdict
from pathlib import Path

from next_wikipedia import key
from review_wikipedia_negatives import write
from snapshot_wikipedia import records


def medium(row):
    return row['choice'] == 'PARTIAL' and .50 <= float(row['p_PARTIAL']) < .80


def prepare(root):
    folder = root / 'medium'
    folder.mkdir(exist_ok=True)
    high = {key(r) for r in records(root / 'delta/review.csv')}
    pairs = [dict(r, review='PENDING', reason='') for r in records(root / 'review.csv') if medium(r)]
    pairs.sort(key=lambda r: tuple(map(int, key(r))))
    ids = {key(r) for r in pairs}
    if len(ids) != len(pairs) or ids & high:
        raise ValueError('Duplicate or previously selected pair')
    for name in ['pending.csv', 'review.csv']:
        path = folder / name
        if not path.exists():
            write(path, pairs)
        elif [key(r) for r in records(path)] != list(map(key, pairs)):
            raise ValueError(f'Existing queue does not match {path}')
    print('Medium confidence pairs', len(pairs))


def report(root):
    refs = defaultdict(set)
    full = set()
    for r in records(root / 'coverage.csv'):
        if r['done'] != r['total']:
            raise ValueError('Incomplete Bison screening')
        full.add((r['lang'], r['qid']))
    for r in records(root / 'evaluation_refs.csv'):
        refs[r['chunk']].add((r['lang'], r['qid'], r['cid'], float(r['score']) > 0))
    hits = defaultdict(set)
    seen = set()
    for tier in ['delta', 'medium']:
        counts = Counter()
        for row in records(root / tier / 'review.csv'):
            if key(row) in seen or not refs[row['eval_window']]:
                raise ValueError(key(row))
            seen.add(key(row))
            label = row['review']
            counts[label] += 1
            if label in ('SAME', 'PARTIAL'):
                hits[tier].update(refs[row['eval_window']])
        print(tier, counts)
        if counts['PENDING']:
            raise ValueError('Finish review before reporting rates')
    rows = []
    for tier, passages in [('high', hits['delta']), ('medium', hits['medium']),
                           ('combined', hits['delta'] | hits['medium'])]:
        qs = {r[:2] for r in passages}
        positive = {r[:2] for r in passages if r[3]}
        negative = {r[:2] for r in passages if not r[3]}
        for lang in sorted({q[0] for q in full}) + ['TOTAL']:
            subset = {q for q in full if lang == 'TOTAL' or q[0] == lang}
            rows.append(dict(tier=tier, language=lang, questions=len(subset),
                             positive=len(positive & subset), negative=len(negative & subset),
                             both=len(positive & negative & subset), either=len(qs & subset),
                             passages=sum(r[:2] in subset for r in passages)))
        print(rows[-1])
    print('Additional questions', rows[-1]['either'] - next(
        r['either'] for r in rows if r['language'] == 'TOTAL' and r['tier'] == 'high'))
    write(root / 'medium/summary.csv', rows)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('snapshot', type=Path)
    parser.add_argument('--report', action='store_true')
    args = parser.parse_args()
    (report if args.report else prepare)(args.snapshot)
