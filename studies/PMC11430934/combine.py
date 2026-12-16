from scipy.spatial import cKDTree
from refine import *

def quad(c,rng,p,nn):
    theta,b,d=m.fit(c)
    scale=(m.want/m.tol)**p
    wid=(m.tol/m.want*scale).ravel()
    target=np.log(m.want)
    def loss(r): return np.sum(np.maximum(0,np.abs(r)-.80*wid)**2+.022*r*r,axis=-1)
    a=(d*scale).reshape(m.g,-1)
    k=available(c)
    J=(a[k[:,2]%m.g]+a[k[:,3]%m.g]-a[k[:,0]%m.g]-a[k[:,1]%m.g])
    norm=np.sum(J**2,axis=1)
    sel=np.argsort(norm)
    r=((target-theta)*scale).ravel()
    sel=np.r_[sel[:nn],rng.choice(sel[nn:],nn//4,replace=False)]
    k,J,norm=k[sel],J[sel],norm[sel]
    k=np.vstack([k,np.zeros(4,dtype=int)])
    J=np.vstack([J,np.zeros(33)])
    u,v=np.triu_indices(len(J))
    T=J[u]+J[v]
    s=np.linalg.norm(r/2-T,axis=1)
    g=np.argsort(s)[:min(len(s),32000)]
    # A small random projection of pairs prioritizes a close complement.
    err=r-T[g]
    mask=np.argsort(T.std(axis=0))[-10:]
    tree=cKDTree(T[:,mask])
    d,idx=tree.query(err[:,mask],k=35,eps=.7)
    keep=np.argsort(d.ravel())[:160000]
    i,j=keep//35,idx.ravel()[keep]
    costs=loss(err[i]-T[j])
    sel=np.argsort(costs)[:300]
    i,j=g[i[sel]],j[sel]
    best=loss(r)
    code=c
    for num,move in enumerate(k[np.column_stack([u[i],v[i],u[j],v[j]])]):
        tmp=c.copy()
        np.add.at(tmp,move,[-1,-1,1,1])
        if np.min(tmp)<0: continue
        fit=m.fit(tmp,b)
        score=loss(((target-fit[0])*scale).ravel())
        if score<best-1e-10:
            code=tmp
            best=score
    return code,float(best/loss(r))

if __name__=='__main__':
    rng=np.random.default_rng(901)
    c=load()
    best=np.inf
    for p in (.3,.6,.8,1.):
        for it in range(20):
            c,ratio=quad(c,rng,p,420)
            e=abs(np.exp(m.fit(c)[0])-m.want)/m.tol
            if e.max()<best:
                best=e.max()
                m.save(c,'combination')
            print(p,it,round(ratio,5),e.max(),(e>1).sum(),flush=True)
            if ratio==1: break
