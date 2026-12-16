"""Target the two outstanding endpoints of the unemployment/prior depression range."""
from pathlib import Path
import csv
import sys
import numpy as np

here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
import conditional as model

def level(var,value):
    k=model.variables.index(var)
    return k,[r['level'] for r in model.groups[k]].index(value)

employment,unemployed=level('employment','unemployed')
prior,yes=level('prior_depression','yes')
pair=((model.grid[:,employment]==unemployed)&(model.grid[:,prior]==yes)).astype(int)

def initialize(rng,total):
    profile=model.initial(rng)
    # Randomly arrange prior depression indicators with exact pooled intersection.
    cases_target={9:5,23:18}[total]
    for g,n_yes,n_pair in ((profile[:169],23,cases_target),(profile[169:],9,total-cases_target)):
        mask=model.grid[g,employment]==unemployed
        g+=(1-yes-model.grid[g,prior])*model.stride[prior]
        for sub,n in ((mask,n_pair),(~mask,n_yes-n_pair)):
            idx=rng.choice(np.flatnonzero(sub),size=n,replace=False)
            g[idx]+=(2*yes-1)*model.stride[prior]
    assert pair[profile].sum()==total
    return profile

def run(total,log):
    for seed in range(1,13):
        rng=np.random.default_rng(seed)
        profile,b=initialize(rng,total),np.zeros(model.X.shape[1])
        for stage in ((.12,120,5000,False),(.45,80,5000,True),(.8,60,8000,True),(1,80,8000,True)):
            profile,b,theta=model.optimize(profile,b,rng,*stage,hold_pair=pair)
            assert pair[profile].sum()==total
            err=abs(np.exp(theta)-model.target)
            if np.all(err<=model.tol): break
        record=[total,seed,(err/model.tol).max(),(err>model.tol).sum(),(err>.0005).sum()]
        print(*record,flush=True)
        log.writerow(record)
        if np.all(err<=model.tol):
            # Save under endpoints only, leaving all previous allocations in place.
            model.root=here
            model.save(profile,total)
            return

if __name__=='__main__':
    with (here/'search_log.csv').open('w',newline='') as f:
        log=csv.writer(f)
        log.writerow(['pooled','seed','largest_scaled_error','failed_wider','failed_printed'])
        for total in (9,23):
            run(total,log)
            f.flush()
