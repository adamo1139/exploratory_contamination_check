"""Sensitivity of the paired cosine difference to truncation and length."""
import numpy as np
from audit import OUT
data=np.load(OUT/'e5_passage_top5.npz')
lengths=np.load(OUT/'e5_lengths.npy')
n=len(data['ids'])
x=lengths[-n:].reshape(-1,9)
k=lengths[data['ids'][:,0]].reshape(-1,9)
s=data['scores'][:,0].reshape(-1,9)
ok=(np.maximum(x,k).max(axis=1)<=512)
closest=np.abs(x[:,1:]-x[:,:1]).argmin(axis=1)+1
rows=np.arange(len(x))
close=ok & (np.abs(x[rows,closest]-x[:,0])<=.1*x[:,0])
for tag,mask,delta in [('untruncated',ok,s[:,0]-s[:,1:].mean(axis=1)),('closest length within 10%',close,s[:,0]-s[rows,closest])]:
    d=delta[mask]
    print(tag,len(d),d.mean(),1.96*d.std(ddof=1)/np.sqrt(len(d)))
