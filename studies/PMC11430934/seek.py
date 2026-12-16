"""Try to reconstruct the 11 adjusted ORs and limits on all 226 respondents."""
import csv
import sys
from pathlib import Path
import numpy as np

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parents[1] / 'batch'))
from search import Model
from swapfit import SwapFit

m = Model(here)
tol = m.tol.T
tgt = m.want.T
match = lambda theta: np.all(abs(np.exp(theta) - tgt) <= tol)
groups = [[dict(cases=a, controls=b) for a,b in table.T] for table in m.margin]
engine = SwapFit(groups, np.array(m.strides), lambda ids: m.X[ids], m.events, tgt, tol, match)

def counts(profile):
    return np.concatenate([np.bincount(g, minlength=m.g) for g in (profile[:188], profile[188:])])

if __name__ == '__main__':
    best=np.inf
    with (here/'runs.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['seed','max_wider_units','failed_wider_components','norm_wider_units'])
        for seed in range(1,21):
            rng=np.random.default_rng(seed)
            x = engine.initial(rng)
            b = np.zeros(len(m.events))
            for stage in ((.1,150,4000,False),(.35,90,5000,True),(.7,80,6000,True),(1.,80,7000,True)):
                x,b,th = engine.optimize(x,b,rng,*stage)
                if match(th): break
            e=abs(np.exp(th)-tgt)/tol
            row=[seed,e.max(),int((e>1).sum()),np.linalg.norm(e)]
            print(*row,flush=True)
            w.writerow(row)
            f.flush()
            if e.max()<best:
                best=e.max()
                m.save(counts(x),'closest')
            if match(th):
                m.save(counts(x),f'fit_{seed}')
