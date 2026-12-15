"""Check completed judgments and export review.csv and summary.json offline."""

import argparse
import csv
import json
import sqlite3
from collections import Counter
from pathlib import Path

from judge_pairs import MODEL, output_dir, pairs, pending


def export(root, directory, model, done):
    counts = Counter()
    queries = {}
    by_encoder = {'qwen8': {}, 'kalm12': {}}
    fields = [
        'language',
        'query_id',
        'train_id',
        'qwen8_rank',
        'qwen8_score',
        'kalm12_rank',
        'kalm12_score',
        'test_question',
        'train_question',
        'verdict',
    ]
    path = directory / 'review.csv'
    with path.open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        for key, row in pairs(root, model):
            label = done.get(key, 'PENDING')
            counts[label] += 1
            query = (row['language'], row['query_id'])
            queries.setdefault(query, set()).add(label)
            for name, groups in by_encoder.items():
                if name + '_rank' in row:
                    groups.setdefault(query, set()).add(label)
            if label in ('SAME', 'UNCERTAIN'):
                writer.writerow(dict(row, verdict=label))
    summary = dict(
        model=model,
        queries=len(queries),
        distinct_query_train_pairs=sum(counts.values()),
        verdicts=dict(counts),
        matched_queries=sum('SAME' in v for v in queries.values()),
        fully_reviewed_queries=sum('PENDING' not in v for v in queries.values()),
    )
    summary['by_encoder'] = {
        name: dict(
            matched_queries=sum('SAME' in v for v in groups.values()),
            fully_reviewed_queries=sum('PENDING' not in v for v in groups.values()),
        )
        for name, groups in by_encoder.items()
    }
    (directory / 'summary.json').write_text(json.dumps(summary, indent=2) + '\n')
    print(summary)
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path('results'))
    parser.add_argument('--model', default=MODEL)
    args = parser.parse_args()
    directory = output_dir(args.root, args.model)
    path = directory / 'progress.sqlite'
    if not path.is_file():
        parser.error('Missing judgments. Run scripts/judge_pairs.py first.')
    with sqlite3.connect(path.resolve().as_uri() + '?mode=ro', uri=True) as db:
        done = dict(db.execute('SELECT key,label FROM verdicts'))
    if next(pending(args.root, args.model, done), None) is not None:
        parser.error('Incomplete judgments. Resume scripts/judge_pairs.py before evaluation.')
    export(args.root, directory, args.model, done)
    print('Reports saved in', directory)


if __name__ == '__main__':
    main()
