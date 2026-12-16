"""Regenerate the two saved integer fits from the successful seeds.

Profiles are mixed-radix indices into grid. Each optimization keeps the
230 events first, swapping one factor at a time between members of the same
outcome group. The second run preserves the case overlap of interest.
"""
from statistics import NormalDist
from scipy.spatial import cKDTree
import csv
import sys
from itertools import product
from pathlib import Path
import numpy as np

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root.parents[1]/'batch'))
from check import tolerance
from swapfit import SwapFit

with (root/'inputs.csv').open() as f:
    rows = list(csv.DictReader(f))
keys = list(dict.fromkeys(r['variable'] for r in rows))
groups = [[r for r in rows if r['variable']==k] for k in keys]
shape = [len(g) for g in groups]
grid = np.array(list(product(*map(range,shape))))
stride = np.array([np.prod(shape[i+1:],dtype=int) for i in range(len(keys))])
X = np.stack([np.ones(len(grid)), *(grid[:,i]==j for i,g in enumerate(groups)
             for j,r in enumerate(g) if r['reference']=='0')], axis=1)
terms = [r for r in rows if r['aor']]
Y = np.array([sum(int(r['cases']) for r in groups[0])] + [int(r['cases']) for r in terms])
target = np.array([[r[t] for r in terms] for t in ['aor','al','au']])
tol = np.vectorize(lambda s:tolerance(s,'wider'))(target)
target = target.astype(float)
def matches(theta):
    return np.all(abs(np.exp(theta)-target)<=tol)
model = SwapFit(groups,stride,lambda ix:X[ix],Y,target,tol,matches)
def save(profile,name):
    a,b = [np.bincount(x,minlength=len(grid)) for x in (profile[:Y[0]],profile[Y[0]:])]
    with (root/(name+'.csv')).open('w',newline='') as f:
        writer = csv.writer(f)
        writer.writerow(keys+['cases','controls'])
        for ix in np.flatnonzero(a+b):
            writer.writerow([g[j]['level'] for g,j in zip(groups,grid[ix])]+[a[ix],b[ix]])

def structured_initial(rng,dependence):
    seq = []
    for y in ('cases', 'controls'):
        n = sum(int(r[y]) for r in groups[0])
        latent = rng.normal(size=n)
        x = np.zeros(n,dtype=int)
        for i,g in enumerate(groups):
            order = rng.normal(size=n)
            if 3<=i<=7:
                order = dependence*latent + (1-dependence)*order
            x[order.argsort()] += stride[i]*np.repeat(np.arange(len(g)),[int(r[y]) for r in g])
        seq.append(x)
    return np.concatenate(seq)


def moves(x,hold=False):
    out = []
    for offset,rows in ((0,x[:Y[0]]),(Y[0],x[Y[0]:])):
        _,members = np.unique(rows,return_index=True)
        left,right = np.triu_indices(len(members),k=1)
        left,right = members[left]+offset,members[right]+offset
        for j,s in enumerate(stride):
            diff = (grid[x[right],j]-grid[x[left],j])*s
            choose = (diff!=0)&(x[left]+diff!=x[right])
            if hold and not offset and j in (2,9):
                pair = ((grid[:,2]==0)&(grid[:,9]==0)).astype(int)
                choose &= pair[x[left]]+pair[x[right]] == pair[x[left]+diff]+pair[x[right]-diff]
            out.append(np.column_stack([left[choose],right[choose],diff[choose]]))
    return np.vstack(out)


