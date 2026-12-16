"""Reassign events within fixed pooled predictor profiles. NumPy and SciPy."""
from pathlib import Path
from conditional import rows as recovered
import csv
import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

root = Path(__file__).resolve().parent


def read(filename):
    with (root/filename).open() as f:
        return list(csv.DictReader(f))


def enumerate_intersections(seed, writer):
    # Only the pooled predictor profile counts are fixed to the found example.
    subjects = read(f'conditional_{seed}.csv')
    margins = recovered
    pooled = np.array([int(r['cases'])+int(r['controls']) for r in subjects])
    membership = np.array([[r[m['variable']]==m['level'] for r in subjects] for m in margins],dtype=int)
    cases = np.array([int(r['cases']) for r in margins])
    controls = np.array([int(r['controls']) for r in margins])
    assert np.array_equal(membership@pooled,cases+controls)
    pair = np.array([r['employment']=='unemployed' and r['prior_depression']=='yes' for r in subjects],dtype=int)
    total = pair@pooled
    # At most 9 controls and 23 cases report prior depression.
    prior = next(m for m in margins if m['variable']=='prior_depression' and m['level']=='yes')
    lo,hi = max(0,total-int(prior['controls'])),min(total,int(prior['cases']))
    A = np.vstack([membership,pair])
    for k in range(lo,hi+1):
        b = np.r_[cases,k]
        opt = milp(c=np.zeros(len(subjects)), integrality=1, bounds=Bounds(0,pooled),
                   constraints=LinearConstraint(A,b,b))
        if opt.status == 2:
            writer.writerow([seed,total,lo,hi,k,'infeasible',''])
            continue
        if not opt.success:
            raise RuntimeError(opt.message)
        x = np.rint(opt.x).astype(int)
        assert np.array_equal(A@x,b) and np.all((x>=0)&(x<=pooled))
        writer.writerow([seed,total,lo,hi,k,'attained',' '.join(map(str,x))])


if __name__ == '__main__':
    with (root/'intersections.csv').open('w', newline='') as f:
        out=csv.writer(f)
        out.writerow(['seed','pooled_count','lower','upper','cases_in_pair','result',
                      'cases_in_conditional_row_order'])
        for seed in (3,6):
            enumerate_intersections(seed,out)
