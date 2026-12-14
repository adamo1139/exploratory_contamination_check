from audit import *
import numpy as np
from tokenizers import Tokenizer
tok=Tokenizer.from_file(str(ROOT/'e5-small/tokenizer.json'))
tok.no_truncation()
tok.no_padding()
keep=json.loads((OUT/'keep.json').read_text())
docs=json.loads((OUT/'test_docs.json').read_text())
texts=keep+[r[3] for r in docs]
sizes=[]
for start in range(0,len(texts),2048):
    sizes.extend(len(x.ids) for x in tok.encode_batch(['query: '+t for t in texts[start:start+2048]]))
sizes=np.array(sizes)
x=sizes[len(keep):].reshape(-1,9)
for name,a in [('keep',sizes[:len(keep)]),('pos',x[:,0]),('neg',x[:,1:])]:
    print(name,a.mean(),np.quantile(a,[.5,.9,.99]),(a>=512).sum(),(a>512).sum(),a.max())
np.save(OUT/'e5_lengths.npy',sizes)
