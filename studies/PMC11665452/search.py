"""Sensitivity search for the Table 5 margins alone. Python 3.10+, NumPy."""
import csv
from pathlib import Path
from statistics import NormalDist

import numpy as np

HERE = Path(__file__).resolve().parent
with (HERE / 'inputs.csv').open() as file:
    rows = list(csv.DictReader(file))
variables = list(dict.fromkeys(r['variable'] for r in rows))
cats = [[r for r in rows if r['variable'] == v] for v in variables]
assert all(group[0]['reference'] == '1' for group in cats)
sizes = np.array([len(group) for group in cats])
strides = np.cumprod(np.r_[1, sizes[:-1]])
nprof = int(np.prod(sizes))
profiles = np.arange(nprof)[:, None] // strides % sizes
X = np.column_stack([np.ones(nprof)] + [np.eye(n)[profiles[:, j], 1:] for j, n in enumerate(sizes)])
counts_by_group = [[np.array([int(r[g]) for r in group]) for group in cats] for g in ('cases', 'controls')]
n1, n0 = [sum(v[0]) for v in counts_by_group]
pairs = np.column_stack(np.triu_indices(n1+n0, 1))
pairs = pairs[(pairs[:, 0] < n1) == (pairs[:, 1] < n1)]
nonrefs = [r for r in rows if r['reference'] == '0']
target = np.array([[float(r[k]) for k in ('aor', 'al', 'au')] for r in nonrefs])
Z = NormalDist().inv_cdf(.975)
goal = np.r_[np.log(target[:, 0]), np.log(target[:, 2]/target[:, 1]) / (2*Z)]
scale = np.r_[np.ones(len(nonrefs)), np.full(len(nonrefs), 6.)]
wide = np.maximum(.0005, np.minimum(.02, .05*target))
sufficient = np.r_[n1, [int(r['cases']) for r in nonrefs]]


def fit(ids, base):
    """Newton fit from the profile totals and fixed event-by-level margins."""
    x = X[ids]
    b = base.copy()
    for _ in range(30):
        p = 1 / (1 + np.exp(-(x @ b)))
        w = p * (1 - p)
        cov = np.linalg.inv(x.T @ (w[:, None]*x))
        step = cov @ (sufficient - x.T @ p)
        if np.max(abs(step)) < 1e-10:
            break
        b += step / max(1., np.max(abs(step))/3)
    else:
        raise ArithmeticError('Newton fit did not converge')
    se = np.sqrt(np.diag(cov)[1:])
    residual = scale * (np.r_[b[1:], se] - goal)
    actual = np.exp(b[1:, None] + se[:, None] * np.array([0., -Z, Z]))
    return residual, b, cov, se, actual


def influence(ids, b, cov, se):
    """Derivative of the log ORs and SEs for fixed event sufficient statistics."""
    p = 1/(1+np.exp(-(X @ b)))
    w = p * (1-p)
    S = X @ cov
    B = -(S[:, 1:] ** 2)/(2*se)
    indirect = S @ (X[ids].T @ (B[ids] * (w[ids]*(1-2*p[ids]))[:, None]))
    return np.column_stack([-S[:, 1:]*p[:, None], B*w[:, None]-indirect*p[:, None]])*scale


def search(seed, steps):
    rng = np.random.default_rng(seed)
    ids = np.concatenate([np.column_stack([rng.permutation(np.repeat(np.arange(len(a)), a))
                                           for a in g]) @ strides for g in counts_by_group])
    resid, b, cov, se, actual = fit(ids, np.zeros(X.shape[1]))
    best = resid @ resid, ids.copy(), actual, 0
    for iteration in range(1, steps + 1):
        # Each proposal exchanges a nonempty subset of labels within an outcome.
        i, j = pairs[rng.integers(len(pairs), size=18000)].T
        mask = rng.integers(1, 1 << (len(cats) - 1), size=len(i))
        # Use one-label swaps frequently, including the last label.
        mask[:12000] = 1 << rng.integers(len(cats), size=12000)
        swap = (mask[:, None] >> np.arange(len(cats))) & 1
        delta = ((profiles[ids[j]] - profiles[ids[i]]) * swap) @ strides
        use = (delta != 0) & (ids[i]+delta != ids[j])
        i, j, delta = i[use], j[use], delta[use]
        D = influence(ids, b, cov, se)
        approx = resid + D[ids[i]+delta] + D[ids[j]-delta] - D[ids[i]] - D[ids[j]]
        loss = np.einsum('ij,ij->i', approx, approx)
        for u in np.argsort(loss)[:12]:
            trial = ids.copy()
            trial[i[u]] += delta[u]
            trial[j[u]] -= delta[u]
            try:
                new = fit(trial, b)
            except (ArithmeticError, np.linalg.LinAlgError):
                continue
            if new[0] @ new[0] < resid @ resid:
                ids = trial
                resid, b, cov, se, actual = new
                if resid @ resid < best[0]:
                    best = resid @ resid, ids.copy(), actual, iteration
                break
        else:
            # Perturb at a local minimum, retaining the best state seen.
            ids = best[1].copy()
            for _ in range(rng.integers(1, 4)):
                a, c = pairs[rng.integers(len(pairs))]
                v = rng.integers(len(cats))
                d = (profiles[ids[c], v]-profiles[ids[a], v])*strides[v]
                ids[a] += d
                ids[c] -= d
            resid, b, cov, se, actual = fit(ids, np.zeros(X.shape[1]))
    return best


def run(seeds, steps):
    results = []
    with (HERE/'starts.csv').open('w', newline='') as out:
        w = csv.writer(out)
        w.writerow(['seed', 'steps', 'best_step', 'loss', 'max_abs_OR_scale_gap', 'printed_components', 'wider_components'])
        for seed in seeds:
            best = search(seed, steps)
            results.append(best)
            err = np.abs(best[2] - target)
            stat = [seed, steps, best[3], best[0], np.max(err), (err <= .0005).sum(), (err <= wide).sum()]
            print(*stat, flush=True)
            w.writerow(stat)
    _, ids, actual, _ = min(results, key=lambda r: r[0])
    grouped = np.column_stack([np.bincount(a, minlength=nprof) for a in [ids[:n1], ids[n1:]]])
    with (HERE/'trial.csv').open('w', newline='') as out:
        w = csv.writer(out)
        w.writerow(variables + ['cases', 'controls'])
        for j in np.flatnonzero(grouped.sum(axis=1)):
            w.writerow([group[profiles[j, k]]['level'] for k, group in enumerate(cats)] + list(grouped[j]))
    np.savetxt(HERE / 'trial_fit.csv', actual, delimiter=',', comments='', header='estimate,lower,upper')


if __name__ == '__main__':
    run(range(9041, 9047), 600)
