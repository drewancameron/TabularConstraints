"""Conditional on three alternative margins. Two incompatible components are held out."""
import csv
import sys
from pathlib import Path
import numpy as np
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parents[1]/'batch'))
from swapfit import SwapFit
from check import tolerance,write

def read(name):
    with (here/name).open() as f:
        return list(csv.DictReader(f))

rows=read('inputs.csv')
for x in read('matches.csv'):
    group=[r for r in rows if r['variable']==x['scenario'].replace('_reversed','')]
    for r,a,b in zip(group,x['cases'].split('|'),x['controls'].split('|'),strict=True):
        r['cases'],r['controls']=a,b
keys=list(dict.fromkeys(r['variable'] for r in rows))
groups=[[r for r in rows if r['variable']==k] for k in keys]
terms=[r for r in rows if r['reference']=='0']
sizes=np.array(list(map(len,groups)))
stride=np.array([np.prod(sizes[i+1:],dtype=int) for i in range(len(sizes))])
n=np.prod(sizes)
grid=np.arange(n)[:,None]//stride%sizes
X=np.column_stack([np.ones(n)]+[grid[:,i]==j for i,g in enumerate(groups)
                               for j,r in enumerate(g) if r['reference']=='0'])
target=np.array([[r[k] for r in terms] for k in ('aor','al','au')])
tol=np.array([[tolerance(s,'wider') for s in t] for t in target])
target=target.astype(float)
index=next(i for i,r in enumerate(terms) if r['variable']=='gravidity' and r['level']=='1')
# Zero weight for the impossible adjusted point, both endpoints retained.
tol[0,index]=1e12
target[0,index]=np.sqrt(target[1,index]*target[2,index])
events=np.r_[109,[int(r['cases']) for r in terms]]
match=lambda theta: np.all(abs(np.exp(theta)-target)<=tol)
engine=SwapFit(groups,stride,lambda i:X[i],events,target,tol,match)

def save(x,name):
    counts=[np.bincount(g,minlength=n) for g in (x[:109],x[109:])]
    out=[]
    for i in np.flatnonzero(counts[0]+counts[1]):
        row={key:groups[j][k]['level'] for j,(key,k) in enumerate(zip(keys,grid[i]))}
        out.append(dict(**row,cases=counts[0][i],controls=counts[1][i]))
    write(here,name,out,list(out[0]))

if __name__=='__main__':
    best=np.inf
    logs=[]
    for seed in range(201,221):
        rng=np.random.default_rng(seed)
        x=engine.initial(rng)
        b=np.zeros(len(events))
        for stage in ((.13,145,5600,False),(.4,85,6000,True),(.8,65,7000,True),(1.,75,7500,True)):
            x,b,th=engine.optimize(x,b,rng,*stage)
            if match(th): break
        e=abs(np.exp(th)-target)
        err=np.max(e/tol)
        print(seed,err,(e>tol).sum(),flush=True)
        logs.append(dict(seed=seed,max_wider_units=err,failed_wider=int((e>tol).sum())))
        if err<best:
            best=err
            save(x,'conditional_best')
    write(here,'conditional_runs',logs,list(logs[0]))
