"""Conditional Table 4 adjusted search using sparse binary profile indices."""
from pathlib import Path
from collections import Counter
import sys
import csv
import numpy as np

here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parents[2]/'batch'))
from swapfit import SwapFit

with (here.parent/'inputs.csv').open() as f:
    rows=list(csv.DictReader(f))
terms=[r for r in rows if r['reference']=='0']
names=[r['variable'] for r in terms]
stride=1<<np.arange(len(names))
target=np.array([[float(r[k]) for r in terms] for k in ('aor','al','au')])
tol=np.maximum(.005,np.minimum(.02,.05*target))


def design(ids):
    return np.column_stack((np.ones(len(ids)),(ids[:,None]&stride)>0))


def save(groups,profile,filename):
    cases=Counter(profile[:176])
    controls=Counter(profile[176:])
    with (here/filename).open('w',newline='') as f:
        out=csv.writer(f)
        out.writerow(names+['cases','controls'])
        for idx in sorted(cases.keys()|controls.keys()):
            out.writerow([g[int(idx&s>0)]['level'] for g,s in zip(groups,stride)]+[cases[idx],controls[idx]])


def run(coding,writer):
    groups=[sorted([r for r in rows if r['variable']==v],key=lambda r:r['reference'],reverse=True) for v in names]
    if coding=='reversed_family':
        groups[names.index('Type of family')].reverse()
    Y=np.array([176]+[int(g[1]['cases']) for g in groups])
    solver=SwapFit(groups,stride,design,Y,target,tol,lambda t: np.all(abs(np.exp(t)-target)<=tol))
    best=float('inf')
    for seed in range(1,7):
        rng=np.random.default_rng(seed)
        profile,b=solver.initial(rng),np.zeros(len(Y))
        for stage in ((.1,180,4800,False),(.4,120,5200,True),(.75,90,6400,True),(1,90,8000,True)):
            profile,b,theta=solver.optimize(profile,b,rng,*stage)
            if solver.matches(theta): break
        err=abs(np.exp(theta)-target)
        score=(err/tol).max()
        item=[coding,seed,score,(err>tol).sum(),(err>.005).sum()]
        print(*item,flush=True)
        writer.writerow(item)
        if score<best:
            save(groups,profile,coding+'_best.csv')
            best=score
        if score<=1:
            save(groups,profile,f'{coding}_{seed}.csv')


if __name__=='__main__':
    with (here/'search_log.csv').open('w',newline='') as f:
        log=csv.writer(f)
        log.writerow(['coding','seed','max_scaled_error','failed_wider','failed_printed'])
        for code in ('literal','reversed_family'):
            run(code,log)
            f.flush()
