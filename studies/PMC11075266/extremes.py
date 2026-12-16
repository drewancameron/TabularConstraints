"""Exchange intention and prior history as a pair to fix the event overlap."""
from conditional import *

def fixed_engine(a,b):
    # Joint category codes are 00,01,10,11 where 0 denotes the Yes level.
    pair=[dict(cases=i,controls=j) for i,j in
          zip((a,58-a,64-a,a-13),(b,70-b,44-b,106+b))]
    idx=[i for i,k in enumerate(keys) if k not in ('intention','previous')]
    gp=[groups[i] for i in idx]+[pair]
    step=np.array([np.prod([len(g) for g in gp[i+1:]],dtype=int) for i in range(len(gp))])
    ids=np.arange(n)
    mapping=(ids[:,None]//step[:-1]%sizes[idx])@stride[idx]+(ids%4//2)*stride[keys.index('intention')]+(ids%2)*stride[keys.index('previous')]
    return SwapFit(gp,step,lambda i:X[mapping[i]],events,target,tol,match),mapping

if __name__=='__main__':
    logs=[]
    attained=set()
    best=np.inf
    upper=np.inf
    for seed in range(301,347):
        low=seed%2==1
        a=13 if low else 58
        if a in attained: continue
        rng=np.random.default_rng(seed)
        b=int(rng.integers(32,43) if low else rng.integers(0,4))
        eng,idx=fixed_engine(a,b)
        x=eng.initial(rng)
        z=np.zeros(len(events))
        shift=rng.uniform(.014,.031)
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
            save(idx[x],'extreme_best')
        if a==58 and err<upper:
            upper=err
            save(idx[x],'upper_miss')
        if err<=1:
            attained.add(a)
            save(idx[x],f'extreme_{a}')
    write(here,'extremes',logs,list(logs[0]))
