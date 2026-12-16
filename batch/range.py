"""Vary case labels within a fitted pooled table while preserving sufficient statistics."""
from pathlib import Path
import csv
import numpy as np
from scipy.optimize import milp, Bounds, LinearConstraint
from check import ROOT,write
from search import Model

# Use the first (primary) quantities fixed in the plans and additional small
# intersections to see whether all integers in the marginal bounds are possible.
QUESTIONS = {
    'PMC11069254': [('cases','age','30-45','residence','rural'),
                    ('controls','age','30-45','trauma_last_month','yes')],
    'PMC10820830': [('cases','gender','female','food','insecure'),
                    ('cases','hungarian','good','gender','female')],
    'PMC10927344': [('cases','Sex','Male','Current diarrhoea episode','Yes')],
}

def run(pid):
    folder=ROOT/'studies'/pid
    m=Model(folder)
    fits=sorted(folder.glob('fit_*.csv'))
    bounds, saved = [], []
    for qi,(group,x,v,y,w) in enumerate(QUESTIONS[pid],1):
        i,j=m.keys.index(x),m.keys.index(y)
        u,t=m.levels[i].index(v),m.levels[j].index(w)
        ix=int(group=='controls')
        a,b=m.margin[i][ix,u],m.margin[j][ix,t]
        lo,hi=max(0,a+b-sum(m.margin[i][ix])),min(a,b)
        seen=set()
        for file in fits:
            with file.open() as fp:
                rows=list(csv.DictReader(fp))
            idx=np.array([sum(m.levels[k].index(r[key])*m.strides[k]
                 for k,key in enumerate(m.keys)) for r in rows])
            X=m.X[idx]
            P=np.array([int(r['cases'])+int(r['controls']) for r in rows])
            event=np.array([int(r['cases']) for r in rows])
            assert np.array_equal(X.T@event,m.events)
            both=(m.grid[idx,i]==u)&(m.grid[idx,j]==t)
            A=X.T
            def solve(obj, k=None):
                design, target=(A,m.events) if k is None else (np.vstack([A,both]), np.r_[m.events,k])
                result=milp(obj,integrality=1,bounds=Bounds(0,P),
                            constraints=LinearConstraint(design,target,target),
                            options={'mip_rel_gap':0})
                if result.status==2:
                    return None
                if not result.success:
                    raise RuntimeError(result.message)
                y=np.rint(result.x).astype(int)
                assert np.array_equal(design@y,target) and np.all((0<=y)&(y<=P))
                return y
            extremes=[int(solve(sign*both.astype(float))[both].sum()) for sign in (1,-1)]
            for k in range(extremes[0],extremes[1]+1):
                value=int(P[both].sum())-k if ix else k
                if value in seen:
                    continue
                z=solve(np.zeros(len(P)),k)
                if z is not None:
                    seen.add(value)
                    saved.append(dict(question=qi,intersection=value,pool=file.stem,
                                      cases_in_pool_row_order=' '.join(map(str,z))))
            if len(seen)==hi-lo+1:
                break
        bounds.append(dict(question=qi,group=group,first=x,first_level=v,second=y,second_level=w,
            outer_low=lo,outer_high=hi,attained_low=min(seen),attained_high=max(seen),
            n_distinct=len(seen),gaps=' '.join(map(str,sorted(set(range(min(seen),max(seen)+1))-seen)))))
    write(folder,'range',bounds,list(bounds[0]))
    write(folder,'reallocations',saved,list(saved[0]))
    print(pid,bounds,flush=True)
if __name__=='__main__':
    for paper in QUESTIONS:
        run(paper)
