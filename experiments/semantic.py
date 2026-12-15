import argparse, time, os, json
import numpy as np
from audit import ROOT, OUT

def encode(texts, bge, threads):
    if bge:
        import torch
        from transformers import AutoTokenizer, AutoModel
        assert torch.cuda.is_available(), "BGE run requires CUDA"
        repo = "BAAI/bge-m3"
        kwargs = dict(revision="5617a9f61b028005a4858fdac845db406aefb181", cache_dir=ROOT/"models")
        tok = AutoTokenizer.from_pretrained(repo, **kwargs)
        model = AutoModel.from_pretrained(repo, **kwargs, dtype=torch.float16).eval().cuda()
        ids = tok(texts, truncation=True, max_length=512)["input_ids"]
    else:
        import onnxruntime as rt
        from tokenizers import Tokenizer
        directory = ROOT/"e5-small"
        tok = Tokenizer.from_file(str(directory/"tokenizer.json"))
        tok.enable_truncation(max_length=512)
        tok.no_padding()
        ids = []
        for i in range(0,len(texts),4096):
            ids.extend(x.ids for x in tok.encode_batch(["query: "+q for q in texts[i:i+4096]]))
        opts = rt.SessionOptions()
        opts.intra_op_num_threads = threads
        model = rt.InferenceSession(str(directory/"model_qint8_avx512_vnni.onnx"),opts,providers=["CPUExecutionProvider"])
    order = sorted(range(len(ids)), key=lambda i:len(ids[i]))
    print(len(ids),sum(map(len,ids)), "tokens, at length limit",sum(len(x)==512 for x in ids))
    result = np.empty((len(ids),1024 if bge else 384),dtype=np.float32)
    start = time.time()
    for i in range(0,len(ids),128):
        indices = order[i:i+128]
        n = len(ids[indices[-1]])
        batch = np.array([ids[j]+[1]*(n-len(ids[j])) for j in indices],dtype=np.int64)
        mask = (batch!=1).astype(np.int64)
        if bge:
            with torch.inference_mode():
                vec = model(input_ids=torch.from_numpy(batch).cuda(),attention_mask=torch.from_numpy(mask).cuda()).last_hidden_state[:,0].float().cpu().numpy()
        else:
            hidden, = model.run(None,dict(input_ids=batch,attention_mask=mask,token_type_ids=np.zeros_like(batch)))
            vec = (hidden*mask[:,:,None].astype('f')).sum(1)/mask.sum(1,keepdims=True)
        result[indices] = vec/np.linalg.norm(vec,axis=1,keepdims=True)
        if i%8192==0: print(i,n,round(time.time()-start,1),flush=True)
    assert np.isfinite(result).all()
    return result

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--bge",action="store_true")
    parser.add_argument("--threads",type=int,default=6)
    args = parser.parse_args()
    train, queries = json.loads((OUT/"questions.json").read_text())
    name = "bge" if args.bge else "e5"
    vectors = encode([x[0] for x in train]+[x[2] for x in queries],args.bge,args.threads)
    np.save(OUT/f"{name}.npy",vectors)
    import faiss
    faiss.omp_set_num_threads(args.threads)
    index = faiss.IndexFlatIP(vectors.shape[1])
    index.add(vectors[:len(train)])
    scores, ids = index.search(vectors[len(train):],20)
    np.savez(OUT/f"{name}_top20.npz",scores=scores,ids=ids)
    with (OUT/f"{name}_review.jsonl").open("w") as out:
        for i in np.argsort(-scores[:,0]):
            lang,qid,q = queries[i]
            hits = [[float(s),int(j),train[j][0]] for s,j in zip(scores[i],ids[i])]
            print(json.dumps(dict(lang=lang,id=qid,question=q,hits=hits),ensure_ascii=False),file=out)
    print("Top-1 quantiles",np.quantile(scores[:,0],[0,.5,.9,.99,1]))

if __name__=="__main__":
    main()
