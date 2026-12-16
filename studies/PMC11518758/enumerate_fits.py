"""Enumerate pooled tables. Exclude by a conservative rational score test before fitting."""
from itertools import product
from fractions import Fraction
from pathlib import Path
import csv, sys
import numpy as np
from scipy.special import expit

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root.parents[1]/'batch'))
from check import Z, tolerance

with (root/'inputs.csv').open() as f:
    rows = [r for r in csv.DictReader(f) if r['model']=='isolation']
terms = [r for r in rows if r['reference']=='0']
groups = [np.array([sum(int(r[k]) for r in rows[:2])]+[int(r[k]) for r in terms])
          for k in ('cases','controls')]
totals = groups[0]+groups[1]
x = np.array([[1,*p] for p in product((0,1),repeat=3)])
want = np.array([[r[k] for k in ('aor','al','au')] for r in terms])
tol = np.array([[[tolerance(v,b) for v in rr] for rr in want] for b in ('printed','wider')])
want = want.astype(float)

def tables(g):
    n,a,b,c = map(int,g)
    for t in range(min(a,b,c)+1):
        for ab in range(min(a,b)-t+1):
            for ac in range(min(a-t-ab,c-t)+1):
                for bc in range(min(b-t-ab,c-t-ac)+1):
                    arr = (n-a-b-c+ab+ac+bc+2*t, c-t-ac-bc, b-t-ab-bc, bc,
                           a-t-ab-ac, ac, ab, t)
                    if arr[0]>=0:
                        yield arr

# Wald point estimates anywhere in their wider bands, without using endpoints yet.
# At intercept odds k/K, bound p by a floor and ceil at scale P. Form all
# products using integers. The upper bound on 0.19 uses the full 5% band.
K,P = 10**5,10**9
def ratios(sign):
    a = [Fraction(r['aor']) for r in terms]
    v = [q+sign*min(Fraction(1,50), q/20) for q in a]
    return [v[0]**int(i)*v[1]**int(j)*v[2]**int(k) for _,i,j,k in x]

def prob(k,r,up):
    num = k*r.numerator
    den = num+K*r.denominator
    return (num*P+(den-1 if up else 0))//den

masks = np.column_stack([x, 1-x[:,1:]])
# A zero or full fitted group is impossible for a finite interior MLE.
ev = np.r_[groups[0],groups[0][0]-groups[0][1:]]*P
low,high = ratios(-1),ratios(1)

def prune(pooled):
    # Keep a superset of admissible intercept odds. If for some margin
    # the upper fitted sum is strictly too low, the intercept must increase.
    # At the first grid point with all upper sums large enough the previous
    # point is a strict lower bound. If any lower fitted sum there is too
    # high, the score cannot vanish. Work in batches with int64 dot products.
    left = np.zeros(len(pooled),dtype=np.int64)
    right = left+10*K
    highp = np.array([prob(10*K,r,True) for r in high])
    assert np.all((pooled*highp)@masks>=ev)
    while np.any(right-left>1):
        k=(right+left)//2
        tested,inv = np.unique(k,return_inverse=True)
        p = np.array([[prob(int(i),r,True) for r in high] for i in tested])
        small=np.any((pooled*p[inv])@masks < ev,axis=1)
        left[small]=k[small]
        right[~small]=k[~small]
    tested,inv = np.unique(left,return_inverse=True)
    p = np.array([[prob(int(i),r,False) for r in low] for i in tested])
    return pooled[np.all((pooled*p[inv])@masks<=ev,axis=1)]

def fit(n):
    assert np.linalg.matrix_rank(x[n>0])==4
    b = np.zeros(4)
    for _ in range(50):
        p=expit(x@b)
        v=np.linalg.inv(x.T@((n*p*(1-p))[:,None]*x))
        e=groups[0]-x.T@(n*p)
        if max(abs(e))<1e-11:
            se=np.sqrt(v.diagonal()[1:])
            return np.exp(b[1:,None]+se[:,None]*np.array([0,-Z,Z]))
        b += v@e
    raise ArithmeticError('unresolved pool')

def write(name, header, rows):
    with (root/name).open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(header)
        w.writerows(rows)

if __name__=='__main__':
    pooled = np.array(list(tables(totals)))
    candidates=prune(pooled)
    cases=np.array(list(tables(groups[0])))
    controls=np.array(list(tables(groups[1])))
    print('One-outcome tables, pooled candidates before/after score bounds',
          len(cases),len(controls),len(pooled),len(candidates))
    summaries=[]
    witnesses=[]
    for pool,n in enumerate(candidates):
        choices=cases[np.all(cases<=n,axis=1)]
        if not len(choices):
            continue
        comp=fit(n)
        err=np.abs(comp-want)
        ratio=(err[None,:,:]/tol).max(axis=(1,2))
        summaries.append([pool,*n,len(choices),*comp.ravel(),*ratio])
        if ratio[1]<=1:
            print('fit',n, len(choices),comp,ratio)
            for event in choices:
                witnesses.append([pool,int(x[:,1]*x[:,2]@event),*event,*(n-event)])
    codes=[''.join(map(str,v)) for v in x[:,1:]]
    write('candidates.csv',['pool',*codes,'splits']+[r['variable']+'_'+k for r in terms
           for k in ('aor','lower','upper')]+['max_printed_units','max_wider_units'],summaries)
    write('allocations.csv',['pool','overlap',*['case_'+c for c in codes],*['control_'+c for c in codes]],witnesses)
    print('total fits and overlap',len(witnesses),sorted({w[1] for w in witnesses}))
