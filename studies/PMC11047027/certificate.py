"""Independent exact exclusion via pooled score inequalities and rational multipliers.

SciPy finds multipliers only when regenerating. The saved certificate is
checked using fractions and the standard library, without trusting the solver.
"""
from fractions import Fraction as Q
import csv
from pathlib import Path
import sys

F=Path(__file__).resolve().parent
data=list(csv.DictReader((F/'inputs.csv').open()))
rows=[r for r in data if r['variable']=='age']
cols=[r for r in data if r['variable']=='marital']
cells=[(r,c) for r in rows for c in cols]
groups=rows+cols
sums=[[int(g in (r,c)) for r,c in cells] for g in groups]
sizes=[int(g['cases'])+int(g['controls']) for g in groups]
counts=[int(g['cases']) for g in groups]
N=sum(sizes[:3])
assert N==sum(sizes[3:])==341

def odds(g,s):
    return Q(g['aor'])+s*Q(2,100) if g['aor'] else Q(1)
def probability(r,c,t,s):
    if t is None: return Q(1)
    o=t*odds(r,s)*odds(c,s)
    return o/(1+o)
def inequalities(lo,hi):
    A,b=[],[]
    for t,s in [(lo,-1),(hi,1)]:
        p=[probability(r,c,t,s) for r,c in cells]
        for mask,y in zip(sums,counts):
            A.append([-s*m*q for q,m in zip(p,mask)])
            b.append(-s*y)
    return A,b

def certify(lo,hi,w):
    A,b=inequalities(lo,hi)
    assert len(w)==18 and min(w[:12])>=0
    # Multiply inequalities by nonnegative weights. Equality weights are free.
    # Nonnegative cells summing to N imply a lower bound for the weighted LHS.
    lhs=N*min(sum(x*c for x,c in zip(w,col)) for col in zip(*(A+sums)))
    rhs=sum(x*c for x,c in zip(w,b+sizes))
    return lhs-rhs

def generate(lo,hi):
    import numpy as np
    from scipy.optimize import linprog
    A,b=inequalities(lo,hi)
    res=linprog([0]*9+[1],A_ub=np.c_[np.asarray(A,float),-np.ones(12)],b_ub=b,
                A_eq=np.c_[sums,np.zeros(6)],b_eq=sizes,bounds=(0,None))
    assert res.success
    w=[round(-1e8*x) for x in [*res.ineqlin.marginals,*res.eqlin.marginals]]
    if certify(lo,hi,w)>0:
        yield [str(lo),str(hi) if hi is not None else 'infinity',*w]
    else:
        if hi is None or hi-lo<Q(1,100000):
            raise RuntimeError(f'No exclusion on {lo} to {hi}')
        mid=(lo+hi)/2
        yield from generate(lo,mid)
        yield from generate(mid,hi)

if __name__=='__main__':
    file=F/'certificate.csv'
    if '--generate' in sys.argv:
        cuts=[Q(0),Q(1,2),None]
        weights=[w for a,b in zip(cuts,cuts[1:]) for w in generate(a,b)]
        with file.open('w',newline='') as fp:
            writer=csv.writer(fp)
            writer.writerow(['from','to']+[f'{t}{i}' for t in ('lower','upper','total') for i in range(6)])
            writer.writerows(weights)
    with file.open() as fp:
        w=list(csv.reader(fp))[1:]
    end=Q(0)
    for left,right,*values in w:
        assert end==Q(left)
        end=Q(right) if right!='infinity' else None
        assert certify(Q(left),end,list(map(int,values)))>0
    assert end is None
    print(len(w),'exact inequalities cover all positive baseline odds.')
