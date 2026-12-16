"""Enclose the grouped score equations over every integer 3 x 3 pooled table."""
import csv
from pathlib import Path
import numpy as np
from scipy.special import expit
F=Path(__file__).resolve().parent
rows=list(csv.DictReader((F/'inputs.csv').open()))
def terms(name):
    return [r for r in rows if r['variable']==name]
age = terms('age')
marital = terms('marital')  # single, married, ever married
def events(r):
    return np.array([int(t['cases']) for t in r])
def totals(r):
    return events(r)+np.array([int(t['controls']) for t in r])
R,C=totals(age),totals(marital)
Y,T=events(age),events(marital)
assert sum(Y)==sum(T) and sum(R)==sum(C)
# Allow +/-0.02 on all point estimates. Ignoring interval targets here
# deliberately creates a superset. Round search bounds outward.
def offset(r,sign):
    return np.array([np.log(float(t['aor'])+sign*.0200000001) if t['aor'] else 0 for t in r])
def shifts(sign):
    return offset(age,sign)[:,None]+offset(marital,sign)
low,high=shifts(-1),shifts(1)
def possible_rows(i):
    n=R[i]
    m=np.array([(a,b,n-a-b) for a in range(min(n,C[0])+1)
        for b in range(max(0,n-a-C[2]),min(n-a,C[1])+1)])
    def intercept(fixed):
        # For fixed slopes the expected count increases strictly with intercept.
        # Any intercept outside [-30,30] gives expected counts far beyond target.
        lo=np.full(len(m),-30.)
        hi=-lo
        for _ in range(48):
            mid=(lo+hi)/2
            below=(m*expit(mid[:,None]+fixed)).sum(axis=1)<Y[i]
            lo[below]=mid[below]
            hi[~below]=mid[~below]
        return (lo+hi)/2
    return m,intercept(high[i])-1e-9,intercept(low[i])+1e-9

def enumerate_scores():
    choices=[possible_rows(i) for i in range(3)]
    print('possible row vectors',*[len(a) for a,_,_ in choices])
    # Intercept has to lie in the union of allowable intervals of every row.
    bottom=max(l.min() for _,l,h in choices)
    top=min(h.max() for _,l,h in choices)
    print('global intercept bounds',bottom,top)
    m,l,h=choices[0]
    cands=[]
    paired=intersect=0
    for vec,lo,hi in zip(*choices[2]):
        if hi<bottom or lo>top:
            continue
        sel=(h>=lo)&(l<=hi)&np.all(m+vec<=C,axis=1)
        if not sel.any():
            continue
        pooled=np.stack([m[sel],C-vec-m[sel],np.broadcast_to(vec,m[sel].shape)],axis=1)
        paired+=len(pooled)
        left=np.maximum(l[sel],max(lo,bottom))
        right=np.minimum(h[sel],min(hi,top))
        minimum=pooled*expit(left[:,None,None]+low)
        maximum=pooled*expit(right[:,None,None]+high)
        valid=np.all(minimum.sum(axis=2)<=Y+1e-8,axis=1)&np.all(maximum.sum(axis=2)>=Y-1e-8,axis=1)
        intersect+=valid.sum()
        valid&=np.all(minimum.sum(axis=1)<=T+1e-8,axis=1)&np.all(maximum.sum(axis=1)>=T-1e-8,axis=1)
        cands.extend(pooled[valid])
    print('intersecting outer age rows with nonnegative middle row',paired)
    print('survive all age score bounds',intersect)
    print('survive all age and marital score bounds',len(cands))
    if cands:
        print(cands[:2])
    return cands
if __name__=='__main__':
    enumerate_scores()
