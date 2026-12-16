"""Refine the smallest saved upper-end miss while preserving the pair overlap."""
from extremes import *
def load(name,idx):
    tmp=[]
    for r in read(name+'.csv'):
        j=sum(s*next(i for i,v in enumerate(g) if v['level']==r[k]) for s,g,k in zip(stride,groups,keys))
        tmp.append((j,int(r['cases']),int(r['controls'])))
    arr=np.array(tmp)
    return np.argsort(idx)[np.r_[np.repeat(arr[:,0],arr[:,1]),np.repeat(arr[:,0],arr[:,2])]]

if __name__=='__main__':
    ix=next(j for j,r in enumerate(terms) if r['variable']=='intention')
    logs=[]
    best=np.inf
    for seed in range(601,615):
        rng=np.random.default_rng(seed)
        eng,idx=fixed_engine(58,0)
        x=load('upper_miss',idx)
        z=np.zeros(len(events))
        for power,bias in [(.6,rng.uniform(.003,.012)),(.8,.002),(.93,0.),(1.,0.)]:
            eng.target=target.copy()
            eng.target[1,ix]*=np.exp(bias)
            eng.target[2,ix]*=np.exp(-bias)
            eng.tol=tol.copy()
            eng.tol[:,ix]*=.36 if bias>0 else .85
            x,z,th=eng.optimize(x,z,rng,power,120,15000,True)
            if match(th): break
        e=abs(np.exp(th)-target)
        err=np.max(e/tol)
        print(seed,err,(e>tol).sum(),flush=True)
        logs.append(dict(seed=seed,max_wider_units=err,failed_wider=int((e>tol).sum())))
        if err<best:
            best=err
            save(idx[x],'polished')
        if err<=1: break
    write(here,'polished_runs',logs,list(logs[0]))
