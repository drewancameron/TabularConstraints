"""Remove one internally conflicting component at a time, retaining every other target."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'batch'))
from search import Model
folder=Path(__file__).resolve().parent

for index,component in enumerate(('upper','lower','point')):
    m=Model(folder)
    row=2
    assert np.array_equal(m.want[row],[1.32,.66,3.08])
    x,l,h=m.want[row]
    # Use the centre implied by Wald symmetry for search only. The discarded
    # value is left unconstrained in the independent verification.
    col=2-index
    m.want[row,col]=[np.sqrt(l*h),x*x/h,x*x/l][col]
    m.tol[row,col]=.40*m.want[row,col]
    best=np.inf
    for seed in range(111,117):
        err,c,logs=m.search(np.random.default_rng(seed))
        print(component,seed,err,flush=True)
        if err<best:
            m.save(c,'conditional_'+component)
            best=err
        if err<=1:
            break
