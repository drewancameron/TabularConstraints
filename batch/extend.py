"""Secondary searches targeting the outer limits of specified overlaps."""
from search import Model,ROOT
from range import QUESTIONS
import numpy as np
from concurrent.futures import ProcessPoolExecutor
JOBS=[('PMC10820830',22,201),('PMC10820830',98,221),('PMC10927344',0,241),
      ('PMC11069254',25,261),('PMC11069254',62,281),('PMC11069254',62,301),('PMC11069254',34,321),('PMC11069254',56,341)]
def run(job):
    pid,size,start=job
    group,k,a,l,b=QUESTIONS[pid][0]
    m=Model(ROOT/'studies'/pid)
    j,h=m.keys.index(k),m.keys.index(l)
    m.fix_pair(int(group=='controls'),j,h,m.levels[j].index(a),m.levels[h].index(b),size)
    best=float('inf')
    for seed in range(start,start+12):
        err,c,logs=m.search(np.random.default_rng(seed))
        best=min(err,best)
        if err<=1:
            m.save(c,f'fit_{seed}')
            break
    if best>1:
        print('No hit',pid,size,best,flush=True)
    else:
        print('Found',pid,size,seed,best,flush=True)
if __name__=='__main__':
    with ProcessPoolExecutor(3) as p:
        list(p.map(run,JOBS))
