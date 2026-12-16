"""Exhaustive main-effects logit check by pooled profile counts and event splits."""
import csv
import io
import itertools
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import numpy as np
from scipy.special import expit
from scipy.stats import norm

D = Path(__file__).resolve().parent
P = np.array(list(itertools.product(range(2),repeat=4)))
X = np.c_[np.ones(16),P]
T = np.array([[1.70,.40,7.15],[1.58,.63,3.95],[1.86,.91,3.80],[1.14,.47,2.75]])
m = np.array([288,14,33,57,36])
y = np.array([132,10,21,35,22])
z = norm.ppf(.975)
# Outer intercept bounds. Each row supplies b0, 5 affine coefficients a and
# 4 score weights c. Verify these inequalities directly, without an LP solver.
cert = {
 .005: [[-.385,.40492153,.28181346,.12907093,.16110483,.04707772,.22109587,.02861772,.01205340,.02299316],
        [-.378,.40660936,.18212067,.12429201,.18481681,.02571066,.09561547,.02282377,.05671213,-.01181053]],
 .02:  [[-.390,.40371730,.25486999,.13131275,.16912337,.03501673,.18289581,.02702472,.02288038,-.00334208],
        [-.374,.40757484,.17751658,.12058063,.18087095,.02307027,.09131290,.02026674,.05329785,-.01046323]]
}

def bound(w):
    for s,r in zip([1,-1],cert[w]):
        a,c = np.array(r[1:6]),np.r_[1.,r[6:]]
        p = expit(r[0]+P@np.log(T[:,0]+s*w))
        assert min(X@c)>0
        # If intercept is too low, expected weighted events are at most a'm.
        # If too high they are at least a'm. Allow for rounded coefficients.
        assert min(s*(X@a-p*(X@c))) > -1e-6
        assert s*(c@y-a@m)>1e-6*m[0]
    return [r[0] for r in cert[w]]

def run(program,*args,data=None):
    return subprocess.run([program,*map(str,args)],input=data,capture_output=True,
                          check=True,text=True)

def coefficients(n):
    assert (n@X==m).all() and (n>=0).all()
    b = np.tile(np.r_[-.382,np.log(T[:,0])],(len(n),1))
    for _ in range(6):
        p = expit(b@X.T)
        V = np.linalg.inv(X.T@((n*p*(1-p))[:,:,None]*X))
        grad = y-(n*p)@X
        b += (V@grad[:,:,None])[:,:,0]
    assert abs(grad).max()<1e-9
    return b,p,V

def splits(tmp,w,n,b,p,V,factor):
    # Diagonal robust variance = base + A@cases on the individual scale.
    H = (V[:,1:]@X.T)**2*factor
    base = (H@(n*p*p)[:,:,None])[:,:,0]
    A = H*(1-2*p[:,None,:])
    l,h = np.log(T-w),np.log(T+w)
    low = np.maximum(b[:,1:]-h[:,1],l[:,2]-b[:,1:])**2/z**2-base
    high = np.minimum(b[:,1:]-l[:,1],h[:,2]-b[:,1:])**2/z**2-base
    # Subtract a known linear combination of event margins from each inequality.
    # This bounds all possible variances without enumerating event splits yet.
    R = (n+.001)[:,:,None]*X
    F = A@(R@np.linalg.inv(X.T@R))
    C = A-F@X.T
    lower = (C.clip(max=0)@n[:,:,None])[:,:,0]+F@y
    upper = (C.clip(min=0)@n[:,:,None])[:,:,0]+F@y
    keep = ((low<=high+1e-10)&(lower<=high+1e-10)&(upper>=low-1e-10)).all(axis=1)
    # For branching, remove contributions of the 5 forced cells exactly.
    sel = [0,8,4,2,1]
    F = A[:,:,sel]@np.linalg.inv(X[sel].T)
    C = A-F@X.T
    assert abs(C[:,:,sel]).max()<1e-10
    C[:,:,sel] = 0
    cond = np.concatenate(((low-F@y)[:,:,None],(high-F@y)[:,:,None],C),axis=2)
    inp = np.column_stack((n,cond.reshape(len(n),-1)))
    stream = io.StringIO()
    np.savetxt(stream,inp[keep],fmt=['%d']*16+['%.17g']*72)
    result = run(tmp/'splits',data=stream.getvalue())
    records = list(csv.reader(io.StringIO(result.stdout)))
    if records:
        x = np.asarray(records,int)
        assert (x[:,18:]@X==y).all() and (x[:,2:18]>=x[:,18:]).all()
        assert (x[:,18:]>=0).all()
    return int(keep.sum()),records

def main():
    rows,stats = [],[]
    with TemporaryDirectory() as temp:
        tmp = Path(temp)
        for src in ['pools','splits']:
            subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',D/(src+'.cpp'),
                            '-o',tmp/src],check=True)
        for w in [.005,.02]:
            result = run(tmp/'pools',w,*bound(w))
            n = np.loadtxt(io.StringIO(result.stdout),delimiter=',',dtype=int)
            b,p,V = coefficients(n)
            assert abs(np.exp(b[:,1:])-T[:,0]).max()<w
            for name,factor in [('stata',288/287),('HC0',1.)]:
                count,records = splits(tmp,w,n,b,p,V,factor)
                rows.extend([[name,w]+r for r in records])
                pools = len(set(tuple(r[2:18]) for r in records))
                stats.append([name,*result.stderr.split(),count,pools,len(records)])
                print(stats[-1],flush=True)
    with (D/'enumeration.csv').open('w',newline='') as f:
        out=csv.writer(f)
        out.writerow('variance width severe_slices nonsevere_extensions completed_pools score_survivors or_pools variance_candidates joint_pools allocations'.split())
        out.writerows(stats)
    with (D/'allocations.csv').open('w',newline='') as f:
        out=csv.writer(f)
        out.writerow(['variance','width','overlap_cases','overlap_controls']+
                     [f'{k}{i:04b}' for k in ['n','y'] for i in range(16)])
        out.writerows(rows)

if __name__=='__main__':
    main()
