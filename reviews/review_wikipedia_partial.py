"""Build the Wikipedia PARTIAL > 0.80 review queue from a local snapshot."""
import argparse
import csv
import html
from collections import Counter, defaultdict
from pathlib import Path


def rows(path):
    with path.open(encoding='utf8', newline='') as f:
        yield from csv.DictReader(f)


def save(path, records):
    with path.open('w', encoding='utf8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(records[0]))
        writer.writeheader()
        writer.writerows(records)


def key(r):
    return r['eval_window'], r['train_window']


def cell(text):
    return html.escape(' '.join(text.split())).replace('|', '&#124;').replace('*', '&#42;')


def build(root):
    out = root / 'partial_gt80'
    out.mkdir(exist_ok=True)
    reviews = {}
    for name in ['partial_review_120', 'partial_gt80_notes']:
        path = root / (name + '.csv')
        if path.exists():
            for r in rows(path):
                if r['review']:
                    reviews[key(r)] = (r['review'], r['reason'], name)
    pairs = [r for r in rows(root / 'review.csv')
             if r['choice'] == 'PARTIAL' and float(r['p_PARTIAL']) > .8]
    pairs.sort(key=lambda r: -float(r['p_PARTIAL']))
    if not pairs:
        raise ValueError('No qualifying pairs')
    assert len(set(map(key, pairs))) == len(pairs)
    remaining = sorted((r for r in pairs if key(r) not in reviews),
                       key=lambda r: tuple(map(int, key(r))))
    for path in sorted((out / 'batches').glob('*.csv')):
        start, stop = map(int, path.stem.split('-'))
        batch = list(rows(path))
        if not (0 <= start < stop <= len(remaining)) or (
                list(map(key, batch)) != list(map(key, remaining[start:stop]))):
            raise ValueError(f'Batch does not match pending pair IDs in {path}')
        for r in batch:
            if (key(r) in reviews or not r['reason'].strip() or
                    r['review'] not in {'PARTIAL', 'SAME', 'DIFFERENT', 'UNCERTAIN'}):
                raise ValueError(f'Invalid or repeated review in {path}: {key(r)}')
            reviews[key(r)] = (r['review'], r['reason'], path.stem)
    refs = defaultdict(set)
    for r in rows(root / 'evaluation_refs.csv'):
        role = 'positive' if float(r['score']) > 0 else 'negative'
        refs[r['chunk']].add((r['lang'], r['qid'], role))
    complete = {}
    for r in rows(root / 'coverage.csv'):
        k = r['lang'], r['qid'], r['role']
        complete[k] = complete.get(k, True) and int(r['done']) == int(r['total'])
    groups = defaultdict(list)
    for r in pairs:
        links = sorted(refs[r['eval_window']])
        assert links
        r['references'] = ' '.join('/'.join(k) for k in links)
        r['review'], r['reason'], r['source'] = reviews.get(key(r), ('PENDING', '', ''))
        for k in links:
            groups[k].append(r)
    save(out / 'pairs.csv', pairs)
    for name, labels in [('retained', {'SAME', 'PARTIAL'}), ('uncertain', {'UNCERTAIN'})]:
        subset = [r for r in pairs if r['review'] in labels]
        if subset:
            save(out / f'{name}.csv', subset)
    queries = []
    pages = defaultdict(list)
    for k in sorted(groups, key=lambda x: -float(groups[x][0]['p_PARTIAL'])):
        lang, qid, role = k
        group = groups[k]
        c = Counter(r['review'] for r in group)
        best = min((int(r['qwen8_rank']) for r in group
                    if r['review'] in {'PARTIAL', 'SAME'}), default='')
        queries.append(dict(lang=lang, qid=qid, role=role, complete=int(complete[k]),
                            best_retained_rank=best,
                            max_p=group[0]['p_PARTIAL'], pairs=len(group),
                            retained=c['SAME']+c['PARTIAL'], uncertain=c['UNCERTAIN'],
                            rejected=c['DIFFERENT'], pending=c['PENDING']))
        page = pages[lang]
        page.append(f'## {qid} · {role}\n')
        for r in group:
            a, b = key(r)
            page.append(f"**{r['review']}** · windows {a} / {b} · Bison {float(r['p_PARTIAL']):.5f} · Qwen rank {r['qwen8_rank']}\n")
            if r['reason']:
                page.append(r['reason']+'\n')
            page.append(f"Evaluation | Training\n---|---\n{cell(r['eval_text'])} | {cell(r['train_text'])}\n")
    save(out / 'by_query.csv', queries)
    counts = Counter(r['review'] for r in pairs)
    total = len({k[:2] for k in groups})
    kept = len({k[:2] for k, g in groups.items() if any(r['review'] in ('PARTIAL','SAME') for r in g)})
    report = ['# Wikipedia passage review\n', f"Snapshot `{root.name}`. Bison chose PARTIAL with p_PARTIAL > 0.80. This score measures model confidence. Factual coverage is assessed separately.\n",
              f"{len(pairs):,} window pairs, {len(set(r['eval_window'] for r in pairs)):,} evaluation windows and {total:,} distinct language and query ID combinations. {kept:,} queries have a retained pair.\n",
              ' · '.join(f'{k} {v:,}' for k,v in counts.items())+'\n',
              'AI review estimates shared claims relative to the window with more claims. SAME starts at 90%, PARTIAL at 20%, DIFFERENT below 20%. UNCERTAIN marks unclear cases. This screen excludes pairs originally labeled SAME by Bison.\n',
              'See [review method](review_method.md), [all decisions](pairs.csv), [retained pairs](retained.csv), [uncertain pairs](uncertain.csv) and [query counts](by_query.csv). Language links open side-by-side comparisons.\n',
              'The table counts queries by role. Complete means every candidate for that role has a Bison decision. Retained means at least one reviewed SAME or PARTIAL. Rates use only complete queries.\n',
              'Language | Role | Flagged incl. unfinished | Complete overall | Complete flagged | Complete retained | Rate','---|---|---:|---:|---:|---:|---:']
    denominators = Counter((lang, role) for (lang, qid, role), done in complete.items() if done)
    for lang in sorted(pages):
        (out / f'{lang}.md').write_text('\n'.join(pages[lang]), encoding='utf8')
        for role in ['positive','negative']:
            g = [q for q in queries if q['lang']==lang and q['role']==role]
            if g:
                n = denominators[lang, role]
                hits = sum(q['complete'] and q['retained'] > 0 for q in g)
                rate = f'{hits/n:.2%}' if n else '—'
                report.append(f"[{lang}]({lang}.md) | {role} | {len(g)} | {n:,} | {sum(q['complete'] for q in g)} | {hits} | {rate}")
    for role in ['positive', 'negative']:
        finished = {k for k, done in complete.items() if done and k[2] == role}
        report.append(f'\n## Completed {role} queries\n')
        if not finished:
            report.append('No queries have complete coverage for this role.\n')
            continue
        flagged = finished.intersection(groups)
        ranks = {k: min((int(r['qwen8_rank']) for r in groups[k]
                         if r['review'] in {'PARTIAL', 'SAME'}), default=None) for k in flagged}
        hits = Counter(rank for rank in ranks.values() if rank is not None)
        n = sum(hits.values())
        report.append(f'{len(flagged):,} of {len(finished):,} queries passed the Bison cutoff. '
                      f'Review retained at least one pair for {n:,} ({n/len(finished):.2%}). '
                      'This percentage applies only to the covered queries and selected Bison class.\n')
        report.append('Best retained Qwen rank | Additional queries | Cumulative queries\n---|---:|---:')
        for rank in range(1, 6):
            report.append(f'{rank} | {hits[rank]} | {sum(hits[i] for i in range(1,rank+1))}')
    print('\n'.join(report))
    (out / 'README.md').write_text('\n'.join(report)+'\n', encoding='utf8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('snapshot', type=Path)
    build(parser.parse_args().snapshot)
