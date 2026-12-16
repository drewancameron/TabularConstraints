"""Conditional on an alternative duration block only. Uses NumPy and SciPy."""
from pathlib import Path
from itertools import product
import csv
import numpy as np
from scipy.special import expit
from statistics import NormalDist

root=Path(__file__).resolve().parent

def read(name):
    with (root/name).open() as f:
        return list(csv.DictReader(f))


rows=read('inputs.csv')
recovery,=read('duration.csv')
for r in rows:
    if r['variable']=='duration':
        suffix = {'lt6':'lt6','mo6_12':'6_12','gt12':'gt12'}[r['level']]
        r['cases']=recovery['yes_'+suffix]
        assert r['controls']==recovery['no_'+suffix]

variables=list(dict.fromkeys(r['variable'] for r in rows))
groups=[[r for r in rows if r['variable']==v] for v in variables]
grid=np.array(list(product(*(range(len(g)) for g in groups))))
stride=np.array([np.prod([len(g) for g in groups[i+1:]],dtype=int) for i in range(len(groups))])
terms=[r for r in rows if r['reference']=='0']
n=len(grid)
X=np.stack([np.ones(n),*(grid[:,i]==j for i,g in enumerate(groups)
                         for j,r in enumerate(g) if r['reference']=='0')],axis=1).astype(float)
Y=np.array([169]+[int(r['cases']) for r in terms])
z=NormalDist().inv_cdf(.975)
target=np.array([[float(r[k]) for r in terms] for k in ('aor','al','au')])
tol=np.maximum(.0005,np.minimum(.02,.05*target))


def initial(rng):
    # First 169 are cases. Each array entry identifies a predictor profile.
    return np.concatenate([sum(rng.permutation(np.repeat(np.arange(len(g)),
                           [int(r[k]) for r in g]))*s for g,s in zip(groups,stride))
                           for k in ('cases','controls')])


def fit(profile,b):
    design=X[profile]
    for _ in range(30):
        p=expit(design@b)
        w=p*(1-p)
        V=np.linalg.inv(design.T@(w[:,None]*design))
        delta=V@(Y-design.T@p)
        if abs(delta).max()<1e-11: break
        b=b+delta/max(1.,abs(delta).max()/2)
    else: raise ValueError("No convergence")
    se=np.sqrt(V.diagonal()[1:])
    theta=np.stack((b[1:],b[1:]-z*se,b[1:]+z*se))
    # Derivatives per profile count, holding X'y fixed.
    B=-(design@V)[:,1:]**2/(2*se)
    U=design.T@(B*(w*(1-2*p))[:,None])
    def influence(ii):
        x=X[ii]
        prob=expit(x@b)[:,None]
        S=x@V
        A=S[:,1:]
        db=-prob*A
        dse=-prob*((1-prob)*A**2/(2*se)+S@U)
        return np.stack((db, db-z*dse, db+z*dse),axis=1)
    return b,theta,influence


def optimize(profile,b,rng,exponent,budget,batch,compound,hold_pair=None):
    b,theta,influence=fit(profile,b)
    scale=(target/tol)**exponent
    centre=np.log(target)
    width=.7 * scale * tol / target
    def loss(error):
        return np.sum(np.maximum(0,abs(error)-width)**2 + .04*error**2,axis=(-1,-2))
    stalled=0
    for _ in range(budget):
        r=(centre-theta)*scale
        score=loss(r)
        i=rng.integers(len(profile),size=batch)
        j=rng.integers(0,np.where(i<169,169,225))+np.where(i<169,0,169)
        k=rng.integers(len(groups),size=batch)
        delta=(grid[profile[j],k]-grid[profile[i],k])*stride[k]
        keep=(delta!=0)&(profile[i]+delta!=profile[j])
        if hold_pair is not None:
            # Optional intersection constraint used by endpoints/search.py.
            keep &= (hold_pair[profile[i]]+hold_pair[profile[j]] ==
                     hold_pair[profile[i]+delta]+hold_pair[profile[j]-delta])
        i,j,delta=i[keep],j[keep],delta[keep]
        u=profile[i]+delta
        v=profile[j]-delta
        names,index=np.unique(np.r_[profile,u,v],return_inverse=True)
        A=influence(names)*scale
        idx=index[:len(profile)]
        a,c=np.split(index[len(profile):],2)
        J=A[a]+A[c]-A[idx[i]]-A[idx[j]]
        scores=loss(r-J)
        moves=[(scores[q], [q]) for q in np.argsort(scores)[:5]]
        if compound:
            # Try pairs of disjoint swaps with complementary local influence.
            q1=rng.choice(len(i),size=192,replace=False)
            norms=np.sum(J*J,axis=(-1,-2))
            err=(r-J[q1]).reshape(len(q1),-1)
            pair_err=norms[None,:]+np.sum(err*err,axis=1)[:,None]-2*err@J.reshape(len(i),-1).T
            subset=np.argpartition(pair_err.ravel(),80)[:80]
            x,y=np.unravel_index(subset,pair_err.shape)
            x=q1[x]
            d=loss(r-J[x]-J[y])
            for a in np.argsort(d):
                many=[x[a],y[a]]
                if len(set(i[many])|set(j[many]))==4: moves.append((d[a],many))
                if len(moves)==15: break
        for _,m in sorted(moves,key=lambda z:z[0]):
            trial=profile.copy()
            trial[i[m]],trial[j[m]]=u[m],v[m]
            try: new,theta2,inf=fit(trial,b)
            except (ValueError,np.linalg.LinAlgError): continue
            if loss((centre-theta2)*scale)<score-1e-11:
                profile,b,theta,influence=trial,new,theta2,inf
                stalled=0
                break
        else:
            stalled+=1
            if stalled>=10: break
        if np.all(abs(np.exp(theta)-target)<=tol): break
    return profile,b,theta


def save(profile,seed):
    yes,no=(np.bincount(g,minlength=n) for g in (profile[:169],profile[169:]))
    with (root/f'conditional_{seed}.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(variables+['cases','controls'])
        for ind in np.flatnonzero(yes+no):
            w.writerow([g[j]['level'] for g,j in zip(groups,grid[ind])]+[yes[ind],no[ind]])


if __name__=='__main__':
    with (root/'conditional_log.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['seed','largest_scaled_error','failed_wider_components','failed_printed_components'])
        for seed in range(1,7):
            rng=np.random.default_rng(seed)
            profile,b=initial(rng),np.zeros(X.shape[1])
            for stage in ((.12,120,5000,False),(.45,80,5000,True),(.8,60,8000,True),(1,80,8000,True)):
                profile,b,theta=optimize(profile,b,rng,*stage)
                err=abs(np.exp(theta)-target)
                if np.all(err<=tol): break
            score=(err/tol).max()
            print(seed,score,(err>tol).sum(),flush=True)
            w.writerow([seed,score,(err>tol).sum(),(err>.0005).sum()])
            f.flush()
            if score<=1:
                save(profile,seed)
