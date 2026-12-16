from extremes import *
if __name__=='__main__':
    logs=[]
    attained=set()
    best=np.inf
    for seed in range(401,451):
        a=57-(seed-401)%5
        if a in attained: continue
        rng=np.random.default_rng(seed)
        b=0
        eng,idx=fixed_engine(a,b)
        x=eng.initial(rng)
        z=np.zeros(len(events))
        shift=rng.uniform(.014,.040)
        for stage,bias in [((.1,165,4800,False),shift),((.27,85,5500,True),shift*.65),
                           ((.52,75,6300,True),shift*.25),((.8,55,6900,True),0),((1.,60,7800,True),0)]:
            eng.target=target*np.exp(np.array([0,bias,-bias]))[:,None]
            x,z,th=eng.optimize(x,z,rng,*stage)
            if match(th): break
        e=abs(np.exp(th)-target)
        err=np.max(e/tol)
        print(seed,a,b,err,(e>tol).sum(),flush=True)
        logs.append(dict(seed=seed,events_overlap=a,nonevents_overlap=b,max_wider_units=err,failed_wider=int((e>tol).sum())))
        if err<best:
            best=err
            save(idx[x],'large_best')
        if err<=1:
            attained.add(a)
            save(idx[x],f'large_{a}')
    write(here,'large_runs',logs,list(logs[0]))
