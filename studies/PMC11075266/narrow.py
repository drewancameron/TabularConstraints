"""At the upper bound, move the search center of the intention limits inward."""
from extremes import *
if __name__=='__main__':
    logs=[]
    best=np.inf
    ix=next(j for j,r in enumerate(terms) if r['variable']=='intention')
    for seed in range(501,532):
        rng=np.random.default_rng(seed)
        eng,idx=fixed_engine(58,0)
        x=eng.initial(rng)
        z=np.zeros(len(events))
        shift=rng.uniform(.015,.03)
        focus=rng.uniform(.025,.085)
        for stage,bias in [((.1,170,5000,False),1),((.25,110,5500,True),.65),
                           ((.48,85,6000,True),.25),((.66,76,6500,True),.12),
                           ((.82,55,7400,True),0),((1.,60,7500,True),0)]:
            w=shift*np.ones(len(terms))
            w[ix]+=focus
            eng.target=target*np.exp(np.array([0,1,-1])[:,None]*bias*w)
            x,z,th=eng.optimize(x,z,rng,*stage)
            if match(th): break
        e=abs(np.exp(th)-target)
        err=np.max(e/tol)
        print(seed,err,(e>tol).sum(),flush=True)
        logs.append(dict(seed=seed,max_wider_units=err,failed_wider=int((e>tol).sum())))
        if err<best:
            best=err
            save(idx[x],'narrow_best')
        if err<=1: break
    write(here,'narrow_runs',logs,list(logs[0]))
