"""Check the local judge on fixed multilingual cases, in both question orders."""

import argparse
import csv
import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import judge_pairs as judge
from audit_stages import FIRST_PORT, JUDGE_GPU_GROUPS, REVISION

CASES = Path(__file__).with_name('judge_cases.tsv')


def load_cases(path=CASES):
    with path.open(encoding='utf-8', newline='') as stream:
        cases = list(csv.DictReader(stream, delimiter='\t'))
    seen = set()
    for i, row in enumerate(cases, 1):
        pair = frozenset((row['test_question'], row['train_question']))
        if (
            row['expected'] not in judge.LABELS
            or len(pair) != 2
            or pair in seen
            or not all(row.values())
        ):
            raise ValueError(f'Invalid or repeated pair at case {i}')
        seen.add(pair)
    if {r['expected'] for r in cases} != set(judge.LABELS):
        raise ValueError('Validation requires all three labels')
    return cases


def predict(indexed):
    index, case = indexed
    # Keep both orientations on the same replica. Rotate assignments across categories.
    port = FIRST_PORT + (index + index // 4) % len(JUDGE_GPU_GROUPS)
    base = f'http://127.0.0.1:{port}/v1'
    a, b = case['test_question'], case['train_question']

    def ask(first, second):
        pair = dict(test_question=first, train_question=second)
        return judge.call(base, judge.MODEL, (index + 1, pair))[1]

    return dict(case, case_id=index + 1, port=port, forward=ask(a, b), reverse=ask(b, a))


def score(rows, order):
    labels = judge.LABELS
    counts = Counter((r['expected'], r[order]) for r in rows)
    matrix = {g: {p: counts[g, p] for p in labels} for g in labels}
    tp = counts['SAME', 'SAME']
    predicted = sum(matrix[g]['SAME'] for g in labels)
    categories = {}
    for row in rows:
        group = categories.setdefault(row['category'], dict(correct=0, total=0))
        group['total'] += 1
        group['correct'] += row['expected'] == row[order]
    return dict(
        accuracy=sum(counts[g, g] for g in labels) / len(rows),
        same_precision=tp / predicted if predicted else None,
        same_recall=tp / sum(matrix['SAME'].values()),
        false_same=predicted - tp,
        confusion_expected_by_predicted=matrix,
        by_category=categories,
    )


def report(rows, out):
    out.mkdir(parents=True, exist_ok=True)
    with (out / 'verdicts.tsv').open('w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys(), delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    summary = dict(
        model=judge.MODEL,
        configured_revision=REVISION,
        request=judge.body(judge.MODEL, '', ''),
        cases=len(rows),
        order_disagreements=sum(r['forward'] != r['reverse'] for r in rows),
    )
    for order in ('forward', 'reverse'):
        result = score(rows, order)
        summary[order] = result
        print(
            order,
            'accuracy',
            round(result['accuracy'], 4),
            'SAME precision',
            result['same_precision'],
            'SAME recall',
            result['same_recall'],
            'false SAME',
            result['false_same'],
        )
        print('Expected / predicted', *judge.LABELS)
        for label, counts in result['confusion_expected_by_predicted'].items():
            print(label, *counts.values())
    (out / 'summary.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2) + '\n')
    print('Order disagreements', summary['order_disagreements'])
    for r in rows:
        if not r['expected'] == r['forward'] == r['reverse']:
            print(
                f"#{r['case_id']} {r['category']} expected {r['expected']}, got {r['forward']} / {r['reverse']}"
            )
    print('Reports in', out)
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--preview', action='store_true', help='Check the cases offline')
    parser.add_argument('--workers', type=int, default=16)
    args = parser.parse_args()
    if args.workers < 1:
        parser.error('workers must be positive')
    cases = load_cases()
    print(
        len(cases),
        'pairs,',
        2 * len(cases),
        'requests',
        dict(Counter(c['expected'] for c in cases)),
        flush=True,
    )
    if args.preview:
        return
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        rows = list(pool.map(predict, enumerate(cases)))
    out = (
        Path('results/validation')
        / judge.fingerprint([judge.body(judge.MODEL, '', ''), REVISION, cases])[:16]
    )
    report(rows, out)


if __name__ == '__main__':
    main()
