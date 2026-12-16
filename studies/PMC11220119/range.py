"""Vary outcome splits within fixed predictor profile totals and case margins."""
import csv
from pathlib import Path
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
import sys

pid = sys.argv[1]
d = Path(__file__).resolve().parents[1] / pid
if pid=='PMC11220119':
    seed = 83
    pair = {'route':'Others','history':'Unknown'}
    group = 'cases'
elif pid=='PMC11682220':
    seed = 85
    pair = {'sex':'Female','alcohol':'Yes'}
    group = 'controls'
else:
    raise ValueError(pid)
with (d / 'inputs.csv').open() as f:
    rows=list(csv.DictReader(f))
with (d / f'candidate_{seed}.csv').open() as f:
    profiles=list(csv.DictReader(f))
n = np.array([int(r['cases'])+int(r['controls']) for r in profiles])
A = np.array([[p[r['variable']]==r['level'] for p in profiles] for r in rows], dtype=int)
b = np.array([int(r[group]) for r in rows])
mask = np.array([all(p[v]==level for v,level in pair.items()) for p in profiles],dtype=int)
u,v = [int(r[group]) for r in rows if pair.get(r['variable'])==r['level']]
N = sum(int(p[group]) for p in profiles)
A = np.vstack([A,mask])
sol = {}
for k in range(max(0,u+v-N),min(u,v)+1):
    target = np.r_[b,k]
    result = milp(np.zeros(len(n)),integrality=1,bounds=Bounds(0,n),
                  constraints=LinearConstraint(A,target,target),options={'time_limit':10})
    if result.x is None:
        print('unresolved for this profile total',k,result.message)
        continue
    z = np.rint(result.x).astype(int)
    assert np.array_equal(A@z,target) and np.all((z>=0)&(z<=n))
    sol[k]=z
print(pid,seed,group,pair,list(sol))
# Same profile order as the referenced candidate. Save case counts in each column.
with (d/'splits.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['profile']+[f'k{k}' for k in sol])
    for i in range(len(n)):
        w.writerow([i+1]+[z[i] if group=='cases' else n[i]-z[i] for z in sol.values()])
