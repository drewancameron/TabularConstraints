"""Seed additional searches by reassigning outcomes in a feasible pool."""
from overlap import *

initial=list(csv.DictReader((root/'conditional_fit.csv').open()))
ix = np.array([sum(stride[i]*[r['level'] for r in groups[i]].index(row[k])
                for i,k in enumerate(keys)) for row in initial])
n = np.array([int(r['cases'])+int(r['controls']) for r in initial])
cases = list(csv.DictReader((root/'overlap.csv').open()))
def find_zero(x,seed):
    design = X[x].T
    bounds = Bounds(0,(~both[x]).astype(int))
    fit = milp(np.zeros(len(x)),integrality=1,bounds=bounds,
               constraints=LinearConstraint(design,Y,Y))
    if not fit.success: return False
    y = np.rint(fit.x).astype(int)
    assert np.array_equal(design@y,Y) and not y[both[x]].any()
    save(np.r_[x[y==1],x[y==0]],'conditional_zero')
    return True

def regenerate(seed=117):
    rng=np.random.default_rng(seed)
    # One permitted reallocation followed by a perturbation and local search.
    q = rng.integers(1,35)
    y = np.fromstring(next(row['cases_in_pool_row_order'] for row in cases
                         if int(row['intersection'])==q and row['pool']=='conditional_fit'),dtype=int,sep=' ')
    x = np.r_[np.repeat(ix,y),np.repeat(ix,n-y)]
    for _ in range(rng.integers(3,14)):
        i = rng.integers(len(x))
        j = rng.integers(0,Y[0]) if i<Y[0] else rng.integers(Y[0],len(x))
        k = rng.integers(len(keys))
        delta = (grid[x[j],k]-grid[x[i],k])*stride[k]
        x[i]+=delta
        x[j]-=delta
    b = np.zeros(len(Y))
    for stage in ((.5,80,5000,True),(.85,60,8000,True),(1,100,8000,True)):
        x,b,theta = model.optimize(x,b,rng,*stage)
        err=abs(np.exp(theta)-target)/tol
        if err.max()<=1: break
    print(seed,err.max(),flush=True)
    if err.max()<=1 and find_zero(x,seed):
        print('zero',seed)
        return
    raise RuntimeError("Did not reproduce the zero overlap")

if __name__=='__main__':
    regenerate()