def refine(x,budget,hold=False):
    b,t,fn = model.fit(x,np.zeros(len(Y)))
    scale = target/tol
    mid = np.log(target)
    def loss(r):
        return np.sum((np.maximum(0,abs(r)-.965)**2+.0001*r*r),axis=-1)
    best = np.inf
    for step in range(budget+1):
        r = ((mid-t)*scale).ravel()
        err = abs(np.exp(t)-target)/tol
        if err.max()<best:
            best = err.max()
            best_x = x.copy()
            print('refine',step,best,(err>1).sum(),float(loss(r)),flush=True)
        if best <= 1 or step==budget:
            break
        m = moves(x,hold)
        i,j,d = m.T
        a = fn(np.arange(len(grid)))*scale
        J = (a[x[i]+d]+a[x[j]-d]-a[x[i]]-a[x[j]]).reshape(len(i),-1)
        # Keep one representative per change in the pooled profile vector.
        unique = np.unique(np.c_[np.minimum(x[i],x[j]),np.maximum(x[i],x[j]),
                           np.minimum(x[i]+d,x[j]-d)],axis=0,return_index=True)[1]
        J = J[unique]
        m = m[unique]
        cost = loss(r-J)
        idx = np.argpartition(cost,5)[:5]
        cand = [(cost[k],[k]) for k in idx]
        if min(cost[idx])>=loss(r)*.98:
            # Complementary pairs, ranked on a local approximation before refitting.
            w = np.minimum(1,np.maximum(.15,(abs(r)-.7)/.45))
            jw = J*w
            tree = cKDTree(jw,leafsize=12)
            _,q = tree.query(r*w-jw,k=5,eps=.5)
            p,q = np.repeat(np.arange(len(m)),5),q.ravel()
            costs = loss(r-J[p]-J[q])
            for k in np.argpartition(costs,60)[:60]:
                cand.append((costs[k],[p[k],q[k]]))
        for _,js in sorted(cand,key=lambda v:v[0]):
            a,b2,d = m[js].T
            if len(set(a)|set(b2))<2*len(js): continue
            proposal = x.copy()
            proposal[a]+=d
            proposal[b2]-=d
            try:
                newb,newt,newfn = model.fit(proposal,b)
            except (ValueError,np.linalg.LinAlgError): continue
            if loss(((mid-newt)*scale).ravel())<loss(r)-1e-10:
                x,b,t,fn = proposal,newb,newt,newfn
                break
        else:
            break
    return best_x,best



# Pick provisional log OR and SE targets inside the simultaneous log-Wald
# bands. The intermediate loss only guides the search. Final acceptance
# tests every reported component on its original scale.

z = NormalDist().inv_cdf(.975)
lo = np.log(target-tol)
hi = np.log(target+tol)
bol = np.maximum(lo[0],(lo[1]+lo[2])/2)
boh = np.minimum(hi[0],(hi[1]+hi[2])/2)
bc = bol + (.5+np.array([-.28,.16,.18,-.26,0,0,0,0,0,0,-.24,0]))*(boh-bol)
se_lo = np.maximum(lo[2]-bc,bc-hi[1])/z
se_hi = np.minimum(hi[2]-bc,bc-lo[1])/z
sec = se_lo + (.5+np.array([.29,0,-.25,.29,0,0,0,0,0,.1,.31,0]))*(se_hi-se_lo)
want = np.stack([bc,sec])
sel = np.array([1,1,1,1,.15,.15,.15,.15,.15,1,1,1])
def transform(t):
    return np.stack([t[...,0,:],(t[...,2,:]-t[...,1,:])/(2*z)],axis=-2)

def steer(x,rng,stage,steps,hold=False):
    b,t,fn = model.fit(x,np.zeros(len(Y)))
    scale = np.stack([np.ones(len(terms)), (1+sel*stage*9)])
    if stage<.5: scale = scale*(np.array([8,22,5,7,4,4,4,4,4,8,12,8])/5)
    for step in range(steps):
        r = ((want-transform(t))*scale).ravel()
        # Rank exchanges of one variable in either group, and pairs of exchanges.
        m = moves(x,hold)
        ix = rng.choice(len(m),size=min(7500,len(m)),replace=False)
        m=m[ix]
        i,j,d=m.T
        a = (transform(fn(np.arange(len(grid))))*scale).reshape(len(grid),-1)
        J = a[x[i]+d]+a[x[j]-d]-a[x[i]]-a[x[j]]
        norms = np.sum(J*J,axis=1)
        cost = np.sum((r-J)**2,axis=1)
        ix = np.argpartition(cost,8)[:8]
        cand = [(cost[k],[k]) for k in ix]
        if min(cost[ix])>=np.dot(r,r)*.98:
            q1=rng.choice(len(i),size=min(320,len(i)),replace=False)
            err=r-J[q1]
            costs=norms[None,:]+np.sum(err*err,axis=1)[:,None]-2*err@J.T
            a1,a2=np.unravel_index(np.argpartition(costs.ravel(),64)[:64],costs.shape)
            for k,l in zip(a1,a2):
                cand.append((costs[k,l],[q1[k],l]))
        for _,js in sorted(cand,key=lambda v:v[0]):
            a,b2,d = m[js].T
            if len(set(a)|set(b2))<2*len(js): continue
            proposal = x.copy()
            proposal[a]+=d
            proposal[b2]-=d
            try:
                newb,newt,newfn = model.fit(proposal,b)
            except (ValueError,np.linalg.LinAlgError): continue
            if np.sum(((want-transform(newt))*scale)**2)<np.dot(r,r)-1e-10:
                x,b,t,fn = proposal,newb,newt,newfn
                break
        else:
            break
    print(stage,step,np.round(transform(t)[1],4),flush=True)
    return x


