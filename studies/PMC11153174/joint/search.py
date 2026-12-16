"""Conditional adjusted fits for the dietary diversity table. Adapted from PMC11616239/conditional.py."""
from pathlib import Path
from itertools import product
import csv
import numpy as np
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[3]/"batch"))
from swapfit import SwapFit,z

root=Path(__file__).resolve().parent

def read(name):
    with (root/name).open() as f:
        return list(csv.DictReader(f))


rows=read('../inputs.csv')
variables=list(dict.fromkeys(r['variable'] for r in rows))
groups=[[r for r in rows if r['variable']==v] for v in variables]
grid=np.array(list(product(*(range(len(g)) for g in groups))))
stride=np.array([np.prod([len(g) for g in groups[i+1:]],dtype=int) for i in range(len(groups))])
terms=[r for r in rows if r['reference']=='0']
n=len(grid)
X=np.stack([np.ones(n),*(grid[:,i]==j for i,g in enumerate(groups)
                         for j,r in enumerate(g) if r['reference']=='0')],axis=1).astype(float)
Y=np.array([139]+[int(r['cases']) for r in terms])


def component_bounds(row):
    vals=[row[k] for k in ('aor','al','au')]
    hw=np.array([.5*10.**(-len(x.split('.')[1])) for x in vals])
    x=np.array(vals,dtype=float)
    return x,hw,np.maximum(hw,np.minimum(.02,.05*x))


published,printed,wide = np.stack([component_bounds(r) for r in terms],axis=-1)
lo,hi=published-wide,published+wide
for row in read('repeats.csv'):
    j=int(row['term'])-1
    x,_,t=component_bounds(row)
    for i in range(3):
        if row['source']=='Results' and j==1 and i==0:
            assert x[i]-t[i]>hi[i,j]  # Results 4.10 vs Table 3 and abstract 4.0
            continue
        lo[i,j]=max(lo[i,j],x[i]-t[i])
        hi[i,j]=min(hi[i,j],x[i]+t[i])
assert (lo<hi).all()
target=(lo+hi)/2
tol=(hi-lo)/2


def matches(theta):
    largest_se=np.max((theta[2]-theta[1])/(2*z))
    return np.all(abs(np.exp(theta)-target)<=tol) and abs(largest_se-.65)<=.005


solver=SwapFit(groups,stride,lambda idx:X[idx],Y,target,tol,matches)


def save(profile,seed,kind):
    yes,no=(np.bincount(g,minlength=n) for g in (profile[:139],profile[139:]))
    with (root/f'{kind}_{seed}.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(variables+['cases','controls'])
        for ind in np.flatnonzero(yes+no):
            w.writerow([g[j]['level'] for g,j in zip(groups,grid[ind])]+[yes[ind],no[ind]])


if __name__=='__main__':
    with (root/'conditional_log.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['seed','largest_scaled_error','failed_intersection','failed_table_wide',
                    'failed_table_printed','largest_se','allocation'])
        for seed in range(1,7):
            rng=np.random.default_rng(seed)
            profile,b=solver.initial(rng),np.zeros(X.shape[1])
            for stage in ((.12,120,5000,False),(.45,80,5000,True),(.8,60,8000,True),(1,80,8000,True)):
                profile,b,theta=solver.optimize(profile,b,rng,*stage)
                if matches(theta): break
            err=abs(np.exp(theta)-target)
            tableerr=abs(np.exp(theta)-published)
            score=(err/tol).max()
            largest_se=np.max((theta[2]-theta[1])/(2*z))
            kind='match' if matches(theta) else 'candidate'
            save(profile,seed,kind)
            line=[seed,score,(err>tol).sum(),(tableerr>wide).sum(),(tableerr>printed).sum(),
                  largest_se,f'{kind}_{seed}.csv']
            print(*line,flush=True)
            w.writerow(line)
            f.flush()
