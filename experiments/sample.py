"""Uniform random sample of top-1 BGE pairs, independent of scores."""
import csv,random
from audit import OUT
with (OUT/'bge_nearest.csv').open() as stream:
    rows=sorted(csv.DictReader(stream),key=lambda r:(r['language'],r['query_id']))
sample=random.Random(74381).sample(rows,100)
with (OUT/'question_sample.csv').open('w') as stream:
    w=csv.DictWriter(stream,fieldnames=['sample_id',*rows[0]])
    w.writeheader()
    for i,r in enumerate(sample):
        w.writerow(dict(sample_id=i,**r))
        print(i,r['test_question'], '|',r['train_question'][:155])