def force(x,k,rng):
    x=x.copy()
    values=grid[x[:Y[0]]]
    credit=np.flatnonzero(values[:,2]==0)
    no_credit=np.flatnonzero(values[:,2]==1)
    selected=np.r_[rng.permutation(credit)[:k],rng.permutation(no_credit)[:183-k]]
    x[:Y[0]]+=(1-values[:,9])*stride[9]
    x[selected]-=stride[9]
    return x

def polish(x,rng,exponent,budget):
    b,t,fn=model.fit(x,np.zeros(len(Y)))
    scale=(target/tol)**exponent
    mid=np.log(target)
    half=.7*scale*tol/target
    def loss(err):
        return np.sum(np.maximum(0,abs(err)-half.ravel())**2+.04*err**2,axis=-1)
    for step in range(budget):
        r=((mid-t)*scale).ravel()
        m=moves(x,True)
        m=m[rng.choice(len(m),min(7500,len(m)),replace=False)]
        i,j,d=m.T
        a=(fn(np.arange(len(grid)))*scale).reshape(len(grid),-1)
        J=a[x[i]+d]+a[x[j]-d]-a[x[i]]-a[x[j]]
        cost=loss(r-J)
        ix=np.argpartition(cost,8)[:8]
        cand=[(cost[k],[k]) for k in ix]
        if min(cost[ix])>=loss(r)*.98:
            q1=rng.choice(len(i),size=min(320,len(i)),replace=False)
            err=r-J[q1]
            costs=np.sum(J*J,axis=1)[None,:]+np.sum(err*err,axis=1)[:,None]-2*err@J.T
            a1,a2=np.unravel_index(np.argpartition(costs.ravel(),64)[:64],costs.shape)
            for k,l in zip(a1,a2):
                cand.append((loss(r-J[q1[k]]-J[l]),[q1[k],l]))
        for _,js in sorted(cand,key=lambda v:v[0]):
            a,b2,d=m[js].T
            if len(set(a)|set(b2))<2*len(js): continue
            proposal=x.copy()
            proposal[a]+=d
            proposal[b2]-=d
            try:
                newb,newt,newfn=model.fit(proposal,b)
            except (ValueError,np.linalg.LinAlgError): continue
            if loss(((mid-newt)*scale).ravel())<loss(r)-1e-10:
                x,b,t,fn=proposal,newb,newt,newfn
                break
        else:
            break
        if matches(t): break
    return x,t


def generate():
    rng=np.random.default_rng(5)
    x=structured_initial(rng,.65+5*.03)
    for stage in (1.,.5,.2,.1):
        x=steer(x,rng,stage,180)
    b,t,_=model.fit(x,np.zeros(len(Y)))
    for stage in ((.8,80,8000,True),(1,100,10000,True)):
        x,b,t=model.optimize(x,b,rng,*stage)
    x,best=refine(x,30)
    assert best<=1
    save(x,'refined_5')

    # Start from the saved table's profile order, fix the marginal lower bound.
    rng=np.random.default_rng(103)
    pooled=np.concatenate([np.sort(x[:Y[0]]),np.sort(x[Y[0]:])])
    x=force(pooled,52,rng)
    for stage in (1.,.5,.2,.1):
        x=steer(x,rng,stage,180,True)
    for stage in (.8,1):
        x,t=polish(x,rng,stage,100)
    x,best=refine(x,22,True)
    assert best<=1
    save(x,'refined_52_103')

if __name__=='__main__':
    generate()
