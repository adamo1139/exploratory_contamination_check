"""Validate saved AI reviews and report Wikipedia distractor matches by coverage."""
import argparse
import csv
import json
from collections import Counter, defaultdict
from math import comb
from pathlib import Path

from next_wikipedia import eligible, key
from snapshot_wikipedia import records
from review_wikipedia_partial import cell


def comparisons(root, out, pairs, refs, full, role='distractor'):
    sources = defaultdict(list)
    train_ids = {r['train_window'] for r in pairs}
    for r in records(root / 'train_refs.csv'):
        if r['chunk'] in train_ids:
            sources[r['chunk']].append(r)
    write(out / 'sources.csv', [r for group in sources.values() for r in group])
    groups = defaultdict(list)
    for r in pairs:
        for lang, qid, cid in sorted(refs[r['eval_window']]):
            groups[lang, (lang, qid) in full].append((qid, cid, r))
    lines = ['## Side-by-side passages', '',
             'Each page lists the evaluation and training window IDs and the first matching training source. '
             '[All training source locations](sources.csv) are keyed by training window ID. '
             'Shared pairs appear under each applicable question.', '']
    for (lang, done), group in sorted(groups.items()):
        group.sort(key=lambda t: (t[0], t[1], int(t[2]['qwen8_rank'])))
        links = []
        scope = 'complete' if done else 'incomplete'
        for start in range(0, len(group), 150):
            page = start // 150 + 1
            name = f'{lang}-{scope}-{page}.md'
            links.append(f'[{page}]({name})')
            content = [f'# {lang} · {scope} {role} coverage · page {page}', '',
                       '[Review summary](README.md)', '']
            for qid, cid, r in group[start:start+150]:
                a, b = key(r)
                src = sources[b][0]
                content.extend([f"### {qid} · {cid} · {r['review']}", '',
                                f"Windows {a} / {b} · Qwen rank {r['qwen8_rank']} · Bison {r['choice']} · "
                                f"`{src['file']}` line {src['line']} passage {src['passage']}", '',
                                cell(r['reason']), '', 'Evaluation | Training', '---|---',
                                cell(r['eval_text'])+' | '+cell(r['train_text']), ''])
            (out / name).write_text('\n'.join(content))
        lines.append(f"- {lang} · {scope} · " + ' '.join(links))
    return lines


