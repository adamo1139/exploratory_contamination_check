"""Matched SQuAD comparison for the wiki1hop subset. Model and search require CUDA."""
import argparse
import csv
import hashlib
import json
import random
import re
from collections import defaultdict
import numpy as np
from audit import ROOT, OUT, norm, words

def stratum(question, text):
    q = words(question.lower())
    if not q or not 5 <= len(words(text)) <= 100:
        return None
    kind = q[0] if q[0] in ('who','when','where','which','what','how','why') else 'other'
    return kind, len(q)//4, len(words(text))//10

def prepare(train, keep):
    raw = (ROOT/'control/train-v1.1.json').read_bytes()
    assert hashlib.sha256(raw).hexdigest() == '3527663986b8295af4f7fcdff1ba1ff3f72d07d61a20f487cb238a6ef92fd955'
    rng = random.Random(74381)
    used_q = {norm(q) for q,_ in train}
    used_e = {norm(e) for e in keep}
    pool = defaultdict(list)
    for article in json.loads(raw)['data']:
        for paragraph in article['paragraphs']:
            ctx = paragraph['context']
            boundaries = [0]+[m.end() for m in re.finditer(r'(?<=[.!?])\s+',ctx)]+[len(ctx)]
            for qa in paragraph['qas']:
                q = qa['question']
                a = qa['answers'][0]
                s = a['answer_start']
                end = s+len(a['text'])
                if ctx[s:end] != a['text']: continue
                sentence = ctx[max(b for b in boundaries if b<=s):min(b for b in boundaries if b>=end)].strip()
                key = stratum(q,sentence)
                if key and norm(q) not in used_q and norm(sentence) not in used_e:
                    pool[key].append((qa['id'],q,sentence))
    for group in pool.values(): rng.shuffle(group)
    refs = defaultdict(list)
    with (OUT/'keep_refs.csv').open() as stream:
        for r in csv.DictReader(stream):
            i = int(r['train_id'])
            if r['file']=='wikipedia_chains/ctx_wtrain.jsonl' and any(x[2]=='wiki1hop' for x in train[i][1]):
                refs[i].append(int(r['keep_id']))
    candidates = [(i,v[0]) for i,v in refs.items() if len(v)==1]
    rng.shuffle(candidates)
    pairs = []
    selected = set()
    for i,k in candidates:
        key = stratum(train[i][0],keep[k])
        if not key or norm(keep[k]) in selected: continue
        while pool[key]:
            ident,q,sentence = pool[key].pop()
            if norm(q) in used_q or norm(sentence) in used_e: continue
            used_q.add(norm(q))
            used_e.add(norm(sentence))
            selected.add(norm(keep[k]))
            pairs.append([i,k,ident,q,sentence])
            break
    assert len(pairs)>1000
    print('Matched pairs per arm',len(pairs))
    for arm,values in [('wiki1hop',[(train[i][0],keep[k]) for i,k,*_ in pairs]),
                       ('SQuAD',[(q,e) for _,_,_,q,e in pairs])]:
        print(arm,'mean question and evidence words',np.mean([[len(words(q)),len(words(e))] for q,e in values],axis=0))
    (OUT/'control_pairs.json').write_text(json.dumps(pairs,ensure_ascii=False))
    return pairs

def joint(q_hits, d_hits, nq, nd):
    q=q_hits[:,:nq]
    d=d_hits[:,:nd].reshape(len(q),9,nd)
    return (q[:,None,:,None]==d[:,:,None,:]).any(axis=(2,3))

def summarize(a,b):
    def contrast(x):
        return x[:,0].astype(float)-x[:,1:].mean(axis=1)
    delta=contrast(a)-contrast(b)
    half=1.96*delta.std(ddof=1)/np.sqrt(len(delta))
    return [a[:,0].mean(),a[:,1:].mean(),b[:,0].mean(),b[:,1:].mean(),
            delta.mean(),delta.mean()-half,delta.mean()+half]

def run(train, queries, keep, pairs):
    import torch
    if not torch.cuda.is_available():
        raise SystemExit('CUDA required. No CPU fallback.')
    from semantic import encode
    print(torch.cuda.get_device_name())
    n=len(pairs)
    q=np.load(OUT/'bge.npy',mmap_mode='r')
    e=np.load(OUT/'bge_evidence.npy',mmap_mode='r')
    assert q.shape==(len(train)+len(queries),1024)
    assert e.shape==(len(keep)+9*len(queries),1024)
    control=encode([p[3] for p in pairs]+[p[4] for p in pairs],True,0)
    torch.cuda.empty_cache()
    def nearest(test,bank,k):
        def unit(x):
            return torch.nn.functional.normalize(torch.tensor(x,device='cuda',dtype=torch.float32),dim=1)
        bank=unit(bank)
        return torch.cat([(unit(chunk)@bank.T).topk(k).indices for chunk in
                          (test[i:i+1024] for i in range(0,len(test),1024))]).cpu().numpy()
    tq=nearest(q[len(train):],q[[p[0] for p in pairs]],20)
    te=nearest(e[len(keep):],e[[p[1] for p in pairs]],5)
    cq=nearest(q[len(train):],control[:n],20)
    ce=nearest(e[len(keep):],control[n:].astype(np.float16),5)
    np.savez(OUT/'control_neighbors.npz',tq=tq,te=te,cq=cq,ce=ce)
    langs=np.array([r[0] for r in queries])
    with (OUT/'control_summary.csv').open('w') as stream:
        w=csv.writer(stream)
        w.writerow(['language','question_k','evidence_k','wiki_pos','wiki_neg','squad_pos','squad_neg','gap_difference','ci_low','ci_high'])
        for nq,nd in [(1,1),(20,5)]:
            a,b=joint(tq,te,nq,nd),joint(cq,ce,nq,nd)
            for lang in ['all',*sorted(set(langs))]:
                mask=np.ones(len(langs),dtype=bool) if lang=='all' else langs==lang
                values=summarize(a[mask],b[mask])
                w.writerow([lang,nq,nd,*values])
                if lang=='all':
                    print(f'top {nq} x {nd} | wiki pos/neg, SQuAD pos/neg, gap difference and 95% CI (percentage points)')
                    print(np.round(np.array(values)*100,4))

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--prepare-only',action='store_true')
    args=parser.parse_args()
    train,queries=json.loads((OUT/'questions.json').read_text())
    keep=json.loads((OUT/'keep.json').read_text())
    pairs=prepare(train,keep)
    if not args.prepare_only: run(train,queries,keep,pairs)
