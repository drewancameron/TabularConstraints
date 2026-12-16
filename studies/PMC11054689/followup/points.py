"""Find integer samples matching 18 adjusted ORs only. No CI claim."""
import argparse
import csv
import numpy as np
from scipy.special import expit
from scipy.spatial import cKDTree
from model import levels, profiles, targets, counts, coeffs, tol, DIR, names

codes,strides,X=profiles()
yt=np.r_[375,counts[:,0]]
target=coeffs[:,0]
goal=np.log(target)
weights=1/np.log1p(.005/target)

def init(rng,ordered):
    if ordered:
        out=[]
        for field in ['cases','controls']:
            m=np.array([np.repeat(np.arange(len(group)),[int(row[field]) for row in group])
                        for group in levels]).T
            rng.shuffle(m[:,4])
            needed=np.bincount(m[:,5])
            m[:,5]=0
            for j in (3,2,1):
                candidates=np.flatnonzero((m[:,4]>=j)&(m[:,5]==0))
                m[rng.choice(candidates,size=needed[j],replace=False),5]=j
            for j in (0,1,2,3,6):
                rng.shuffle(m[:,j])
            assert np.all(m[:,4]>=m[:,5])
            out.append(m@strides)
        return np.concatenate(out)
    return np.concatenate([np.array([rng.permutation(np.repeat(np.arange(len(group)),
        [int(row[field]) for row in group])) for group in levels]).T@strides
        for field in ['cases','controls']])

def refit(ids,beta):
    sample=X[ids]
    for _ in range(25):
        p=expit(sample@beta)
        H=(sample.T*(p*(1-p)))@sample
        score=yt-sample.T@p
        if np.max(abs(score))<1e-9:
            return beta,np.linalg.inv(H)
        beta=beta+np.linalg.solve(H,score)
    raise ArithmeticError("GLM did not converge")

def loss(b):
    z=abs(b)
    return np.sum(.04*z*z+np.maximum(z-.66,0)**2,axis=-1)

def proposals(rng,ids,n):
    ij=rng.integers(375,size=(n,2))
    controls=rng.random(n)<.35
    ij[controls]=375+rng.integers(96,size=(controls.sum(),2))
    v=rng.integers(7,size=n)
    ij.sort(axis=1)
    i,j=ij.T
    shift=(codes[ids[i],v]-codes[ids[j],v])*strides[v]
    return np.unique(np.column_stack([i,j,shift])[shift!=0],axis=0)

def search(seed,steps,ordered):
    rng=np.random.default_rng(seed)
    if ordered:
        # For this sensitivity explicitly target the wider componentwise bands.
        weights[:] = 1/np.log1p(tol['wider'][:,0]/target)
    ids=init(rng,ordered)
    beta,V=refit(ids,np.zeros(19))
    stuck=0
    for step in range(steps+1):
        b=(beta[1:]-goal)*weights
        obj=loss(b)
        worst=np.max(abs(np.exp(beta[1:])-target))
        if step%10==0 or worst<.005 or step==steps:
            print(seed,step,round(float(obj),4),round(float(worst),6),flush=True)
        if worst<.005 or step==steps or (ordered and np.all(abs(np.exp(beta[1:])-target)<tol["wider"][:,0])):
            break
        impact=-(X@V[:,1:])*expit(X@beta)[:,None]*weights
        moves=proposals(rng,ids,11000 if not stuck else 35000)
        i,j,s=moves.T
        a=ids[i]; c=ids[j]
        if ordered:
            allowed=codes[:,4]>=codes[:,5]
            ok=allowed[a-s]&allowed[c+s]
            moves=moves[ok]
            i,j,s=moves.T
            a=ids[i]; c=ids[j]
        delta=impact[a-s]+impact[c+s]-impact[a]-impact[c]
        costs=loss(delta+b)
        choices=moves[:,None,:]
        if stuck:
            # Pair two disjoint swaps, retrieving nearest predicted corrections.
            p0=rng.permutation(len(delta))[:1800]
            _,p1=cKDTree(delta).query(-delta[p0]-b,k=5,eps=.15)
            p0=np.repeat(p0,5)
            p1=p1.ravel()
            ok=(i[p0]!=i[p1])&(i[p0]!=j[p1])&(j[p0]!=i[p1])&(j[p0]!=j[p1])
            p0,p1=p0[ok],p1[ok]
            choices=np.stack([moves[p0],moves[p1]],axis=1)
            costs=loss(b+delta[p0]+delta[p1])
        for m in np.argsort(costs)[:15]:
            if costs[m]>=obj*1.02:
                break
            trial=ids.copy()
            for i,j,s in choices[m]:
                trial[i]-=s
                trial[j]+=s
            beta2,V2=refit(trial,beta)
            if loss((beta2[1:]-goal)*weights)<obj-1e-9:
                ids,beta,V=trial,beta2,V2
                stuck=0
                break
        else:
            stuck+=1
            if stuck>=8:
                break
    print('final',step,beta[0],np.round(np.exp(beta[1:])-target,6))
    save(seed,ids)

def save(seed,ids):
    totals=np.array([np.bincount(r,minlength=len(X)) for r in [ids[:375],ids[375:]]]).T
    with (DIR/f'points_{seed}.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(names+['cases','controls'])
        for k in np.flatnonzero(totals.sum(axis=1)):
            w.writerow([g[l]['level'] for g,l in zip(levels,codes[k])]+list(totals[k]))

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('seed',type=int)
    ap.add_argument('--steps',type=int,default=500)
    ap.add_argument("--ordered",action="store_true")
    args=ap.parse_args()
    search(args.seed,args.steps,args.ordered)
