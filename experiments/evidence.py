"""Reconstruct KEEP evidence by source passage and cache all test candidates."""
from audit import *
import collections, csv, hashlib
import numpy as np

def prepare_evidence():
    train, queries = json.loads((OUT/'questions.json').read_text())
    group = {norm(q):i for i,(q,refs) in enumerate(train)}
    evidence = {}
    counts = collections.Counter()
    with (OUT/'keep_refs.csv').open('w') as stream:
        writer=csv.writer(stream)
        writer.writerow(['keep_id','train_id','file','line','passage_index'])
        for f in FILES:
            labels = collections.defaultdict(collections.deque)
            for _,r in rows(f.with_name(f.name.replace('ctx_','qw_'))):
                labels[r['dataset'],r['row']].append(r['spans'])
            counts['duplicate_keys']+=sum(len(v)-1 for v in labels.values())
            for n,r in rows(f):
                counts['rows']+=1
                spans=labels[r['dataset'],r['row']].popleft()
                passages=collections.defaultdict(list)
                for p,s,e in spans:
                    text=r['passages'][p]['text']
                    if not 0<=s<e<=len(text):
                        counts['invalid_offsets']+=1
                        continue
                    passages[p].append((s,e))
                for p,intervals in passages.items():
                    merged=[]
                    for s,e in sorted(intervals):
                        if merged and s<=merged[-1][1]:
                            merged[-1][1]=max(e,merged[-1][1])
                        else: merged.append([s,e])
                    text=r['passages'][p]['text']
                    quote=' '.join(' '.join(text[s:e] for s,e in merged).split())
                    if not quote:continue
                    k=evidence.setdefault(quote,len(evidence))
                    writer.writerow([k,group[norm(r['question'])],str(f.relative_to(TRAIN)),n,p])
                    counts['passage_refs']+=1
            assert not any(labels.values())
            print(f.name,len(evidence),counts,flush=True)
    (OUT/'keep.json').write_text(json.dumps(list(evidence),ensure_ascii=False))
    qids={(l,q):i for i,(l,q,_) in enumerate(queries)}
    rel={(l,r['corpus-id']):(qids[l,r['query-id']],int(r['score'])) for l,r in test('qrels')}
    docs=[[i,pos,r['_id'],r['text']] for l,r in test('corpus') for i,pos in [rel[l,r['_id']]]]
    docs.sort(key=lambda x:(x[0],-x[1]))
    assert len(docs)==216000 and all(i==j//9 and pos==int(j%9==0) for j,(i,pos,_,_) in enumerate(docs))
    (OUT/'test_docs.json').write_text(json.dumps(docs,ensure_ascii=False))
    print('test docs',len(docs),'unique',len(set(x[3] for x in docs)))

if __name__=='__main__': prepare_evidence()
