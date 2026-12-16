"""Enumerate the two recent-CD4 crude contrasts using only coarser counts."""
from pathlib import Path
from statistics import NormalDist
from math import sqrt, exp
import csv

root = Path(__file__).resolve().parent
with (root/'inputs.csv').open() as f:
    rows = [r for r in csv.DictReader(f) if r['variable']=='recent_cd4']
with (root/'linked.csv').open() as f:
    sizes = [int(r['expected_total']) for r in csv.DictReader(f) if r['variable']=='recent_cd4']
assert [r['level'] for r in rows] == ['lt200','cd4_200_499','ge500']
assert sizes == [67,194,159]
target = [float(r[k]) for r in rows[:2] for k in ('cor','cl','cu')]
z = NormalDist().inv_cdf(.975)


def crude(a,b,c,d):
    odds = a*d/(b*c)
    factor = exp(z*sqrt(1/a+1/b+1/c+1/d))
    return [odds,odds/factor,odds*factor]


tested = zero = 0
results = []
for a in range(sizes[0]+1):
    for b in range(sizes[1]+1):
        c = 220-a-b
        if not 0 <= c <= sizes[2]: continue
        d,e,f = [n-k for n,k in zip(sizes,[a,b,c])]
        tested += 1
        if not min(a,b,c,d,e,f):
            zero += 1
            continue
        actual = crude(a,d,c,f)+crude(b,e,c,f)
        diff = [abs(x-y) for x,y in zip(actual,target)]
        # All six numbers have two places and exceed 0.40.
        score = max(diff)
        results.append([score,a,b,c,d,e,f,*actual,score<=.005,score<=.02])
results.sort()
with (root/'cd4.csv').open('w',newline='') as out:
    w = csv.writer(out)
    w.writerow(['max_abs_error','yes_low','yes_middle','yes_high','no_low','no_middle','no_high',
                'cor_low','cl_low','cu_low','cor_middle','cl_middle','cu_middle','printed','wider'])
    w.writerows(r for r in results if r[0] <= max(.02,results[0][0])+1e-12)
print(tested,'possible integer splits including',zero,'with a zero cell')
print('Best maximum error',results[0][0])
