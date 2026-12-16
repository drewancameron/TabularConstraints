"""Conditional sensitivity searches for Table 2 and the nurse burnout Table 6.

Use only with the all-observed, unweighted, main-effects models in these studies.
Run from the project root. No output from this program overrides a literal failure.
"""
import argparse
import csv
from pathlib import Path
import numpy as np
from statistics import NormalDist

Z = NormalDist().inv_cdf(.975)
ROOT = Path(__file__).resolve().parents[1]


class Problem:
    def __init__(self, pid, seed):
        self.folder = ROOT / pid
        self.rng = np.random.default_rng(seed)
        with (self.folder / 'inputs.csv').open() as f:
            rows = list(csv.DictReader(f))
        self.variables = list(dict.fromkeys(r['variable'] for r in rows))
        self.groups = [sorted([r for r in rows if r['variable'] == k],
                              key=lambda r: -int(r['reference'])) for k in self.variables]
        self.target = np.array([[float(r[k]) for k in ('aor','al','au')]
                                for gr in self.groups for r in gr[1:]])
        self.theta = np.r_[np.log(self.target[:, 0]),
                           np.log(self.target[:, 2]/self.target[:, 1])/(2*Z)]
        self.shape = [len(gr) for gr in self.groups]
        self.stride = np.cumprod([1]+self.shape[:-1])
        self.size = np.prod(self.shape)
        self.codes = np.arange(self.size)
        self.levels = self.codes[:, None] // self.stride % self.shape
        self.X = np.column_stack([np.ones(self.size)] +
                [(self.levels[:, j] == k) for j, n in enumerate(self.shape) for k in range(1, n)])
        # Shuffle level lists independently within each outcome, preserving each margin.
        self.counts = np.zeros((2, self.size), dtype=np.int64)
        for y,col in enumerate(('controls','cases')):
            codes = sum(step*self.rng.permutation(np.repeat(range(len(gr)), [int(r[col]) for r in gr]))
                        for gr,step in zip(self.groups, self.stride))
            self.counts[y] = np.bincount(codes, minlength=self.size)
        self.total = self.counts.sum(axis=0)
        self.suff = self.counts[1] @ self.X
        self.small = self.counts.sum() < 1000

    def fit(self,b):
        # Conditional on the one-way outcome margins, X'y is fixed.
        u = np.flatnonzero(self.total)
        X,n = self.X[u],self.total[u]
        for i in range(40):
            p = 1./(1.+np.exp(-(X@b)))
            w = n*p*(1-p)
            v = np.linalg.inv(X.T @ (w[:,None]*X))
            step = v @ (self.suff - p*n @ X)
            if np.max(abs(step)) < 1e-11:
                break
            b = b + step/max(1., np.max(abs(step))/2.)
        else:
            raise ArithmeticError('No stable Newton fit')
        se = np.sqrt(np.diag(v)[1:])
        theta = np.r_[b[1:],se]
        logvals = b[1:,None] + se[:,None]*np.array([0.,-Z,Z])
        return b,v,X,p,w,theta,logvals

    def moves(self,n):
        # Grouped swaps can move multiple records at once.
        y = int(self.rng.integers(2)) if self.small else int(self.rng.random()<.15)
        cnt = self.counts[y]
        if self.rng.random() < .8:
            a,b = np.searchsorted(cnt.cumsum(),self.rng.integers(cnt.sum(),size=(2,n)),side='right')
        else:
            a,b = self.rng.choice(np.flatnonzero(cnt),size=(2,n))
        k = self.rng.integers(len(self.groups),size=n)
        delta = self.stride[k]*(self.levels[b,k]-self.levels[a,k])
        keep = (delta!=0)&(a+delta!=b)
        a,b,delta = a[keep],b[keep],delta[keep]
        return y,np.array([a,b,a+delta,b-delta]),np.minimum(cnt[a],cnt[b])

    def jac(self,f,m):
        # Derivative of (b, SE) w.r.t. counts, holding X'y fixed across each swap.
        b,V,X,p,w,theta,_ = f
        se = theta[len(b)-1:]
        U = (X@V)[:,1:]
        H = X.T@((w*(1-2*p))[:,None]*U**2)
        idx = np.unique(m) if self.small else self.codes
        P = 1./(1.+np.exp(-(self.X[idx]@b)))
        A = self.X[idx]@V
        db = -P[:,None]*A
        dse = -(db@H+(P*(1-P))[:,None]*A[:,1:]**2)/(2*se)
        D = np.column_stack([db[:,1:],dse])
        if self.small:
            m = np.searchsorted(idx,m)
        return D[m[2]]+D[m[3]]-D[m[0]]-D[m[1]]

    def update(self,y,m,s):
        d = s*np.array([-1,-1,1,1])
        self.counts[y,m] += d
        self.total[m] += d

    def save(self,filename):
        with (self.folder/filename).open('w',newline='') as fp:
            w = csv.writer(fp)
            w.writerow(self.variables+['cases','controls'])
            for i in np.flatnonzero(self.total):
                w.writerow([gr[self.levels[i,j]]['level'] for j,gr in enumerate(self.groups)]
                         + [self.counts[1,i],self.counts[0,i]])

    def run(self,seed,steps,filename):
        f = self.fit(np.zeros(len(self.suff)))
        stalls = 0
        best = np.inf
        final = False
        # First approach central ORs and interval widths. Then target band violations.
        w = np.r_[np.ones(len(self.target)),np.full(len(self.target),8. if self.small else 18.)]
        tol = np.minimum(.02,.05*self.target) if not self.small else np.full_like(self.target,.02)
        for i in range(steps+1):
            delta = np.exp(f[-1])-self.target
            err = np.max(abs(delta)/tol)
            if i%100==0 or err<=1 or i==steps:
                print(seed,i,round(err,4),np.round(np.max(abs(delta),axis=0),4),flush=True)
            if err<best:
                best=err
                self.save(filename)
            if err<=1 or i==steps:
                break
            if not final and (err<2 or stalls>=10 or i>=steps*.65):
                final = True
                stalls = 0
            if stalls>=25:
                print('stalled',seed,i,best,flush=True)
                break
            y,m,bounds = self.moves(8000)
            J = self.jac(f,m)
            if final:
                # Hinge loss with a small pull to the centre.
                p = len(self.target)
                L = np.stack((J[:,:p],J[:,:p]-Z*J[:,p:],J[:,:p]+Z*J[:,p:]),axis=2)
                def loss(logvals):
                    z = abs((np.exp(logvals)-self.target)/tol)
                    return np.sum(np.maximum(0,z-.93)**2 + .0001*z**2,axis=(-2,-1))
                s = np.ones(len(J),dtype=int)
                gain = loss(f[-1])-loss(f[-1]+L)
            else:
                r = (self.theta-f[-2])*w
                J *= w
                dot = J@r
                norm = (J**2).sum(axis=1)
                s = np.clip(np.rint(dot/np.maximum(norm,1e-20)),1,bounds).astype(int)
                gain = s*(2*dot-s*norm)
            improved=False
            for k in np.argsort(gain)[-1:-7:-1]:
                if gain[k]<=0:
                    break
                size=s[k]
                while size>0:
                    self.update(y,m[:,k],size)
                    trial = self.fit(f[0])
                    ok = (loss(trial[-1]) < loss(f[-1]) if final else
                          np.sum(((self.theta-trial[-2])*w)**2) < r@r)
                    if ok:
                        f=trial
                        improved=True
                        break
                    self.update(y,m[:,k],-size)
                    size//=2
                if improved:
                    break
            stalls = 0 if improved else stalls+1
        print('best',seed,best,flush=True)


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('pid',choices=['PMC11220119','PMC11682220'])
    parser.add_argument('seed',type=int)
    args = parser.parse_args()
    prob = Problem(args.pid,args.seed)
    prob.run(args.seed,2000 if prob.small else 3000,f'candidate_{args.seed}.csv')
