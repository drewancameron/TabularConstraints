"""Integer search for small main-effects models. See batch/README.md.

Requires NumPy and SciPy. Each move exchanges a single predictor between
two members of an outcome group. The exact acceptance test uses refitted
ORs and both limits. A search miss never certifies infeasibility.
"""
import argparse
import csv
from itertools import product
from pathlib import Path
import numpy as np
from scipy.special import expit
from scipy.spatial import cKDTree
from check import ROOT, Z, tolerance, write


class Model:
    def __init__(self, folder):
        self.folder = folder
        with (folder/'inputs.csv').open() as f:
            records = list(csv.DictReader(f))
        self.keys = list(dict.fromkeys(r['variable'] for r in records if r['aor']))
        self.levels, targets = [], []
        self.margin = []
        for key in self.keys:
            rows = sorted((r for r in records if r['variable']==key), key=lambda r:-int(r['reference']))
            self.margin.append(np.array([[int(r[k]) for r in rows] for k in ['cases','controls']]))
            self.levels.append([r['level'] for r in rows])
            targets.extend(rows[1:])
        self.shape = [len(levels) for levels in self.levels]
        self.grid = np.array(list(product(*map(range,self.shape))))
        self.g = len(self.grid)
        self.X = np.column_stack([np.ones(self.g)] +
                    [(self.grid[:,j]==val) for j,n in enumerate(self.shape) for val in range(1,n)])
        self.events = np.r_[sum(self.margin[0][0]),np.concatenate([m[0,1:] for m in self.margin])]
        self.target = np.array([[r[k] for k in ['aor','al','au']] for r in targets])
        self.tol = np.array([[tolerance(s,'wider') for s in row] for row in self.target])
        self.precise = np.array([[tolerance(s,'printed') for s in row] for row in self.target])
        self.want = self.target.astype(float)
        # OR, lower and upper in a single log-linear prediction vector per term
        self.z = np.array([0.,-Z,Z])
        self.strides = [int(np.prod(self.shape[j+1:])) for j in range(len(self.shape))]
        self.moves = self.swaps()

    def initial(self, rng):
        if getattr(self, "fixed", None) is not None:
            return self.initial_fixed(rng)
        return np.hstack([np.bincount(sum(rng.permutation(np.repeat(np.arange(n),m[t]))*s
                    for n,m,s in zip(self.shape,self.margin,self.strides)),minlength=self.g)
                    for t in (0,1)])

    def fix_pair(self, group, j, k, a, b, size):
        self.fixed = group,j,k,a,b,size
        mask = (self.grid[:,j] == a) & (self.grid[:,k] == b)
        v = np.zeros(2*self.g, dtype=int)
        v[group*self.g:(group+1)*self.g] = mask
        hits = v[self.moves]
        self.moves = self.moves[hits[:,0]+hits[:,1] == hits[:,2]+hits[:,3]]

    def initial_fixed(self, rng):
        group,j,k,a,b,size = self.fixed
        counts = []
        for t in range(2):
            levels = [rng.permutation(np.repeat(np.arange(n),m[t]))
                      for n,m in zip(self.shape,self.margin)]
            if t==group:
                first = np.flatnonzero(levels[j]==a)
                other = np.flatnonzero(levels[j]!=a)
                pick = np.r_[first[:size],other[:sum(levels[k]==b)-size]]
                rest = np.setdiff1d(np.arange(len(levels[j])),pick)
                levels[k][np.r_[pick,rest]] = np.r_[levels[k][levels[k]==b],levels[k][levels[k]!=b]]
                assert sum((levels[j]==a)&(levels[k]==b)) == size
            counts.append(np.bincount(sum(s*x for s,x in zip(self.strides,levels)),minlength=self.g))
        return np.hstack(counts)

    def swaps(self):
        i,j = np.triu_indices(self.g,k=1)
        for_moves = []
        for v,s in enumerate(self.strides):
            d = s*(self.grid[j,v]-self.grid[i,v])
            keep = (d != 0) & (i+d != j)
            for_moves.append(np.column_stack([i,j,i+d,j-d])[keep])
        moves = np.vstack(for_moves).astype(np.int32)
        return np.vstack([moves,moves+self.g])

    def fit(self, c, beta=None):
        n = c[:self.g]+c[self.g:]
        X = self.X
        if beta is None:
            beta = np.zeros(X.shape[1])
        for _ in range(30):
            p = expit(X@beta)
            w = n*p*(1-p)
            V = np.linalg.inv(X.T@(w[:,None]*X))
            step = V@(self.events - X.T@(n*p))
            if np.max(abs(step))<1e-11:
                break
            beta = beta + step/max(1,np.max(abs(step))/3)
        else:
            raise ArithmeticError('unstable fit')
        if not np.all(np.isfinite(V)) or np.min(np.diag(V))<=0:
            raise ArithmeticError("singular information")
        se = np.sqrt(np.diag(V)[1:])
        logs = beta[1:,None] + se[:,None]*self.z
        # Since X' y is fixed, only changes to the pooled counts affect beta.
        B = -(X@V) * p[:,None]
        U = -(X@V[:,1:])**2/(2*se)
        D = (p*(1-p))[:,None]*U + B@(X.T@((w*(1-2*p))[:,None]*U))
        diff = B[:,1:,None]+D[:,:,None]*self.z
        return logs, beta, diff

    def search(self,rng,steps=140):
        c = self.initial(rng)
        logs,beta,diff = self.fit(c)
        best = (np.inf,None,None)
        # Center and halfwidth of allowed log-effect interval
        tol = np.minimum(self.tol,self.want*.95)
        low,high = np.log(self.want-tol),np.log(self.want+tol)
        mid,half = (low+high)/2, (high-low)/2
        def score(x):
            d = np.abs(x)
            return np.sum(np.maximum(0,d-.90)**2+.001*d*d,axis=-1)
        for it in range(steps):
            x = ((logs-mid)/half).ravel()
            err = np.max(abs(np.exp(logs)-self.want)/self.tol)
            if err < best[0]:
                best = (err,c.copy(),logs.copy())
            if err <= 1:
                break
            M = self.moves[(c[self.moves[:,0]]>0)&(c[self.moves[:,1]]>0)]
            # Pooled-equivalent moves have the same local effect.
            if len(M)>12000:
                M = M[rng.choice(len(M),size=12000,replace=False)]
            D = (diff/half).reshape(self.g,-1)
            D = np.vstack([D,D])
            J = D[M[:,2]]+D[M[:,3]]-D[M[:,0]]-D[M[:,1]]
            # Suppress directions with little variation until nearer feasibility.
            loss = score(x)
            costs = score(x+J)
            idx = np.argpartition(costs,8)[:8]
            proposals = [(costs[i],M[i:i+1]) for i in idx]
            if costs[idx].min() >= loss * .97 or it%12==11:
                # Find pairs whose predicted effects almost cancel the residual.
                K = rng.choice(len(M),min(1300,len(M)),replace=False)
                tree = cKDTree(J, leafsize=16)
                dist,L = tree.query(-x-J[K],k=3,eps=.3)
                K,L = np.repeat(K,3),L.ravel()
                costs2 = score(x+J[K]+J[L])
                for i in np.argpartition(costs2,12)[:12]:
                    proposals.append((costs2[i],M[[K[i],L[i]]]))
            accepted = False
            for _,move in sorted(proposals,key=lambda a:a[0]):
                tmp = c.copy()
                np.add.at(tmp,move,[-1,-1,1,1])
                if np.min(tmp)<0:
                    continue
                try:
                    vals = self.fit(tmp,beta)
                except (ArithmeticError,np.linalg.LinAlgError):
                    continue
                if score(((vals[0]-mid)/half).ravel()) < loss-1e-12:
                    c, (logs,beta,diff) = tmp, vals
                    accepted = True
                    break
            if not accepted:
                break
        return best

    def save(self, c, name):
        rows = []
        for i,v in enumerate(self.grid):
            if c[i]+c[self.g+i]:
                r = {k:self.levels[j][a] for j,(k,a) in enumerate(zip(self.keys,v))}
                rows.append(dict(**r,cases=c[i],controls=c[self.g+i]))
        write(self.folder,name,rows,self.keys+['cases','controls'])


if __name__=='__main__':
    p = argparse.ArgumentParser()
    p.add_argument('pid')
    p.add_argument('--starts',type=int,default=20)
    p.add_argument('--seed',type=int,default=111)
    p.add_argument('--hits',type=int,default=3)
    args=p.parse_args()
    m=Model(ROOT/'studies'/args.pid)
    hit=0
    best=np.inf
    for seed in range(args.seed,args.seed+args.starts):
        err,c,logs=m.search(np.random.default_rng(seed))
        print(seed,round(err,5),flush=True)
        if err<best:
            m.save(c,'best')
            best=err
        if err<=1:
            hit+=1
            m.save(c,f'fit_{seed}')
            if hit>=args.hits:
                break
