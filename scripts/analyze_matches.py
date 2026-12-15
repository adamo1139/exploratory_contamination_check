"""Reconcile the December audit's saved rankings, judgments and BGE comparison offline."""

import csv
import json
import random
import re
import sqlite3
from collections import Counter, defaultdict
from pathlib import Path
import numpy as np
from judge_pairs import MODEL, LABELS, output_dir, pairs

ROOT = Path('results')
RUN = output_dir(ROOT, MODEL)
OUT = RUN / 'analysis'


def read(path, delimiter=','):
    with path.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter=delimiter))


def save(name, rows):
    with (OUT / name).open('w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def key(r):
    return r['language'], r.get('query_id', r.get('query')), int(r['train_id'])


def norm(s):
    return ' '.join(re.findall(r'\w+', s.lower()))


def train_language(refs):
    # The English QA collections and language-specific reranking splits used in this run.
    languages = set()
    for _, _, name, _ in refs:
        if name.startswith('rr_'):
            languages.add(name[3:])
        elif (
            name
            in 'triviaqa wiki2hop wiki1hop hpq w2 hop2 musique hotpot mqu hop1 qasper hop3 cm msc hop4'.split()
        ):
            languages.add('en')
        else:
            raise ValueError(name)
    if len(languages) != 1:
        raise ValueError(refs)
    return languages.pop()


def table(headers, rows):
    def line(cells):
        return (
            '| '
            + ' | '.join(str(x).replace('|', '&#124;').replace('\n', ' ') for x in cells)
            + ' |'
        )

    return '\n'.join([line(headers), line(['---'] * len(headers)), *map(line, rows)])


def main():
    summary = json.loads((RUN / 'summary.json').read_text())
    with sqlite3.connect((RUN / 'progress.sqlite').resolve().as_uri() + '?mode=ro', uri=True) as db:
        assert db.execute('pragma quick_check').fetchone() == ('ok',)
        done = dict(db.execute('select key,label from verdicts'))
    train, queries = json.loads((ROOT / 'questions.json').read_text())
    index = {(l, i): n for n, (l, i, _) in enumerate(queries)}
    with np.load(ROOT / 'bge_top20.npz') as data:
        bge = data['ids']
    assert (
        len(bge)
        == len(queries)
        == len(index)
        == summary['queries']
        == summary['fully_reviewed_queries']
    )
    review = read(RUN / 'review.csv')
    check = {key(r): r for r in review}
    luna = {key(r): r['label'] for r in read(ROOT / 'luna_review.csv') if r['scope'] == 'strict'}
    labels = Counter()
    ranks = defaultdict(Counter)
    scores = defaultdict(list)
    seen = set()
    hits = []
    by_query = defaultdict(set)
    earlier = Counter()
    for fingerprint, r in pairs(ROOT, MODEL):
        v = done[fingerprint]
        seen.add(fingerprint)
        labels[v] += 1
        k = key(r)
        if k in luna:
            earlier[luna[k], v] += 1
        for model in ('qwen8', 'kalm12'):
            if model + '_rank' in r:
                ranks[model, r[model + '_rank']][v] += 1
                scores[model, v].append(r[model + '_score'])
        if v != 'DIFFERENT':
            orig = check.pop(k)
            assert orig['verdict'] == v and all(orig[f] == str(val) for f, val in r.items())
        if v != 'SAME':
            continue
        i = index[k[:2]]
        refs = train[k[2]][1]
        lang = train_language(refs)
        cross = lang != k[0]
        b_rank = next((n for n, j in enumerate(bge[i], 1) if j == k[2]), None)
        tags = by_query[k[:2]]
        tags.add('cross' if cross else 'same_language')
        for name in ('qwen8', 'kalm12'):
            if name + '_rank' in r:
                tags.add(name)
        for depth in (1, 5, 20):
            if b_rank and b_rank <= depth:
                tags.add('bge' + str(depth))
        hits.append(
            dict(
                **orig,
                train_language=lang,
                cross_language=cross,
                dataset=' '.join(sorted({ref[2] for ref in refs})),
                bge_rank=b_rank,
                prior_strict=luna.get(k, ''),
                exact=norm(r['test_question']) == norm(r['train_question']),
            )
        )
    assert not check and seen == done.keys() and labels == summary['verdicts']
    assert (
        len(by_query) == summary['matched_queries']
        and sum(labels.values()) == summary['distinct_query_train_pairs']
    )
    for model in ('qwen8', 'kalm12'):
        assert (
            sum(model in tags for tags in by_query.values())
            == summary['by_encoder'][model]['matched_queries']
        )
    OUT.mkdir(exist_ok=True)
    save('all_pairs.csv', hits)
    langs = []
    for l, n in sorted(Counter(l for l, i in index).items()):
        qs = [tags for (lang, i), tags in by_query.items() if lang == l]
        ps = [h for h in hits if h['language'] == l]
        langs.append(
            dict(
                lang=l,
                queries=n,
                flagged=len(qs),
                percent=round(100 * len(qs) / n, 2),
                cross_queries=sum('cross' in t for t in qs),
                pairs=len(ps),
                cross_pairs=sum(h['cross_language'] for h in ps),
                qwen=sum('qwen8' in t for t in qs),
                kalm=sum('kalm12' in t for t in qs),
            )
        )
    save('languages.csv', langs)
    rankrows = [
        dict(model=m, rank=r, **{v: counts[v] for v in LABELS})
        for (m, r), counts in sorted(ranks.items())
    ]
    save('ranks.csv', rankrows)
    scorerows = [
        dict(
            model=m,
            verdict=v,
            **{f'p{p}': round(float(np.percentile(vals, p)), 4) for p in (10, 50, 90)},
        )
        for (m, v), vals in sorted(scores.items())
    ]
    save('scores.csv', scorerows)
    notes = read(Path('docs/judge_sample.tsv'), '\t')
    sample = random.Random(20261215).sample(hits, 60)
    assert list(map(key, sample)) == list(map(key, notes))
    annotated = [dict(h, **n) for h, n in zip(sample, notes)]
    save('sample.csv', annotated)
    results = Counter(n['assessment'] for n in notes)
    n_cross = sum('cross' in t for t in by_query.values())
    cp = sum(h['cross_language'] for h in hits)
    examples = read(Path('docs/judge_examples.tsv'), '\t')
    lookup = {key(h): h for h in hits}
    selected = [dict(lookup[key(r)], **r) for r in examples]
    save('examples.csv', selected)
    report = [
        '# WikipediaRerankingMultilingual question audit',
        f'{len(done):,} distinct requests cover {sum(labels.values()):,} pairs for {len(queries):,} evaluation questions. The checkpoint, rankings, review CSV and summary agree.',
        f'Qwen3.6 marked {len(hits):,} pairs SAME across {len(by_query):,} questions. Of those, {cp:,} pairs across {n_cross:,} questions have different language tags. {sum(h["exact"] for h in hits)} pairs match after lowercasing and joining Unicode word tokens.',
        'These are flags for review. Training languages come from rr_* split suffixes and the English QA collections. Evaluation languages come from the benchmark. Each query is keyed by language and ID.',
        '## Selected cross-language examples',
        'These six examples were selected for inspection separately from the random sample. Each ranked first with both encoders. The shared details come from the benchmark passage and the training KEEP excerpts.',
        table(
            [
                'ID',
                'Original evaluation question',
                'English translation',
                'Training question',
                'Training ID',
                'Shared detail',
            ],
            [
                [
                    r['language'] + ' ' + r['query_id'],
                    r['test_question'],
                    r['english'],
                    r['train_question'],
                    r['train_id'],
                    r['shared_detail'],
                ]
                for r in selected
            ],
        ),
        '## Random review of SAME pairs',
        f"Assistant assessment of 60 pairs sampled without replacement from the ordered SAME rows with Python seed 20261215. I classified {results['same']} as equivalent, {results['shared_answer']} as sharing an answer to different questions, {results['related']} as related and {results['different']} as different. The unit is a pair. A query may have several pairs. The review considered question wording and consulted cached excerpts for indirect references. This is a single review without independent human verification.",
        table(
            ['ID', 'Evaluation', 'Training', 'Assessment', 'Note'],
            [
                [
                    r['language'] + ' ' + r['query_id'],
                    r['test_question'],
                    r['train_question'],
                    r['assessment'],
                    r['note'],
                ]
                for r in annotated
            ],
        ),
        '## Flags by evaluation language',
        table(langs[0].keys(), [r.values() for r in langs]),
        '## Verdicts by retrieval rank',
        'A shared pair contributes to each encoder separately.',
        table(rankrows[0].keys(), [r.values() for r in rankrows]),
        '## Cosine similarity percentiles within each top five',
        table(scorerows[0].keys(), [r.values() for r in scorerows]),
        '## BGE retrieval coverage',
        'Counts below measure recovery of the same training IDs among the new SAME flags. BGE-only candidates outside the new union did not receive this judge assessment.',
        table(
            ['BGE depth', 'Flagged pairs recovered', 'Flagged questions with a recovered pair'],
            [
                [
                    d,
                    sum(0 < (h['bge_rank'] or 99) <= d for h in hits),
                    sum('bge' + str(d) in t for t in by_query.values()),
                ]
                for d in (1, 5, 20)
            ],
        ),
        '## Earlier strict evidence review',
        'The prior Luna labels include passage evidence. The new judge only saw question text. Counts join on language, evaluation ID and training ID.',
        table(
            ['Prior label', 'Prior total', *LABELS, 'Outside union'],
            [
                [v, c, *[earlier[v, l] for l in LABELS], c - sum(earlier[v, l] for l in LABELS)]
                for v, c in sorted(Counter(luna.values()).items())
            ],
        ),
    ]
    (OUT / 'report.md').write_text('\n\n'.join(report) + '\n')
    (OUT / 'all_pairs.md').write_text(
        '# All SAME flags in retrieval order\n\n'
        + table(
            [
                'Eval ID',
                'Evaluation question',
                'Training question',
                'Train language',
                'Train ID',
                'Qwen rank',
                'KaLM rank',
                'BGE rank (top 20)',
                'Prior strict label',
            ],
            [
                [
                    r['language'] + ' ' + r['query_id'],
                    r['test_question'],
                    r['train_question'],
                    r['train_language'],
                    r['train_id'],
                    r['qwen8_rank'],
                    r['kalm12_rank'],
                    r['bge_rank'] or '',
                    r['prior_strict'],
                ]
                for r in hits
            ],
        )
        + '\n'
    )
    print(OUT, results)


if __name__ == '__main__':
    main()
