"""Count reviewed overlap and unresolved candidates on fully screened Wikipedia queries."""
import argparse
from collections import Counter, defaultdict
import csv
from pathlib import Path

from snapshot_wikipedia import records
from next_wikipedia import key


def analyze(root):
    complete = {}
    for r in records(root / 'coverage.csv'):
        q = r['lang'], r['qid']
        complete[q] = complete.get(q, True) and int(r['done']) == int(r['total'])
    full = {q for q, done in complete.items() if done}
    refs = defaultdict(set)
    for r in records(root / 'evaluation_refs.csv'):
        refs[r['chunk']].add((r['lang'], r['qid'], r['cid'], float(r['score']) > 0))

    hits = defaultdict(set)
    pending = Counter()
    seen = set()
    exact = []
    neg_docs = set()
    for r in records(root / 'delta/review.csv'):
        window = r['eval_window']
        if key(r) in seen or not refs[window]:
            raise ValueError(f'Duplicate or missing reference for {key(r)}')
        seen.add(key(r))
        unresolved = r['review'] == 'PENDING'
        identical = bool(r['eval_text'].strip()) and r['eval_text'] == r['train_text']
        if unresolved:
            pending[r['choice']] += 1
            if identical:
                exact.append(r)
        elif r['review'] not in ('SAME', 'PARTIAL'):
            continue
        for lang, qid, cid, positive in refs[window]:
            q = lang, qid
            if unresolved:
                hits['pending'].add(q)
                hits['pending_' + r['choice']].add(q)
                if identical:
                    hits['exact'].add(q)
                if positive:
                    hits['pending_positive'].add(q)
                elif q in full:
                    neg_docs.add((lang, qid, cid))
            else:
                hits['positive' if positive else 'negative'].add(q)

    known = hits['positive'] | hits['negative']
    supported = known | hits['exact']
    possible = known | hits['pending']
    print('Pending pairs', dict(pending), 'including identical windows', len(exact))
    print('Pending questions', len(hits['pending']), 'outside complete subset',
          len(hits['pending'] - full), 'with pending relevant passages', len(hits['pending_positive']))
    print('Distinct distractors with pending pairs in complete subset', len(neg_docs))
    print('Reviewed relevant passage hits across all languages', len(hits['positive']))
    out = root / 'delta'
    groups = dict(relevant=hits['positive'], distractor=hits['negative'], reviewed=known,
                  new_same=hits['pending_SAME'], new_partial=hits['pending_PARTIAL'],
                  new_exact=hits['exact'], supported=supported,
                  unresolved_only=possible - supported, possible=possible)
    print('language complete', *groups)
    with (out / 'progress.csv').open('w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['language','qid',*groups])
        for q in sorted(full):
            writer.writerow([*q, *(int(q in group) for group in groups.values())])
    for lang in sorted({q[0] for q in full}) + ['TOTAL']:
        subset = {q for q in full if lang == 'TOTAL' or q[0] == lang}
        print(lang, len(subset), *(len(subset & group) for group in groups.values()))
    with (out / 'pending_exact.csv').open('w', newline='') as f:
        if exact:
            writer = csv.DictWriter(f, fieldnames=list(exact[0]))
            writer.writeheader()
            writer.writerows(exact)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('snapshot', type=Path)
    analyze(parser.parse_args().snapshot)
