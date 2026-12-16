from pathlib import Path
import sys,csv
import numpy as np
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parent))
from seek import m,engine,counts,here
def read(filename):
    c=np.zeros(m.g*2,dtype=int)
    for row in csv.DictReader(open(here/filename)):
        idx=sum(s*l.index(row[k]) for s,l,k in zip(m.strides,m.levels,m.keys))
        c[idx],c[idx+m.g]=int(row['cases']),int(row['controls'])
    return np.repeat(np.arange(len(c))%m.g,c)

if __name__=='__main__':
    m.folder=D
    engine.tol=engine.tol.copy()
    engine.tol[1:]=1.e8
    engine.matches=lambda t: (np.abs(np.exp(t[0])-m.want[:,0])<=m.tol[:,0]).all()
    best=np.inf
    with (D/'attempts.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['seed','max_point_wider_units','n_failed_limits','max_limit_wider_units'])
        for seed in range(313,353):
            rng=np.random.default_rng(seed)
            start=['restarted.csv','combination.csv','closest.csv','refined.csv']
            x=read(start[seed-313]) if seed<317 else engine.initial(rng)
            b=np.zeros(len(m.events))
            for args in [(.2,95,4300,False),(.55,65,4700,True),(1.,65,6000,True)]:
                x,b,t=engine.optimize(x,b,rng,*args)
                if engine.matches(t):break
            error=abs(np.exp(t.T)-m.want)/m.tol
            row=[seed,error[:,0].max(),np.sum(error[:,1:]>1),error[:,1:].max()]
            w.writerow(row)
            f.flush()
            if row[1]<best:
                best=row[1]
                print(*row,flush=True)
                m.save(counts(x),'example')
            if row[1]<1:break
