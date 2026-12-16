"""Pull a Wikipedia snapshot and isolate new SAME and high-confidence PARTIAL pairs."""
import argparse
import csv
import json
from collections import Counter
from pathlib import Path

import snapshot_wikipedia as snapshot


def key(row):
    return row['eval_window'], row['train_window']


def eligible(row):
    return row['choice'] == 'SAME' or (
        row['choice'] == 'PARTIAL' and float(row['p_PARTIAL']) >= .80
    )


def prepare(root, previous):
    def info(folder):
        return json.loads((folder / 'status.json').read_text())

    now, old = info(root), info(previous)
    if any(now[k] != old[k] for k in ('run', 'total', 'k')) or now['done'] < old['done']:
        raise ValueError('Choose an earlier snapshot of the same Bison run')
    prior = {}
    for path in (previous / 'adjudication.csv', previous / 'partial_gt80/pairs.csv',
                 previous / 'delta/review.csv'):
        if not path.exists():
            continue
        for r in snapshot.records(path):
            if not eligible(r) or r['review'] in ('', 'PENDING'):
                continue
            if key(r) in prior and prior[key(r)]['review'] != r['review']:
                raise ValueError(f'Conflicting judgments for {key(r)}')
            prior[key(r)] = r
    if not prior:
        raise ValueError('No previous reviews found')
    pairs = [r for r in snapshot.records(root / 'review.csv') if eligible(r)]
    keys = set(map(key, pairs))
    if len(keys) != len(pairs) or not prior.keys() <= keys:
        raise ValueError('Repeated pair or prior pair missing from new snapshot')
    # Preserve decisions made since the original import when rerunning locally.
    dest = root / 'delta'
    dest.mkdir(exist_ok=True)
    target = dest / 'review.csv'
    if target.exists():
        for r in snapshot.records(target):
            if r['review'] not in ('', 'PENDING'):
                prior[key(r)] = r
    for r in pairs:
        prev = prior.get(key(r))
        if prev and any(prev[f] != r[f] for f in ('choice', 'eval_text', 'train_text')):
            raise ValueError(f'Changed window or verdict for {key(r)}')
        r['review'] = prev['review'] if prev else 'PENDING'
        r['reason'] = prev['reason'] if prev else ''
    pairs.sort(key=lambda r: (r['choice'] != 'SAME', *map(int, key(r))))
    print(f"Snapshot {root}, {now['done'] - old['done']:,} additional Bison decisions")
    # Existing review batches use positions in the original queue as identifiers.
    remaining = [r for r in pairs if r['review'] == 'PENDING']
    if not (dest / 'pending.csv').exists():
        queues = [('pending', remaining)]
    else:
        queues = []
    for name, group in [*queues, ('review', pairs), ('remaining', remaining)]:
        tmp = dest / f'{name}.tmp'
        with tmp.open('w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=list(pairs[0]))
            writer.writeheader()
            writer.writerows(group)
        tmp.replace(dest / f'{name}.csv')
        print(name, dict(Counter(r['choice'] for r in group)), dest / f'{name}.csv')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('host', nargs='?', default='adamo@adamo-rigga')
    parser.add_argument('--local', type=Path)
    parser.add_argument('--previous', type=Path, default=Path(
        'results/passage_review/wiki_bison/1f7bda6cda98b1ef-87000'))
    args = parser.parse_args()
    root = args.local or snapshot.pull(args.host)
    prepare(root, args.previous)
    snapshot.analyze(root)
