"""Run from the project directory on Linux. Worker processes share the read-only index."""
from audit import *
import multiprocessing as mp
import collections, gc, csv

def grams(w):
    if len(w)<8:
        return {" ".join(w)} if len(w)>=4 else set()
    return {" ".join(w[i:i+8]) for i in range(len(w)-7)}

def build():
    global docs, lookup, short, counts
    docs, lookup, short, counts = [], {}, set(), []
    rel = {(l,r["corpus-id"]):(r["query-id"],r["score"]) for l,r in test("qrels")}
    for lang,r in test("corpus"):
        doc = r["_id"]
        w = words(((r["title"] or "")+" "+r["text"]).lower())
        g = grams(w)
        j = len(docs)
        docs.append((lang,doc,*rel[lang,doc],w))
        counts.append(len(g))
        if len(w)<8:
            if g: short.add(w[0])
            continue
        for s in g:
            h = hash(s)
            prior = lookup.get(h)
            if prior is None: lookup[h]=j
            elif type(prior) is int: lookup[h]=[prior,j]
            else: prior.append(j)
    assert len(docs)==216000
    print(len(lookup),"unique 8-gram hashes",flush=True)

def scan(f):
    find = lookup.get
    path = OUT/(f.stem+".hits.jsonl")
    brief = [(j,w) for j,(*_,w) in enumerate(docs) if 4<=len(w)<8]
    with path.open("w") as out:
        for line,r in rows(f):
            for p,passage in enumerate(r["passages"]):
                w = words(passage["text"].lower())
                matches = {}
                for i in range(len(w)-7):
                    s = " ".join(w[i:i+8])
                    v = find(hash(s))
                    if v is not None:
                        for j in ([v] if type(v) is int else v):
                            matches.setdefault(j,set()).add(s)
                if not short.isdisjoint(w):
                    for j,t in brief:
                        if any(w[i:i+len(t)]==t for i,x in enumerate(w) if x==t[0]):
                            matches[j]={" ".join(t)}
                for j,ss in matches.items():
                    # Verify actual strings, including any hash collisions.
                    shared = sorted(ss & grams(docs[j][-1]))
                    if shared:
                        print(json.dumps([j,line,p,shared],ensure_ascii=False),file=out)
    print(f.name,"done",flush=True)

def summarize():
    stats = collections.defaultdict(collections.Counter)
    with (OUT/"lexical_hits.csv").open("w") as out:
        writer=csv.writer(out)
        writer.writerow(["language","doc","query","positive","file","line","passage_index","shared","total"])
        for scope in ["original","all","benchmark_chains","wikipedia_chains","rerank_set","final_mix"]:
            union = collections.defaultdict(set)
            best = collections.Counter()
            for f in FILES:
                source = f.relative_to(TRAIN).parts[0]
                if scope not in ("all","original",source) or (scope=="original" and source=="rerank_set"): continue
                for record in (OUT/(f.stem+".hits.jsonl")).open():
                    j,line,p,shared=json.loads(record)
                    union[j].update(shared)
                    best[j]=max(best[j],len(shared))
                    if scope=="all":
                        writer.writerow([*docs[j][:4],str(f.relative_to(TRAIN)),line,p,len(shared),counts[j]])
            for j,(lang,doc,q,pos,w) in enumerate(docs):
                hit = j in union
                half = hit and 2*len(union[j])>=counts[j]
                single = hit and 2*best[j]>=counts[j]
                for key in ["total",lang]:
                    c=stats[scope,key,int(pos)]
                    c["docs"]+=1
                    c["skipped"]+=not counts[j]
                    c["any"]+=hit
                    c["half_union"]+=half
                    c["half_single"]+=single
    with (OUT/"lexical.csv").open("w") as out:
        writer=csv.writer(out)
        writer.writerow(["scope","language","positive","docs","skipped","any","half_union","half_single"])
        for k,c in sorted(stats.items()):
            writer.writerow([*k,*c.values()])
            if k[1]=="total":print(k,c)

if __name__=="__main__":
    build()
    gc.freeze()
    with mp.get_context("fork").Pool(6) as pool:
        pool.map(scan,sorted(FILES,key=lambda f:-f.stat().st_size),chunksize=1)
    summarize()
