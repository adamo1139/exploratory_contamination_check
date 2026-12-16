"""Merge reviewed Wikipedia pairs and summarize relevant passages and joint coverage."""
import argparse
from collections import Counter, defaultdict
from pathlib import Path

from next_wikipedia import eligible, key
from review_wikipedia_negatives import comparisons, load_batches, write
from snapshot_wikipedia import records


def report(root):
    delta = root / 'delta'
    out = root / 'positives'
    out.mkdir(exist_ok=True)
    data = list(records(delta / 'review.csv'))
    by_key = {key(r): r for r in data}
    decisions = load_batches(delta)
    queue = delta / 'positive_queue.csv'
    if not queue.exists():
        write(queue, [r for r in data if r['review'] == 'PENDING'], fields=list(data[0]))
    fresh = {key(r) for r in records(queue)}
    if len(by_key) != len(data) or not (fresh | decisions.keys()) <= by_key.keys():
        raise ValueError('Missing or duplicated pairs')
    for k, (label, reason) in decisions.items():
        r = by_key[k]
        if r['review'] != 'PENDING' and (r['review'], r['reason']) != (label, reason):
            raise ValueError(f'Prior judgment changed for {k}')
        r.update(review=label, reason=reason)
    print('New positive-only decisions', Counter(by_key[k]['review'] for k in fresh))
    if any(r['review']=='PENDING' for r in data):
        print('Review still in progress')
        return
    full = set()
    for r in records(root / 'coverage.csv'):
        if r['role']=='positive':
            if int(r['done']) != int(r['total']):
                raise ValueError('Incomplete relevant passage coverage')
            full.add((r['lang'], r['qid']))
    refs = defaultdict(set)
    negative = set()
    for r in records(root / 'evaluation_refs.csv'):
        if float(r['score']) > 0:
            refs[r['chunk']].add((r['lang'],r['qid'],r['cid']))
        else:
            negative.add(r['chunk'])
    if any(a in negative or a not in refs for a,b in fresh):
        raise ValueError('Non-positive or mixed-role pair in positive queue')
    hits = defaultdict(lambda: defaultdict(set))
    pairs, seen = [], set()
    for r in records(root / 'review.csv'):
        if r['choice'] not in ('SAME','PARTIAL'):
            continue
        links = refs.get(r['eval_window'], set())
        for lang,qid,cid in links:
            hits[lang,qid]['raw'].add(cid)
        if not eligible(r):
            continue
        k = key(r)
        item = by_key[k]
        if k in seen or any(item[f] != r[f] for f in r) or not item['reason'].strip():
            raise ValueError(f'Duplicate, changed or unexplained pair {k}')
        seen.add(k)
        if links:
            pairs.append(dict(item, references=' '.join('/'.join(s) for s in sorted(links))))
        for lang,qid,cid in links:
            h = hits[lang,qid]
            h['selected'].add(cid)
            h[item['review']].add(k)
            if item['review'] in ('SAME','PARTIAL'):
                h['retained'].add(cid)
                h['rank'].add(int(item['qwen8_rank']))
                h['from_'+item['choice']].add(k)
    if seen != by_key.keys() or not hits.keys() <= full:
        raise ValueError('Pair or query inventory mismatch')
    neg = {(r['lang'],r['qid']):int(r['retained']) for r in records(root/'negatives/queries.csv')
           if r['complete']=='1'}
    queries = []
    for q in sorted(full):
        h = hits[q]
        assert h['retained'] <= h['selected'] <= h['raw'] and len(h['raw']) <= 1
        queries.append(dict(lang=q[0], qid=q[1], raw=len(h['raw']), selected=len(h['selected']),
                            retained=len(h['retained']), same=int(bool(h['SAME'])),
                            partial_only=int(bool(h['PARTIAL']) and not h['SAME']),
                            uncertain_only=int(bool(h['UNCERTAIN']) and not h['retained']),
                            best_rank=min(h['rank'], default=''), distractors=neg.get(q,'')))
    summary = []
    for lang in sorted({q[0] for q in full}) + ['TOTAL']:
        group = [r for r in queries if lang in (r['lang'],'TOTAL')]
        summary.append(dict(language=lang, questions=len(group),
                            **{f:sum(r[f] for r in group) for f in
                               ['raw','selected','same','partial_only','uncertain_only','retained']}))
    joint = Counter((bool(hits[q]['retained']),bool(n)) for q,n in neg.items())
    print(summary[-1], joint)
    write(out/'pairs.csv',pairs)
    write(out/'new.csv', [r for r in pairs if key(r) in fresh], fields=list(pairs[0]))
    write(out/'queries.csv',queries)
    write(out/'summary.csv',summary)
    lines = ['# Wikipedia relevant passage review', '',
             f"Snapshot `{root.name}` includes all {len(full):,} relevant passages. "
             "Questions are counted once per language and ID, even if several training windows match.", '',
             'Qwen3-Embedding-8B retrieved five training windows per evaluation window. Raw flags include all Bison SAME and PARTIAL pairs. '
             'Review covered all SAME pairs and PARTIAL pairs with confidence of at least 0.80. '
             'AI reviewers estimated the fraction of shared claims relative to the window with more claims. '
             'SAME starts at 90% and PARTIAL at 20%. The counts exclude uncertain and rejected pairs. '
             'Each new pair received one review. A window may cover only part of the passage.', '',
             'Language | Questions | Raw flags | Selected | SAME | PARTIAL only | Retained | Rate',
             '---|---:|---:|---:|---:|---:|---:|---:']
    for s in summary:
        lines.append(' | '.join([s['language'],*(f'{s[f]:,}' for f in
                     ['questions','raw','selected','same','partial_only','retained']),
                     f"{s['retained']/s['questions']:.2%}"]))
    lines += ['', '## Window pair decisions', '',
              'Scope | SAME | PARTIAL | DIFFERENT | UNCERTAIN', '---|---:|---:|---:|---:']
    for name,group in [('New positive-only pairs',[r for r in pairs if key(r) in fresh]),
                       ('All relevant pairs',pairs)]:
        counts=Counter(r['review'] for r in group)
        lines.append(name+' | '+' | '.join(f'{counts[t]:,}' for t in ('SAME','PARTIAL','DIFFERENT','UNCERTAIN')))
    lines += ['', '## Questions with all eight distractors screened', '',
              f"Only {len(neg):,} questions have complete coverage for both roles. "
              f"Of these, {joint[1,0]:,} have relevant matches only, {joint[0,1]:,} have distractor matches only, "
              f"{joint[1,1]:,} have both and {joint[0,0]:,} have neither. "
              f"The combined rate is {1-joint[0,0]/len(neg):.2%} for this subset.", '',
              '[New pairs](new.csv) · [All relevant pairs](pairs.csv) · [Queries](queries.csv) · [Summary](summary.csv) · [Distractor review](../negatives/README.md)', '']
    lines.extend(comparisons(root,out,pairs,refs,full,'relevant passage'))
    (out/'README.md').write_text('\n'.join(lines)+'\n')
    write(delta/'review.csv',data)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('snapshot',type=Path)
    report(parser.parse_args().snapshot)
