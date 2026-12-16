"""Range the specified overlap and construct an independent outcome-item extension."""
import sys
import csv
import numpy as np
from pathlib import Path
folder=Path(__file__).resolve().parent
sys.path.insert(0,str(folder.parents[1]/'batch'))
import range as realloc
realloc.QUESTIONS[folder.name]=[('controls','residence','rural','traditional','yes')]
realloc.run(folder.name)
# The eight complete items permit the prescribed-medication item to be
# appended in any order. Balance the row sums by opposite rankings.
with (folder/'items.csv').open() as f:
    data=list(csv.DictReader(f))
names=[r['item'] for r in data if r['item']!='prescribed']
def margins(r):
    return np.repeat(np.arange(1,6),[int(v or 0) for v in list(r.values())[1:]])
def balance(block):
    out=np.zeros((len(block[0]),8),dtype=int)
    for j in np.argsort(-np.ptp(block,axis=1),kind='stable'):
        idx=np.argsort(out.sum(axis=1),kind='stable')
        out[idx,j]=block[j,::-1]
    return out
X=np.array([margins(r) for r in data if r['item']!='prescribed'])
good,poor=balance(X[:,:90]),balance(X[:,90:])
print('Max good / min poor across eight complete items',good.sum(axis=1).max(),poor.sum(axis=1).min())
assert good.sum(axis=1).max()<=14 and poor.sum(axis=1).min()>=19
records=np.c_[np.repeat([0,1],[90,253]),np.vstack([good,poor])]
with (folder/'item_profiles.csv').open('w') as fp:
    w=csv.writer(fp)
    w.writerow(['poor']+names+['n'])
    for row,n in zip(*np.unique(records,axis=0,return_counts=True)):w.writerow([*row,n])
