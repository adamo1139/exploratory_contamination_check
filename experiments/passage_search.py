"""Dense nearest labelled evidence for every evaluation passage."""
import sys,json,time
import numpy as np
from audit import OUT
from semantic import encode

def search(name):
    keep=json.loads((OUT/'keep.json').read_text())
    docs=json.loads((OUT/'test_docs.json').read_text())
    texts=keep+[r[3] for r in docs]
    print('encoding',len(keep),len(docs),flush=True)
    bge=name=='bge'
    vectors=encode(texts,bge,8)
    del texts
    k=len(keep)
    path=OUT/f'{name}_evidence.npy'
    np.save(path,vectors.astype(np.float16))
    print('searching',flush=True)
    if bge:
        import torch
        x=torch.from_numpy(vectors).cuda()
        # FP32 dot products with top-k retained per block
        scores,ids=[],[]
        for chunk in x[k:].split(1024):
            s,i=(chunk@x[:k].T).topk(5)
            scores.append(s.cpu().numpy())
            ids.append(i.cpu().numpy())
        scores,ids=np.concatenate(scores),np.concatenate(ids)
    else:
        import faiss
        faiss.omp_set_num_threads(8)
        index=faiss.IndexFlatIP(vectors.shape[1])
        index.add(vectors[:k])
        scores,ids=index.search(vectors[k:],5)
    assert np.isfinite(scores).all() and ids.min()>=0 and ids.max()<k
    for j in range(0,len(docs),13500):
        expected=np.sort(vectors[:k]@vectors[k+j])[-5:][::-1]
        np.testing.assert_allclose(scores[j],expected,atol=5e-6)
    np.savez(OUT/f'{name}_passage_top5.npz',scores=scores,ids=ids)
    print('mean positive, negative',scores[::9,0].mean(),scores[:,0].reshape(-1,9)[:,1:].mean())

if __name__=='__main__':
    search('bge' if '--bge' in sys.argv else 'e5')
