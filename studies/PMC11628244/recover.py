"""Conditional recovery using Table 2 BMI totals, never a repair of Table 4."""
import csv
import math
from pathlib import Path
from statistics import NormalDist
from decimal import Decimal

HERE = Path(__file__).resolve().parent
z = NormalDist().inv_cdf(.975)
sizes = (21, 208, 153, 23)  # Table 2 in published order
with (HERE / 'inputs.csv').open() as f:
    data = list(csv.DictReader(f))
bmi = [r for r in data if r['variable'] == 'bmi']
assert [r['level'] for r in bmi] == ['Underweight', 'Normal weight', 'Over weight', 'Obesity']
assert [r['reference'] for r in bmi] == ['0', '0', '0', '1']
events = sum(int(r['cases']) for r in data if r['variable'] == 'income')
assert events == 260


def band(s, mode):
    digits = Decimal(s).as_tuple().exponent
    half = 0.5 * 10**digits
    return half if mode == 'printed' else max(half,min(.02,.05*float(s)))


def actual(n,a,ref,rev):
    b = n-a
    c,d = ref, sizes[-1]-ref
    ratio = (a*d) / (b*c)
    if rev:
        ratio = 1.0/ratio
    se = math.sqrt(1/a + 1/b + 1/c + 1/d)
    return ratio, ratio*math.exp(-z*se), ratio*math.exp(z*se)


def options(mode,rev):
    # Precalculate componentwise normalized deviations, then enumerate all
    # four-category splits whose event counts sum to the common total.
    best = float('inf')
    hits = []
    searched = 0
    for ref in range(1,sizes[-1]):
        scores = []
        for n,r in zip(sizes[:-1],bmi[:-1]):
            values = [r[k] for k in ('cor','cl','cu')]
            scores.append([None] + [max(abs(x-float(s))/band(s,mode) for x,s in zip(actual(n,a,ref,rev),values)) for a in range(1,n)])
        for under in range(1,sizes[0]):
            left = events-under-ref
            for normal in range(max(1,left-sizes[2]+1), min(left,sizes[1])):
                over = left-normal
                searched += 1
                gap = max(scores[0][under],scores[1][normal],scores[2][over])
                split = (under,normal,over,ref)
                if gap < best:
                    best, closest = gap,split
                if gap <= 1+1e-10:
                    hits.append(split)
    return searched, hits, best, closest


with (HERE / 'recovery.csv').open('w',newline='') as out:
    w = csv.writer(out)
    w.writerow(['event','band','positive_splits','hits','min_max_normalized_gap','allocation_type',
                'under_nonadherent','normal_nonadherent','over_nonadherent','obese_nonadherent',
                'under_or','under_lower','under_upper','normal_or','normal_lower','normal_upper',
                'over_or','over_lower','over_upper'])
    for rev in (False,True):
        for mode in ('printed','wider'):
            count, hits, best, closest = options(mode,rev)
            for split in (hits or [closest]):
                estimates = [v for n,a in zip(sizes[:-1],split[:-1]) for v in actual(n,a,split[-1],rev)]
                w.writerow(['adherence' if rev else 'nonadherence',mode,count,len(hits),best,
                            'match' if hits else 'closest miss',*split,*estimates])