def write(path, rows, *, fields=None):
    tmp = path.with_suffix('.tmp')
    with tmp.open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fields if fields is not None else list(rows[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    tmp.replace(path)


def load_batches(delta):
    pending = sorted(records(delta / 'pending.csv'), key=lambda r: tuple(map(int, key(r))))
    decisions = {}
    for file in sorted((delta / 'batches').glob('*.csv')):
        start, stop = map(int, file.stem.split('-'))
        batch = list(records(file))
        if not 0 <= start < stop <= len(pending) or (
            list(map(key, batch)) != list(map(key, pending[start:stop]))
        ):
            raise ValueError(f'Pair order mismatch in {file}')
        for r in batch:
            if key(r) in decisions or not r['reason'].strip() or r['review'] not in (
                'SAME', 'PARTIAL', 'DIFFERENT', 'UNCERTAIN'
            ):
                raise ValueError(f'Invalid or repeated row in {file}')
            decisions[key(r)] = (r['review'], r['reason'])
    return decisions


def report(root, merge=False):
    delta = root / 'delta'
    out = root / 'negatives'
    out.mkdir(exist_ok=True)
    complete = {}
    for r in records(root / 'coverage.csv'):
        if r['role'] == 'negative':
            q = r['lang'], r['qid']
            complete[q] = complete.get(q, True) and int(r['done']) == int(r['total'])
    full = {q for q, done in complete.items() if done}
    refs = defaultdict(set)
    for r in records(root / 'evaluation_refs.csv'):
        if float(r['score']) <= 0:
            refs[r['chunk']].add((r['lang'], r['qid'], r['cid']))
    decisions = load_batches(delta)
    all_rows = list(records(delta / 'review.csv'))
    by_key = {key(r): r for r in all_rows}
    if len(all_rows) != len(by_key) or not decisions.keys() <= by_key.keys():
        raise ValueError('Missing or duplicated pair IDs')
    hits = defaultdict(lambda: defaultdict(set))
    pairs = []
    reviewed = Counter()
    expected = set()
    for r in records(root / 'review.csv'):
        links = refs.get(r['eval_window'])
        if not links or r['choice'] not in ('SAME', 'PARTIAL'):
            continue
        for lang, qid, cid in links:
            hits[lang, qid]['raw'].add(cid)
        if not eligible(r):
            continue
        k = key(r)
        expected.add(k)
        base = by_key[k]
        if any(base[f] != r[f] for f in r):
            raise ValueError(f'Changed data for {k}')
        if k in decisions:
            if base['review'] != 'PENDING' and (base['review'], base['reason']) != decisions[k]:
                raise ValueError(f'Conflicting decision for {k}')
            base['review'], base['reason'] = decisions[k]
        label = base['review']
        reviewed[r['choice'], label] += 1
        pairs.append(dict(base, references=' '.join('/'.join(s) for s in sorted(links))))
        for lang, qid, cid in links:
            h = hits[lang, qid]
            h['selected'].add(cid)
            h[label].add(cid)
            if label in ('SAME', 'PARTIAL'):
                h['retained'].add(cid)
                h['rank'].add(int(base['qwen8_rank']))
    assert len(pairs) == len(expected) == sum(r['eval_window'] in refs for r in all_rows)
    pending = sum(r['review']=='PENDING' for r in pairs)
    print('Distractor pairs', len(pairs), 'pending', pending, 'other new reviews', len(decisions.keys()-expected))
    print(reviewed)
    if pending:
        if merge:
            raise ValueError('Distractor review incomplete')
        return
    write(out / 'pairs.csv', pairs)
    queries = []
    for q in sorted(complete):
        h = hits[q]
        if not complete[q] and not h['selected']:
            continue
        assert h['retained'] <= h['selected'] <= h['raw'] and len(h['raw']) <= 8
        queries.append(dict(lang=q[0], qid=q[1], complete=int(complete[q]),
                            raw=len(h['raw']), selected=len(h['selected']),
                            retained=len(h['retained']), same=len(h['SAME']),
                            partial=len(h['PARTIAL']), uncertain=len(h['UNCERTAIN']),
                            best_rank=min(h['rank'], default=''),
                            retained_ids=' '.join(sorted(h['retained']))))
    write(out / 'queries.csv', queries)
    summary = []
    for lang in sorted({q[0] for q in full}) + ['TOTAL']:
        subset = [hits[q] for q in full if lang in ('TOTAL',q[0])]
        row = dict(language=lang, questions=len(subset), distractors=8*len(subset))
        for field in ['raw','selected','SAME','PARTIAL','retained']:
            row[field+'_questions'] = sum(bool(h[field]) for h in subset)
            row[field+'_passages'] = sum(len(h[field]) for h in subset)
        row['uncertain_only'] = sum(bool(h['UNCERTAIN']) and not h['retained'] for h in subset)
        summary.append(row)
    write(out / 'summary.csv', summary)
    sizes = Counter(len(hits[q]['retained']) for q in full)
    sensitivity = []
    for n in range(1,9):
        expected_hits = sum(count*(1-comb(8-t,n)/comb(8,n)) for t,count in sizes.items())
        sensitivity.append(dict(distractors_sampled=n, expected_queries=round(expected_hits,3),
                                expected_rate=round(expected_hits/len(full),6)))
    write(out / 'sensitivity.csv', sensitivity)
    total = summary[-1]
    status = json.loads((root / 'status.json').read_text())
    lines = ['# Wikipedia distractor passage review', '',
             f"Snapshot `{root.name}` covers {status['done']:,} of {status['total']:,} Bison decisions. "
             f"Rates cover {len(full):,} questions with all eight distractors screened. "
             'Each passage is counted once per question, even when multiple training windows match it.', '',
             'Qwen3-Embedding-8B retrieved five training windows per evaluation window. '
             'The raw screen includes Bison SAME and PARTIAL. The selected set includes all SAME and only PARTIAL with confidence of at least 0.80. '
             'AI reviewers estimated the fraction of specific facts shared relative to the window with more claims. '
             'SAME starts at 90% and PARTIAL at 20%. Both count toward retained matches. '
             'DIFFERENT and UNCERTAIN are excluded. The estimates are qualitative and each new pair received one review.', '',
             'Language | Complete questions | Raw flags | Selected | Retained | Question rate | Matched distractors | Passage rate',
             '---|---:|---:|---:|---:|---:|---:|---:']
    for s in summary:
        lines.append(f"{s['language']} | {s['questions']:,} | {s['raw_questions']:,} | {s['selected_questions']:,} | "
                     f"{s['retained_questions']:,} | {s['retained_questions']/s['questions']:.2%} | "
                     f"{s['retained_passages']:,} / {s['distractors']:,} | {s['retained_passages']/s['distractors']:.2%}")
    lines += ['', f"Among the {len(full):,} complete questions, {total['SAME_questions']:,} have a SAME window "
              f"and {total['retained_questions']-total['SAME_questions']:,} have PARTIAL matches only. "
              f"Another {total['uncertain_only']:,} have uncertain evidence without a retained pair. "
              "A window can cover only part of a passage. The figures describe overlap with published training text, "
              "regardless of the training label.", '',
              '## Window pairs including incomplete questions', '',
              'Bison | SAME | PARTIAL | DIFFERENT | UNCERTAIN', '---|---:|---:|---:|---:']
    for label in ('SAME', 'PARTIAL'):
        lines.append(label + ' | ' + ' | '.join(str(reviewed[label,r]) for r in ('SAME','PARTIAL','DIFFERENT','UNCERTAIN')))
    lines += ['', '## Effect of counting multiple distractors', '',
              'The table averages uniformly over every subset of the indicated size within each question. '
              'It uses the observed number of retained distractors per question and requires no independence assumption.', '',
              'Distractors per question | Expected share with a match', '---:|---:']
    lines.extend(f"{r['distractors_sampled']} | {r['expected_rate']:.2%}" for r in sensitivity)
    lines += ['', '[Window pairs and evidence](pairs.csv) · [Query counts](queries.csv) · [Summary](summary.csv) · [Sensitivity](sensitivity.csv)', '']
    lines.extend(comparisons(root, out, pairs, refs, full))
    (out / 'README.md').write_text('\n'.join(lines)+'\n')
    print(total, sizes)
    if merge:
        for k, (label,reason) in decisions.items():
            r = by_key[k]
            if r['review'] != 'PENDING' and (r['review'], r['reason']) != (label, reason):
                raise ValueError(k)
            r['review'], r['reason'] = label, reason
        write(delta / 'review.csv', all_rows)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('snapshot', type=Path)
    parser.add_argument('--merge', action='store_true')
    args = parser.parse_args()
    report(args.snapshot, args.merge)
