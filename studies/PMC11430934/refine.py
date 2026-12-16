"""Second-stage local search with wider neighborhoods."""
from seek import *
def load():
    c=np.zeros(m.g*2,dtype=int)
    for row in csv.DictReader(open(here/'closest.csv')):
        idx=sum(s*l.index(row[k]) for s,l,k in zip(m.strides,m.levels,m.keys))
        c[idx],c[idx+m.g]=int(row['cases']),int(row['controls'])
    return c

def available(c):
    cols=np.flatnonzero(c>0)
    i,j=np.triu_indices(len(cols),1)
    i,j=cols[i],cols[j]
    s=(i//m.g==j//m.g)
    i,j=i[s],j[s]
    out=[]
    for k,t in enumerate(m.strides):
        d=t*(m.grid[j%m.g,k]-m.grid[i%m.g,k])
        r=(d!=0)&(i+d!=j)
        out.append(np.stack([i[r],j[r],i[r]+d[r],j[r]-d[r]],axis=1))
    return np.vstack(out)

def update(c,rng,steps,p):
    # Use a range of powers of relative precision. Pairs and triples are
    # evaluated by the differential, followed by direct fit of the best.
    scale=(m.want/m.tol)**p
    wid=(m.tol/m.want*scale).ravel()
    target=np.log(m.want)
    theta,b,d=m.fit(c)
    def loss(r):
        return np.sum(np.maximum(0,np.abs(r)-.77*wid)**2+.016*r*r,axis=-1)
    for it in range(steps):
        a=(d*scale).reshape(m.g,-1)
        k=available(c)
        J=(a[k[:,2]%m.g]+a[k[:,3]%m.g]-a[k[:,0]%m.g]-a[k[:,1]%m.g])
        norm=np.sum(J**2,axis=1)
        sel=np.argsort(norm)
        r=((target-theta)*scale).ravel()
        # Include a small fraction of large jumps too.
        sel=np.r_[sel[:600],rng.choice(sel[600:],250,replace=False)]
        k,J,norm=k[sel],J[sel],norm[sel]
        n=len(J)
        v=r-J
        M=np.sum(v*v,axis=1)[:,None]+norm[None,:]-2*v@J.T
        def shortlist(M,size):
            ix=np.argpartition(M.ravel(),size)[:size]
            return np.unravel_index(ix,M.shape)
        i,j=shortlist(M,500)
        pairs=np.column_stack([i,j])
        scores=[(s,i[None]) for i,s in zip(k,loss(v))]
        scores.extend(zip(loss(v[i]-J[j]),k[pairs]))
        ii,jj=shortlist(M,10000)
        # Select near-residual pairs and a sample of low-cost pairs for a
        # third compensating move.
        t=np.r_[np.arange(250),rng.choice(10000,700,replace=False)]
        pairs=np.column_stack([ii[t],jj[t]])
        u=v[ii[t]]-J[jj[t]]
        M=np.sum(u*u,axis=1)[:,None]+norm[None,:]-2*u@J.T
        i,j=shortlist(M,500)
        scores.extend(zip(loss(u[i]-J[j]),k[np.column_stack([pairs[i],j])]))
        base=loss(r)
        for pred,move in sorted(scores,key=lambda t:t[0])[:45]:
            if pred>1.02*base: break
            tmp=c.copy()
            np.add.at(tmp,move,[-1,-1,1,1])
            if np.min(tmp)<0: continue
            try:
                fit=m.fit(tmp,b)
            except (ArithmeticError,np.linalg.LinAlgError):
                continue
            if loss(((target-fit[0])*scale).ravel())<base-1e-11:
                c,(theta,b,d)=tmp,fit
                break
        else:
            break
        if pred>1.02*base: break
    e=np.abs(np.exp(theta)-m.want)/m.tol
    return c,e

if __name__=='__main__':
    best=np.inf
    with (here/'refinement.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['seed','max_wider_units','failed_wider_components','norm_wider_units'])
        for seed in range(21,45):
            rng=np.random.default_rng(seed)
            if seed==21: c=load()
            else:
                x,b,theta=engine.optimize(engine.initial(rng),np.zeros(len(m.events)),rng,.1,160,4000,False)
                c=counts(x)
            for p in (.2,.35,.55,.75,1.):
                c,e=update(c,rng,45,p)
            row=[seed,e.max(),int((e>1).sum()),np.linalg.norm(e)]
            print(*row,flush=True)
            w.writerow(row)
            f.flush()
            if e.max()<best:
                best=e.max()
                m.save(c,'refined')
