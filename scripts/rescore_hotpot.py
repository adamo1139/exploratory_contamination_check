"""Rescore the released uibk top 100 and Chopper on fixed HotpotQA subsets."""

import argparse
import csv
import gzip
import json
import math
from collections import defaultdict
from pathlib import Path
from statistics import mean

TASK = 'HotpotQAHardNegatives'
DATA = 'mteb/HotpotQA_test_top_250_only_w_correct-v2'
AUTHOR = '617612fa63afcb60e3b134bed8b7216a99707c37'
AUDIT = 'c35ab010ceabeead189cfa05ff5c415512f90289'
TOP = Path('data/chopper_demo_repo/examples/hotpotqa_hn/uibk-embedding-v1_top100.json.gz')
OUT = Path('results/hotpot')


def flags(candidates):
    docs = defaultdict(set)
    with open('docs/hotpotqa/matches.csv') as f:
        for r in csv.DictReader(f):
            docs[r['qid']].add(r['cid'])
    with open('docs/mteb_review/shortlist.csv') as f:
        questions = {r['query_id'].split('/', 1)[1] for r in csv.DictReader(f) if r['task'] == TASK}
    all_ids = set(candidates)
    affected = set(docs) | questions
    if (len(all_ids), len(docs), len(questions), len(affected)) != (
        1000,
        604,
        47,
        606,
    ) or affected - all_ids:
        raise ValueError('Unexpected audit snapshot or query IDs')
    exposed = {q for q in docs if docs[q].intersection(candidates[q])}
    print(
        'Matching positives retrieved at 100:',
        len(exposed),
        'questions,',
        sum(len(docs[q].intersection(candidates[q])) for q in exposed),
        'passages across queries',
    )
    with (OUT / 'flags.csv').open('w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['qid', 'question_flag', 'positive_match', 'match_in_top100', 'exclude_union'])
        for q in candidates:
            w.writerow([q, q in questions, q in docs, q in exposed, q in affected])
    return docs, {
        'all': all_ids,
        'drop passages': all_ids - docs.keys(),
        'drop union': all_ids - affected,
        'union only': affected,
    }


def load(config, revision=AUTHOR):
    from datasets import load_dataset

    return load_dataset(DATA, config, revision=revision, split='test')


def positives(revision):
    rel = defaultdict(dict)
    for r in load('default', revision):
        if r['score'] > 0:
            rel[str(r['query-id'])][str(r['corpus-id'])] = float(r['score'])
    return rel


def ndcg10(ids, gold):
    def dcg(gains):
        return sum(g / math.log2(i + 2) for i, g in enumerate(gains))

    return dcg([gold.get(d, 0) for d in ids[:10]]) / dcg(sorted(gold.values(), reverse=True)[:10])


def rerank(candidates, matches):
    import torch

    if not torch.cuda.is_available():
        raise RuntimeError('CUDA required')
    from chopper_rag import Chopper

    qs = {str(r['_id']): r['text'] for r in load('queries')}
    docs = {
        str(r['_id']): ((r['title'] + ' ' + r['text']).strip() if r['title'] else r['text'])
        for r in load('corpus')
    }
    model = Chopper.from_pretrained(variant='base', device='cuda')
    ranked = {}
    # Score retained queries first, then complete the full-run replication.
    for q in sorted(candidates, key=lambda q: q in matches):
        ids = candidates[q]
        ranked[q] = [ids[i] for i, _ in model.rerank(qs[q], [docs[d] for d in ids])]
        if len(ranked) % 50 == 0:
            print('Reranked', len(ranked))
    (OUT / 'chopper.json').write_text(json.dumps({'ranked': ranked}))
    return ranked


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--flags-only', action='store_true')
    mode.add_argument('--gpu', action='store_true')
    mode.add_argument('--predictions', type=Path, help='JSON from the author’s run.py --out')
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    with gzip.open(TOP) as f:
        candidates = json.load(f)
    if any(len(ids) != 100 or len(set(ids)) != 100 for ids in candidates.values()):
        raise ValueError('Expected 100 distinct documents per question')
    matches, groups = flags(candidates)
    if args.flags_only:
        return
    rel = positives(AUTHOR)
    if (
        rel != positives(AUDIT)
        or rel.keys() != candidates.keys()
        or any(ids - rel[q].keys() for q, ids in matches.items())
    ):
        raise ValueError('Positive relevance labels or IDs differ across snapshots')

    def report(name, rankings, reference):
        if rankings.keys() != candidates.keys():
            raise ValueError('Incomplete predictions')
        scores = {}
        for q, ids in rankings.items():
            if len(ids) < 10 or len(ids) != len(set(ids)) or set(ids) - set(candidates[q]):
                raise ValueError(f'Invalid ranking for {q}')
            scores[q] = ndcg10(ids, rel[q])
        if round(mean(scores.values()), 3) != reference:
            print('WARNING: reproduction differs from published', reference)
        for label, subset in groups.items():
            print(name, label, len(subset), 'NDCG@10', f'{mean(scores[q] for q in subset):.6f}')
        with (OUT / f'{name}.csv').open('w', newline='') as f:
            w = csv.writer(f)
            w.writerow(['qid', 'ndcg10'])
            w.writerows(scores.items())

    report('uibk', candidates, 0.810)
    if args.gpu:
        report('chopper', rerank(candidates, matches), 0.876)
    elif args.predictions:
        report('chopper', json.loads(args.predictions.read_text())['ranked'], 0.876)


if __name__ == '__main__':
    main()
