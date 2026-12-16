"""Conditional search with the Table 4 wealth outcome columns interchanged."""
import csv
import sys
from itertools import product
from pathlib import Path
import numpy as np

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root.parents[1]/'batch'))
from check import tolerance
from swapfit import SwapFit

with (root/'inputs.csv').open() as f:
    rows = list(csv.DictReader(f))
for r in rows:
    if r['variable']=='wealth':
        r['cases'],r['controls'] = r['controls'],r['cases']
keys = list(dict.fromkeys(r['variable'] for r in rows))
groups = [[r for r in rows if r['variable']==k] for k in keys]
shape = [len(g) for g in groups]
grid = np.array(list(product(*map(range,shape))))
stride = np.array([np.prod(shape[i+1:],dtype=int) for i in range(len(keys))])
X = np.stack([np.ones(len(grid)), *(grid[:,i]==j for i,g in enumerate(groups)
             for j,r in enumerate(g) if r['reference']=='0')], axis=1)
terms = [r for r in rows if r['aor']]
Y = np.array([sum(int(r['cases']) for r in groups[0])] + [int(r['cases']) for r in terms])
target = np.array([[r[t] for r in terms] for t in ['aor','al','au']])
tol = np.vectorize(lambda s:tolerance(s,'wider'))(target)
target = target.astype(float)
def matches(theta):
    return np.all(abs(np.exp(theta)-target)<=tol)
model = SwapFit(groups,stride,lambda ix:X[ix],Y,target,tol,matches)
def save(profile,name):
    a,b = [np.bincount(x,minlength=len(grid)) for x in (profile[:Y[0]],profile[Y[0]:])]
    with (root/(name+'.csv')).open('w',newline='') as f:
        writer = csv.writer(f)
        writer.writerow(keys+['cases','controls'])
        for ix in np.flatnonzero(a+b):
            writer.writerow([g[j]['level'] for g,j in zip(groups,grid[ix])]+[a[ix],b[ix]])


if __name__=='__main__':
    # Replay the first successful start of the 70-start budget.
    seed = 53
    rng = np.random.default_rng(seed)
    x,b = model.initial(rng),np.zeros(len(Y))
    for stage in ((.1,120,5000,False),(.45,80,5000,True),(.8,60,8000,True),(1,100,8000,True)):
        x,b,theta = model.optimize(x,b,rng,*stage)
        err = abs(np.exp(theta)-target)/tol
        if err.max()<=1: break
    print(seed,err.max(),(err>1).sum())
    assert err.max()<=1
    save(x,'conditional_fit')
