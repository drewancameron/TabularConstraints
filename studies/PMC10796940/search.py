"""Within-outcome search for Table 5 AORs only. Requires NumPy and SciPy."""
import csv
from itertools import product
import numpy as np
from pathlib import Path
from scipy.special import expit
from scipy.spatial import cKDTree
from statistics import NormalDist

ROOT = Path(__file__).resolve().parent
with (ROOT / 'inputs.csv').open() as f:
    rows = list(csv.DictReader(f))
variables = list(dict.fromkeys(r['variable'] for r in rows))
levels = [[r for r in rows if r['variable'] == v] for v in variables]
grid = np.array(list(product(*(range(len(g)) for g in levels))))
n = len(grid)
# The final level of each predictor is its published comparator.
assert all(g[-1]['reference'] == '1' for g in levels)
X = np.stack([np.ones(n), *(grid[:, i] == j for i,g in enumerate(levels)
                             for j in range(len(g)-1))], axis=1).astype(float)
terms = [r for r in rows if r['reference']=='0']
Y = np.array([220] + [int(r['cases']) for r in terms])
target = np.array([[float(r[k]) for r in terms] for k in ('aor', 'al', 'au')])
tol = np.maximum(.005, np.minimum(.02, .05 * target))
z = NormalDist().inv_cdf(.975)
stride = np.array([np.prod([len(g) for g in levels[i+1:]],dtype=int)
                   for i in range(len(levels))])


def initial(rng):
    out = []
    for k in ('cases','controls'):
        people = sum(rng.permutation(np.repeat(np.arange(len(g)),
                     [int(r[k]) for r in g])) * s for g,s in zip(levels,stride))
        out.append(np.bincount(people, minlength=n))
    return np.stack(out)


def fit(counts, b):
    size = counts.sum(axis=0)
    for _ in range(30):
        p = expit(X@b)
        w = p*(1-p)
        V = np.linalg.inv(X.T @ ((size*w)[:,None]*X))
        step = V @ (Y - X.T@(size*p))
        if abs(step).max() < 3e-11:
            break
        b = b + step / max(1., abs(step).max()/2)
    else:
        raise ValueError("no convergence")
    se = np.sqrt(V.diagonal()[1:])
    theta = np.stack((b[1:], b[1:] - z*se, b[1:] + z*se))
    # Count derivatives with X'y fixed by all case margins.
    S = X @ V
    A = S[:,1:]
    db = -p[:,None]*A
    B = -A*A/(2*se)
    dse = w[:,None]*B - p[:,None]*(S @ (X.T@((size*w*(1-2*p))[:,None]*B)))
    D = np.stack((db, db-z*dse, db+z*dse),axis=1)
    return b, theta, D


def moves(counts):
    moves = []
    for g,c in enumerate(counts):
        occupied = np.flatnonzero(c)
        i,j = occupied[np.triu_indices(len(occupied),1)[0]], occupied[np.triu_indices(len(occupied),1)[1]]
        a,col = np.nonzero(grid[i] != grid[j])
        left,right = i[a],j[a]
        diff = (grid[right,col]-grid[left,col])*stride[col]
        m = np.column_stack((left,right,left+diff,right-diff))
        moves.append(m[m[:,2] != m[:,1]]+g*n)
    return np.concatenate(moves)


def change(counts, m):
    out = counts.copy()
    np.add.at(out.ravel(), m, np.array([-1,-1,1,1]))
    return out


def errors(theta):
    return abs((np.exp(theta)-target)/tol)


def descent(counts, b, rng, exponent, steps, pairs):
    # Progressively increase emphasis on the most precisely printed large ORs.
    scale = np.minimum(target / tol, 20*(target/tol/20.)**exponent)
    def loss(theta):
        r = (theta - logtarget) * scale
        outside = np.maximum(np.abs(r) - 0.72 * tol/target*scale, 0)
        return np.sum(outside**2 + 0.03*r*r)
    logtarget = np.log(target)
    b,theta,D = fit(counts,b)
    best = loss(theta)
    for _ in range(steps):
        m = moves(counts)
        idx = m % n
        J = ((D[idx[:,2]]+D[idx[:,3]]-D[idx[:,0]]-D[idx[:,1]])*scale).reshape(len(m),-1)
        r = ((logtarget-theta)*scale).ravel()
        def rank(diff):
            out = np.maximum(np.abs(diff) - (0.72 * tol/target*scale).ravel(), 0)
            return np.sum(out*out + .03*diff*diff,axis=1)
        ranks = rank(J-r)
        candidates = [(ranks[a],m[[a]]) for a in np.argsort(ranks)[:5]]
        if pairs:
            tree = cKDTree(J)
            id1 = rng.choice(len(m),min(1500,len(m)),replace=False)
            _,id2 = tree.query(r-J[id1], k=3)
            id1,id2 = id1.repeat(3),id2.ravel()
            rr = rank(J[id1]+J[id2]-r)
            candidates.extend((rr[a],m[[id1[a],id2[a]]]) for a in np.argsort(rr)[:20])
        for _,mm in sorted(candidates, key=lambda q:q[0]):
            trial = change(counts, mm)
            if trial.min()<0: continue
            try:
                b2,theta2,D2 = fit(trial,b)
            except (ValueError, np.linalg.LinAlgError): continue
            new = loss(theta2)
            if new < best - 1.e-10:
                counts,b,theta,D,best = trial,b2,theta2,D2,new
                break
        else:
            break
        if np.all(errors(theta)<=1): break
    return counts,b,theta


def save(counts, theta, name):
    with (ROOT/f'{name}.csv').open('w',newline='') as f:
        w = csv.writer(f)
        w.writerow(variables + ['cases','controls'])
        for profile,c in zip(grid,counts.T):
            if any(c): w.writerow([g[j]['level'] for g,j in zip(levels,profile)] + list(c))
    print(name,errors(theta).max(),np.round(np.exp(theta),4),flush=True)


def run(seed):
    rng = np.random.default_rng(seed)
    counts,b = initial(rng),np.zeros(X.shape[1])
    for exponent,pairs in ((0,False),(.25,True),(.55,True),(1,True)):
        counts,b,theta = descent(counts,b,rng,exponent,80,pairs)
        if np.all(errors(theta)<=1): break
    return counts,b,theta


if __name__ == '__main__':
    with (ROOT/'search_log.csv').open('w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['seed','largest_scaled_error','wider','printed','table'])
        for seed in range(1,7):
            counts,b,theta = run(seed)
            err = errors(theta)
            wide = err.max() <= 1
            strict = np.all(abs(np.exp(theta) - target)<=.005)
            name = f'candidate_{seed}' if wide else ''
            if wide:
                save(counts,theta,name)
            writer.writerow([seed, err.max(), wide, strict, name+'.csv' if wide else ''])
