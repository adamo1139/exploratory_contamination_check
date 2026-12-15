"""Export each nearest question beside its training answer and the test positive."""
from audit import *
import collections, csv, sys
import numpy as np

def review(name):
    train,queries = json.loads((OUT/"questions.json").read_text())
    results = np.load(OUT/f"{name}_top20.npz")
    scores, ids = results["scores"],results["ids"]
    assert ids.shape==scores.shape==(len(queries),20)
    assert np.all(scores[:,:-1]>=scores[:,1:])
    assert ids.min()>=0 and ids.max()<len(train)
    vectors = np.load(OUT/f"{name}.npy",mmap_mode="r")
    for i in np.linspace(0,len(queries)-1,16,dtype=int):
        sim = vectors[:len(train)] @ vectors[len(train)+i]
        np.testing.assert_allclose(np.sort(sim)[-20:][::-1],scores[i],atol=2e-6)
        np.testing.assert_allclose(sim[ids[i]],scores[i],atol=2e-6)
    positives = {(l,r["corpus-id"]):r["query-id"] for l,r in test("qrels") if r["score"]>0}
    passages = {(l,positives[l,r["_id"]]):r["text"] for l,r in test("corpus") if (l,r["_id"]) in positives}
    assert len(passages)==len(queries)
    needed = collections.defaultdict(set)
    for j in set(ids[:,0]):
        f,n,*_ = train[j][1][0]
        needed[f].add(n)
    answers = {}
    for f, lines in needed.items():
        with (TRAIN/f).open() as stream:
            for n,line in enumerate(stream,1):
                if n in lines:
                    answers[f,n]=json.loads(line).get("answer")
    with (OUT/f"{name}_nearest.csv").open("w") as out:
        writer=csv.writer(out)
        writer.writerow(["language","query_id","cosine","gap_to_second","test_question","train_question","train_answer","test_positive","train_id","first_file","line","dataset","row","occurrences"])
        for i in np.argsort(-scores[:,0]):
            lang,qid,q=queries[i]
            j=ids[i,0]
            text,refs=train[j]
            f,n,dataset,row=refs[0]
            writer.writerow([lang,qid,scores[i,0],scores[i,0]-scores[i,1],q,text,answers[f,n],passages[lang,qid],j,f,n,dataset,row,len(refs)])
    with (OUT/f"{name}_summary.csv").open("w") as out:
        writer=csv.writer(out)
        writer.writerow(["language","queries","median","p90","p99","max","ge_090","ge_095"])
        for lang in ["all"]+sorted(set(x[0] for x in queries)):
            a=scores[[i for i,x in enumerate(queries) if lang in ("all",x[0])],0]
            writer.writerow([lang,len(a),*np.quantile(a,[.5,.9,.99,1]),(a>=.9).sum(),(a>=.95).sum()])
if __name__=="__main__":
    review(sys.argv[1] if len(sys.argv)>1 else "e5")
