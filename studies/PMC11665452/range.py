"""Find distinct Table 5-only splits for a single unreported count."""
import csv
from pathlib import Path
import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

here = Path(__file__).resolve().parent
with (here/'refined.csv').open() as f:
    profiles = list(csv.DictReader(f))
with (here/'inputs.csv').open() as f:
    rows = list(csv.DictReader(f))

# Controls have poor hygiene practice. Allocate controls among the fixed
# pooled profile totals. The implied cases then preserve the complementary
# case margins, which are independently checked in R.
sizes = np.array([int(p['cases'])+int(p['controls']) for p in profiles])
X = np.array([[int(p[r['variable']] == r['level']) for p in profiles] for r in rows])
target = np.array([int(r['controls']) for r in rows])
assert np.array_equal(X @ sizes, target + np.array([int(r['cases']) for r in rows]))
male = next(int(r['controls']) for r in rows if r['variable']=='sex' and r['level']=='Male')
good = next(int(r['controls']) for r in rows if r['variable']=='knowledge' and r['level']=='Good')
total = sum(int(p['controls']) for p in profiles)
indicator = np.array([int(p['sex']=='Male' and p['knowledge']=='Good') for p in profiles])
A = np.vstack([X, indicator])
with (here/'splits.csv').open('w', newline='') as out:
    w = csv.writer(out)
    w.writerow(['male_good_knowledge_in_controls', *profiles[0].keys()])
    for k in range(max(0,male+good-total), min(male,good)+1):
        b = np.r_[target,k]
        result = milp(np.zeros(len(profiles)), integrality=1, bounds=Bounds(0,sizes),
                      constraints=LinearConstraint(A,b,b))
        if not result.success:
            raise RuntimeError('No split found for '+str(k)+', unresolved')
        c = np.rint(result.x).astype(int)
        assert np.all((c>=0) & (c<=sizes)) and np.array_equal(A @ c,b)
        for p,t,y in zip(profiles,sizes,c):
            w.writerow([k,*dict(p,cases=t-y,controls=y).values()])
