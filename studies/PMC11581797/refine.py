"""Refine the saved adjusted-only attempts by paired swaps under the same bands."""
import sys, csv
from pathlib import Path
import numpy as np
folder = Path(__file__).resolve().parent
sys.path.insert(0,str(folder.parents[1]/'batch'))
from search import Model
m=Model(folder)
for seed in [84,87,85,86,83,88]:
    initial=np.zeros(2*m.g,dtype=int)
    with (folder/f'candidate_{seed}.csv').open() as f:
        for r in csv.DictReader(f):
            ix=sum(step*levels.index(r[name]) for name,levels,step in zip(m.keys,m.levels,m.strides))
            initial[ix]=int(r['cases'])
            initial[ix+m.g]=int(r['controls'])
    m.initial=lambda rng: initial.copy()
    err,c,logs=m.search(np.random.default_rng(seed),steps=30)
    print(seed,err,flush=True)
    if not np.array_equal(c,initial):
        m.save(c,f'refined_{seed}')
    if err<=1:break
