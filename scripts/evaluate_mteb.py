"""Export separate query-level Bison results for each additional MTEB board."""

import csv
import json
from collections import Counter, defaultdict

from compare_judges import read
import judge_bison as b
import judge_pairs as j
from prepare_mteb import ROOT, normalized, digest


def evaluate(root):
    out = b.directory(root)
    manifest = json.loads((root / 'manifest.json').read_text())
    if manifest['sha256'] != digest(root / 'questions.json'):
        raise ValueError('The prepared questions have changed.')
    train, queries = json.loads((root / 'questions.json').read_text())
    done = read(out / 'progress.sqlite')
    pairs = defaultdict(Counter)
    flags = defaultdict(lambda: defaultdict(set))
    seen = set()
    review = []
    expected = {(l, i) for l, i, _ in queries}
    reviewed = set()
    fields = [
        'task',
        'language',
        'query_id',
        'train_id',
        'test_question',
        'train_question',
        'qwen8_rank',
        'qwen8_score',
        'kalm12_rank',
        'kalm12_score',
        'verdict',
        'p_SAME',
        'p_DIFFERENT',
        'p_UNCERTAIN',
        'normalized_equal',
        'train_language',
        'sources',
        'hotpot_source',
    ]
    tmp = out / 'pairs.part.csv'
    with tmp.open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        for key, row in j.pairs(root, b.MODEL, b.body):
            if key not in done:
                raise SystemExit('Incomplete Bison run. Resume scripts/judge_bison.py --root results/mteb')
            seen.add(key)
            reviewed.add((row['language'], row['query_id']))
            task, qid = row['query_id'].split('/', 1)
            row['query_id'] = qid
            decision = json.loads(done[key])
            label = decision['choice']
            pairs[task][label] += 1
            refs = train[row['train_id']][1]
            sources = sorted({ref[2] for ref in refs})
            hotpot = bool({'hpq', 'hotpot'}.intersection(sources))
            languages = {s[3:] if s.startswith('rr_') else 'en' for s in sources}
            lang = next(iter(languages)) if len(languages) == 1 else 'und'
            if label == 'SAME':
                flags[task]['same'].add(qid)
                if lang not in ('und', row['language']):
                    flags[task]['cross'].add(qid)
                if hotpot:
                    flags[task]['hotpot'].add(qid)
                for name in ('qwen8', 'kalm12'):
                    if name + '_rank' in row:
                        flags[task][name].add(qid)
            if label == 'UNCERTAIN':
                flags[task]['uncertain'].add(qid)
            norm = normalized(row['test_question'])
            record = dict(
                row,
                task=task,
                verdict=label,
                train_language=lang,
                sources=' '.join(sources),
                hotpot_source=hotpot,
                normalized_equal=bool(norm and norm == normalized(row['train_question'])),
                **{'p_' + l: p for l, p in decision['probabilities'].items()}
            )
            writer.writerow(record)
            if label != 'DIFFERENT' or record['normalized_equal']:
                review.append(record)
    if reviewed != expected or set(pairs) != set(manifest['boards']):
        raise ValueError('Missing evaluation queries or task mismatch')
    tmp.replace(out / 'pairs.csv')
    with (out / 'review.csv').open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(sorted(review, key=lambda row: (row['task'], -row['p_SAME'])))
    rows = []
    for task, spec in manifest['boards'].items():
        f = flags[task]
        n = spec['count']
        row = dict(
            task=task,
            lang=spec['language'],
            split=spec['split'],
            queries=n,
            normalized_queries=spec['normalized_matches'],
            pairs=sum(pairs[task].values()),
            same_pairs=pairs[task]['SAME'],
            uncertain_pairs=pairs[task]['UNCERTAIN'],
            flagged_queries=len(f['same']),
            flag_percent=round(100 * len(f['same']) / n, 3),
            cross_language_queries=len(f['cross']),
            hotpot_source_queries=len(f['hotpot']),
            uncertain_without_same=len(f['uncertain'] - f['same']),
            qwen8_only=len(f['qwen8'] - f['kalm12']),
            kalm12_only=len(f['kalm12'] - f['qwen8']),
            both_encoders=len(f['kalm12'] & f['qwen8']),
        )
        rows.append(row)
        print(task, 'flagged', row['flagged_queries'], 'of', n)
    with (out / 'boards.csv').open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(len(seen), 'unique decisions. Reports in', out)
    return rows


if __name__ == '__main__':
    evaluate(ROOT)
