"""Guided single and multiple within-outcome exchanges for retained targets."""
import sys,csv
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'batch'))
from search import Model
folder=Path(__file__).resolve().parent

def load(m,file):
    c=np.zeros(2*m.g,dtype=int)
    for r in csv.DictReader(file.open()):
        j=sum(s*q.index(r[v]) for s,q,v in zip(m.strides,m.levels,m.keys))
        c[j],c[j+m.g]=r['cases'],r['controls']
    return c

def run(m,base,seed,retained,steps,need=0):
    rng=np.random.default_rng(seed)
    c=base.copy()
    # An optional objective pushes the number of pooled profiles with
    # both exposures towards the marginal upper bound for cases.
    if need:
        both=((m.grid[:,2]==0)&(m.grid[:,3]==1)).astype(float)
        overlap=np.r_[both,both]
        assert m.keys[2:4]==["active","comorbidity"]
    A=m.moves
    z,b,diff=m.fit(c)
    best=(np.inf,None)
    want=m.want.ravel()[retained]
    tol=m.tol.ravel()[retained]
    for step in range(steps):
        period=150
        t=(step%period)/period
        # Cycle through proposal weights. Acceptance always uses the original bands.
        alpha=.36+.64*min(1,t*2)
        scale=(want/tol)**(alpha-1)
        scale=scale/scale.max()
        if need:scale=np.r_[scale,1.]
        weight=.10*(1-t)**2+.0002
        def loss(r):
            return (((np.maximum(abs(r)-.83,0)**2+weight*r*r)*scale**2).sum(axis=-1))
        def delta(z,counts):
            r=(np.exp(z.ravel()[retained])-want)/tol
            return np.r_[r,overlap@counts-need] if need else r
        x=delta(z,c)
        err=np.max(abs(x))
        if err<best[0]:
            best=(err,c.copy())
            if err<=1: break
        # Each component of a compound move is an exchange in one group.
        if step%period==period-1:
            print(step,best[0],flush=True)
            c=best[1].copy()
            z,b,diff=m.fit(c)
            continue
        trial=A[rng.integers(len(A),size=60000)]
        valid=(c[trial[:,0]]>0)&(c[trial[:,1]]>0)
        M=trial[valid][:3300]
        if len(M)<300:continue
        D=diff.reshape(m.g,-1)[:,retained]*(want/tol)
        if need:D=np.c_[D,both]
        i,j,u,v=(M%m.g).T
        J=D[u]+D[v]-D[i]-D[j]
        single=loss(x+J)
        ix=np.argpartition(single,12)[:12]
        choices=[(single[a],[a]) for a in ix]
        # Use Euclidean distance to an interior point to screen pairs.
        if single[ix].min()>loss(x)*.93 or step%4==3:
            w=scale*(.75+.5*rng.random(len(scale)))
            wj=J*w
            norm=(wj*wj).sum(axis=1)
            R=np.r_[rng.choice(len(M),180,replace=False),ix]
            Q=(x+J[R])*w
            cost=norm[None,:]+(Q*Q).sum(axis=1)[:,None]+2*Q@wj.T
            cand=np.argpartition(cost.ravel(),260)[:260]
            a,d=np.unravel_index(cand,cost.shape)
            a=R[a]
            score=loss(x+J[a]+J[d])
            choices.extend((score[k],[a[k],d[k]]) for k in np.argsort(score)[:16])
        limit=loss(x)
        # Allow small uphill steps early in each cycle to leave local minima.
        if step>=18:limit+=.16*(1-t)**2*rng.exponential()
        for est,idx in sorted(choices,key=lambda rr:rr[0]):
            if est>limit*1.2:break
            tmp=c.copy()
            np.add.at(tmp,M[idx],[-1,-1,1,1])
            if tmp.min()<0:continue
            try:q=m.fit(tmp,b)
            except (np.linalg.LinAlgError,ArithmeticError):continue
            if loss(delta(q[0],tmp))<limit and abs(q[0]-z).max()>1e-9:
                c=tmp
                z,b,diff=q
                break
    return best

if __name__=='__main__':
    m=Model(folder)
    mask=np.ones(m.want.size,dtype=bool)
    label=sys.argv[1]
    mask[6+['point','lower','upper'].index(label)]=False
    source='conditional_'+label
    c=load(m,folder/(source+'.csv'))
    err,c=run(m,c,821,mask,1800)
    print(label,err)
    m.save(c,('fit_' if err<=1 else 'miss_')+label)
