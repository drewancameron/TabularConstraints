"""Additional starts bias early steps toward narrower intervals. Test unchanged bands."""
from conditional import *
if __name__=='__main__':
    best=np.inf
    logs=[]
    for seed in range(221,255):
        rng=np.random.default_rng(seed)
        x=engine.initial(rng)
        b=np.zeros(len(events))
        shift=rng.uniform(.004,.028)
        for stage,bias in [((.1,165,4800,False),shift),((.27,85,5500,True),shift*.65),
                           ((.52,75,6300,True),shift*.25),((.8,55,6900,True),0),((1.,60,7800,True),0)]:
            engine.target=target*np.exp(np.array([0,bias,-bias]))[:,None]
            x,b,th=engine.optimize(x,b,rng,*stage)
            if match(th): break
        e=abs(np.exp(th)-target)
        err=np.max(e/tol)
        print(seed,err,(e>tol).sum(),flush=True)
        logs.append(dict(seed=seed,max_wider_units=err,failed_wider=int((e>tol).sum())))
        if err<best:
            best=err
            save(x,'focused_best')
        if err<=1: break
    write(here,'focused_runs',logs,list(logs[0]))
