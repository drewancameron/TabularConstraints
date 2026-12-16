"""Diversified restarts with gradual changes of the influence weights."""
from seek import *

if __name__=='__main__':
    best=np.inf
    with (here/'restarts.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['seed','max_wider_units','failed_wider_components','norm_wider_units'])
        for seed in range(45,181):
            rng=np.random.default_rng(seed)
            x = engine.initial(rng)
            b = np.zeros(len(m.events))
            for stage in ((rng.uniform(.01,.23),135,4500,False),(.25,75,4300,True),
                          (.5,50,4500,True),(.82,40,5000,True),(1.,40,6000,True)):
                x,b,th = engine.optimize(x,b,rng,*stage)
                if match(th): break
            e=abs(np.exp(th)-tgt)/tol
            row=[seed,e.max(),int((e>1).sum()),np.linalg.norm(e)]
            w.writerow(row)
            f.flush()
            if e.max()<best:
                print(*row,flush=True)
                best=e.max()
                m.save(counts(x),'restarted')
            if match(th):
                m.save(counts(x),f'fit_{seed}')
