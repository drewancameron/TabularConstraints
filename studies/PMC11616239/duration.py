"""Enumerate a relaxed check allowing the six Table 4 duration cells to vary."""
from pathlib import Path
import csv
from math import sqrt, exp
from statistics import NormalDist

root = Path(__file__).resolve().parent
with (root/'inputs.csv').open() as f:
    rows = [r for r in csv.DictReader(f) if r['variable']=='duration']
with (root/'linked.csv').open() as f:
    sizes = [int(r['expected_total']) for r in csv.DictReader(f) if r['variable']=='duration']
assert [r['level'] for r in rows] == ['lt6','mo6_12','gt12']
assert sizes == [82,179,133]
wanted = [float(r[k]) for r in rows[:2] for k in ('cor','cl','cu')]
z = NormalDist().inv_cdf(.975)


def crude(a,b,c,d):
    odds = a*d/(b*c)
    factor = exp(z*sqrt(1/a+1/b+1/c+1/d))
    return [odds,odds/factor,odds*factor]


tested = zero = 0
with (root/'duration.csv').open('w', newline='') as out:
    w = csv.writer(out)
    w.writerow(['yes_lt6','yes_6_12','yes_gt12','no_lt6','no_6_12','no_gt12',
                'cor_lt6','cl_lt6','cu_lt6','cor_6_12','cl_6_12','cu_6_12','printed','wider'])
    for a in range(sizes[0]+1):
        for b in range(sizes[1]+1):
            c = 169-a-b
            if not 0 <= c <= sizes[2]:
                continue
            d,e,f = [n-k for n,k in zip(sizes,[a,b,c])]
            tested += 1
            if not min(a,b,c,d,e,f):
                # No finite positive unpenalized MLE for every contrast.
                zero += 1
                continue
            actual = crude(a,d,c,f)+crude(b,e,c,f)
            diff = [abs(x-y) for x,y in zip(actual,wanted)]
            printed = max(diff)<=.0005+1e-12
            wider = all(t<=max(.0005,min(.02,.05*y))+1e-12 for t,y in zip(diff,wanted))
            if wider: w.writerow([a,b,c,d,e,f,*actual,printed,wider])
print(tested,'possible integer splits including',zero,'with a zero cell')
