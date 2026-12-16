"""Enumerate attainable intersections by reallocating cases in each saved pool."""
from search import *
from scipy.optimize import Bounds, LinearConstraint, milp

# Among relapsed children, age under 24 months and diarrhea.
pools = ['conditional_fit', 'conditional_zero']
both = (grid[:,0]==0)&(grid[:,2]==0)
lo,hi = 0,34

def run():
    found = {}
    for name in pools:
        if not (root/(name+".csv")).exists(): continue
        with (root/(name+'.csv')).open() as f:
            d = list(csv.DictReader(f))
        ix = np.array([sum(stride[i]*[r['level'] for r in groups[i]].index(row[k])
                          for i,k in enumerate(keys)) for row in d])
        n = np.array([int(r['cases'])+int(r['controls']) for r in d])
        A = np.vstack([X[ix].T,both[ix]])
        for k in range(lo,hi+1):
            if k in found: continue
            constraints = LinearConstraint(A,np.r_[Y,k],np.r_[Y,k])
            fit = milp(np.zeros(len(ix)),integrality=1,bounds=Bounds(0,n),constraints=constraints)
            if fit.status==2: continue
            if not fit.success: raise RuntimeError(fit.message)
            y = np.rint(fit.x).astype(int)
            assert np.array_equal(A@y,np.r_[Y,k]) and np.all((0<=y)&(y<=n))
            found[k] = name,' '.join(map(str,y))
    print("Attained",sorted(found))
    with (root/'overlap.csv').open('w',newline='') as f:
        w = csv.writer(f)
        w.writerow(['intersection','pool','cases_in_pool_row_order'])
        w.writerows([k,*found[k]] for k in sorted(found))

if __name__=='__main__':
    run()
