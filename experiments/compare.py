"""Combine nearest-match exports with reciprocal ranks from the other encoder."""
import csv
import json
from pathlib import Path
import numpy as np

out = Path("results")
models = ("bge", "e5")
_, queries = json.loads((out/"questions.json").read_text())
positions = {(lang,qid):i for i,(lang,qid,_) in enumerate(queries)}
assert len(positions) == len(queries)
scores, ids = {}, {}
matches = {}
for model in models:
    with np.load(out/f"{model}_top20.npz") as data:
        scores[model],ids[model] = data["scores"],data["ids"]
    with (out/f"{model}_nearest.csv").open() as stream:
        for r in csv.DictReader(stream):
            i = positions[r["language"],r["query_id"]]
            j = int(r["train_id"])
            assert ids[model][i,0] == j
            matches[i,j] = r
hits = set()
with (out/"lexical_hits.csv").open() as stream:
    for r in csv.DictReader(stream):
        if r["positive"]=="1":
            hits.add(positions[r["language"],r["query"]])
for (i,j),r in matches.items():
    del r["cosine"],r["gap_to_second"]
    for model in models:
        loc = np.flatnonzero(ids[model][i]==j)
        r[model+"_rank"] = int(loc[0])+1 if len(loc) else ""
        r[model+"_cosine"] = scores[model][i,loc[0]] if len(loc) else ""
    r["positive_any_8gram"] = i in hits
with (out/"comparison.csv").open("w") as stream:
    writer = csv.DictWriter(stream,fieldnames=list(next(iter(matches.values()))))
    writer.writeheader()
    writer.writerows(sorted(matches.values(),key=lambda r:float(r["bge_cosine"] or 0),reverse=True))
print("Same top 1:",(ids['bge'][:,0]==ids['e5'][:,0]).sum())
print("BGE first in E5 top 20:",(ids['bge'][:,:1]==ids['e5']).any(axis=1).sum())
