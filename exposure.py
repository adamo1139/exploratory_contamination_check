"""Paired exposure analysis. The primary comparison is within each test query."""
from audit import *
import numpy as np
from collections import defaultdict
import csv,sys
from lexical import grams

def report(name,values,queries):
    values=np.asarray(values,dtype=float).reshape(len(queries),9)
    languages=np.array([l for l,q,t in queries])
    with (OUT/f'{name}_paired.csv').open('w') as stream:
        writer=csv.writer(stream)
        writer.writerow(['language','n','pos_mean','neg_mean','diff','ci_low','ci_high','pos_highest_tie_adjusted'])
        for lang in ['all',*sorted(set(languages))]:
            x=values if lang=='all' else values[languages==lang]
            pos=x[:,0]
            neg=x[:,1:].mean(axis=1)
            diff=pos-neg
            # Query-level normal approximation. Descriptive only for sparse outcomes.
            hw=1.96*diff.std(ddof=1)/np.sqrt(len(diff))
            top=x==x.max(axis=1,keepdims=True)
            wins=(top[:,0]/top.sum(axis=1)).mean()
            row=[lang,len(x),pos.mean(),neg.mean(),diff.mean(),diff.mean()-hw,diff.mean()+hw,wins]
            writer.writerow(row)
            if lang=='all':print(name,row,flush=True)

def lexical(keep,docs,queries):
    # A gram in a labelled span must also occur in its original passage.
    # Require it to be contiguous in both (avoid joins across separate spans).
    idx={(queries[i][0],doc):j for j,(i,pos,doc,text) in enumerate(docs)}
    by_ref={(f,n,p):int(k) for k,t,f,n,p in csv.reader((OUT/'keep_refs.csv').open()) if k!='keep_id'}
    candidates=defaultdict(list)
    for r in csv.DictReader((OUT/'lexical_hits.csv').open()):
        key=(r['file'],r['line'],r['passage_index'])
        if key in by_ref:
            candidates[key[0],int(key[1])].append((idx[r['language'],r['doc']],int(key[2]),by_ref[key]))
    hits=np.zeros(len(docs))
    with (OUT/'keep_lexical_hits.csv').open('w') as stream:
        writer=csv.writer(stream)
        writer.writerow(['lang','query','doc','positive','keep_id','file','line','passage_index','shared','total'])
        for f in FILES:
            path=str(f.relative_to(TRAIN))
            labels={(r['dataset'],r['row']):r['spans'] for _,r in rows(f.with_name(f.name.replace('ctx_','qw_')))}
            for n,r in rows(f):
                for j,p,k in candidates.get((path,n),[]):
                    i,pos,doc,text=docs[j]
                    target=grams(words(text.lower()))
                    source=r['passages'][p]['text']
                    shared=set()
                    for a,s,e in labels[r['dataset'],r['row']]:
                        if a!=p:continue
                        w=words(source[s:e].lower())
                        size=min(8,len(words(text.lower())))
                        shared.update(target.intersection(' '.join(w[b:b+size]) for b in range(len(w)-size+1)))
                    if shared:
                        hits[j]=max(hits[j],len(shared)/len(target))
                        writer.writerow([queries[i][0],queries[i][1],doc,pos,k,path,n,p,len(shared),len(target)])
    for tag,a in [('any',hits>0),('half',hits>=.5)]:
        print(tag,a[::9].sum(),a.sum()-a[::9].sum())
        report('keep_'+tag,a,queries)

def dense(name,keep,docs,queries,train):
    data=np.load(OUT/f'{name}_passage_top5.npz')
    scores,ids=data['scores'],data['ids']
    assert scores.shape==ids.shape==(len(docs),5)
    report(name+'_dense',scores[:,0],queries)
    refs=defaultdict(set)
    for k,t,*_ in list(csv.reader((OUT/'keep_refs.csv').open()))[1:]:
        refs[int(k)].add(int(t))
    q=dict(np.load(OUT/f'{name}_top20.npz'))
    joint=np.zeros(len(docs),dtype=bool)
    with (OUT/f'{name}_joint.csv').open('w') as stream:
        writer=csv.writer(stream)
        writer.writerow(['language','query','positive','doc','question_rank','passage_rank','question_score','passage_score','train_id','keep_id','test_question','train_question','test_passage','keep_text'])
        for j,(i,pos,doc,text) in enumerate(docs):
            for rank,k in enumerate(ids[j]):
                for t in refs[k].intersection(q['ids'][i]):
                    a=np.flatnonzero(q['ids'][i]==t)[0]
                    joint[j]=True
                    writer.writerow([*queries[i][:2],pos,doc,a+1,rank+1,q['scores'][i,a],scores[j,rank],t,k,queries[i][2],train[t][0],text,keep[k]])
    report(name+'_joint',joint,queries)
    print('joint pos, neg',joint[::9].sum(),joint.sum()-joint[::9].sum())

if __name__=='__main__':
    keep=json.loads((OUT/'keep.json').read_text())
    docs=json.loads((OUT/'test_docs.json').read_text())
    train,queries=json.loads((OUT/'questions.json').read_text())
    if len(sys.argv)==1:lexical(keep,docs,queries)
    else:dense(sys.argv[1],keep,docs,queries,train)
