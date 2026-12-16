"""Separate attempt to get closer to the printed precision from wider witnesses."""
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from search import Model,ROOT
import csv
def run(pid):
    m=Model(ROOT/'studies'/pid)
    results=[]
    for name in sorted(m.folder.glob('fit_*.csv')):
        base=np.zeros(2*m.g,dtype=int)
        with name.open() as f:
            for row in csv.DictReader(f):
                idx=sum(s*levels.index(row[v]) for s,levels,v in zip(m.strides,m.levels,m.keys))
                base[idx]=int(row['cases'])
                base[idx+m.g]=int(row['controls'])
        seed=int(name.stem.split('_')[1])+500
        m.initial=lambda rng:base.copy()
        for eps in (.5,.25,.1,.0):
            m.tol=np.maximum(m.precise,eps*.02)
            err,ct,logs=m.search(np.random.default_rng(seed))
            if len(results)==0 or np.max(abs(np.exp(logs)-m.want)/m.precise) < results[-1][0]:
                results.append((np.max(abs(np.exp(logs)-m.want)/m.precise),ct,seed,eps))
            base=ct
    score,c,seed,eps=results[-1]
    m.save(c,'closest')
    print(pid,score,'printed half-units',seed,eps,flush=True)
if __name__=='__main__':
    with ProcessPoolExecutor(3) as pool:
        list(pool.map(run,['PMC10820830','PMC11069254','PMC10927344']))
