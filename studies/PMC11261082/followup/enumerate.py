"""Integer feasibility checks for Table 4. Run in this directory (Python 3.10+)."""
from collections import defaultdict
import csv
from itertools import groupby
from math import ceil, exp, floor, log, sqrt
from statistics import NormalDist

Z = NormalDist().inv_cdf(.975)
N = 552
BANDS = (.005, .02)
AGE = 'Age group (years)'
PARTNER = 'Support from partner'
BIRTH = 'Birth assistant'
INLAWS = 'Support from parents-in-law'
FREQUENCIES = (68, 44, 48, 60, 43, 30, 16, 20, 20, 27, 44, 26,
               31, 12, 14, 17, 10, 6, 7, 5, 3, 1)


def save(name, header, records):
    with open(name, 'w', newline='') as out:
        writer = csv.writer(out, lineterminator='\n')
        writer.writerow(header)
        writer.writerows(records)


def inputs():
    with open('../inputs.csv', newline='') as records:
        for name, rows in groupby(csv.DictReader(records), lambda x: x['variable']):
            numerator, ref = sorted(rows, key=lambda x: x['reference'])
            assert (numerator['reference'], ref['reference']) == ('0', '1')
            a, b, c, d = (int(row[k]) for row in [numerator, ref] for k in ('cases','controls'))
            assert (a+c,b+d) == (176,376)
            yield name, (a,b,c,d), tuple(float(numerator[k]) for k in ('cor','cl','cu'))


TABLES = {name: cells for name, cells, _ in inputs()}
TARGETS = {name: triple for name, _, triple in inputs()}
assert len(TARGETS) == 21


def fit(a,b,c,d):
    odds = (a*d)/(b*c)
    m = exp(Z*sqrt(1/a + 1/b + 1/c + 1/d))
    return odds, odds/m, odds*m


def allowed(x, target, h):
    return all(abs(i-j) <= h + 1e-12 for i,j in zip(x,target))


def literal():
    for name, cells in TABLES.items():
        a,b,c,d = cells
        q = TARGETS[name]
        for direction, oriented in [('printed', cells), ('reverse',(c,d,a,b))]:
            result = fit(*oriented)
            yield [name, direction, *oriented, *q, *result,
                   *(i-j for i,j in zip(result,q)), *(allowed(result,q,h) for h in BANDS)]


def threshold():
    """Keep exposure totals and original cutoff counts, enforce monotone nesting."""
    assert sum(FREQUENCIES) == N and sum(FREQUENCIES[10:]) == 176
    assert round(100*sum(FREQUENCIES[13:])/N, 1) == 13.6
    a,b,c,d = TABLES[PARTNER]
    for t in range(1,len(FREQUENCIES)):
        cases = sum(FREQUENCIES[t:])
        feasible = []
        for x in range(1,a+b):
            y = cases-x
            if not 0 < y < c+d:
                continue
            if t >= 10 and (x > a or y > c):
                continue
            if t <= 10 and (x < a or y < c):
                continue
            cells = x,a+b-x,y,c+d-y
            point = fit(*cells)
            feasible.append((cells,point))
        best = min(feasible,key=lambda pair:max(abs(i-j) for i,j in zip(pair[1],TARGETS[PARTNER])), default=None)
        yield [t, cases, len(feasible),
               *(sum(allowed(p,TARGETS[PARTNER],h) for _,p in feasible) for h in BANDS),
               *([*best[0],*best[1]] if best else ['']*7)]


def candidates(h):
    # Maximum log OR SE under the crude age limits, each allowed its own h.
    _, lower, upper = TARGETS[AGE]
    s = log((upper+h)/(lower-h))/(2*Z)
    return {(y,u) for y in range(2,N-1) for u in range(2,N+1-y)
            if 4/y+4/u <= s*s + 1e-12}


def matches(pairs,name):
    """For given outcome margins (y,u), vary a. OR decreases with b."""
    target = TARGETS[name]
    q = target[0]
    h = max(BANDS)
    for y,u in sorted(pairs):
        for a in range(1,y):
            c = y-a
            left = max(1,ceil(a*u/(a+(q+h)*c)-1e-9))
            right = min(u-1,floor(a*u/(a+(q-h)*c)+1e-9))
            for b in range(left,right+1):
                values = fit(a,b,c,u-b)
                if allowed(values, target,h):
                    yield y,u,a,b,c,u-b,*values,allowed(values,target,min(BANDS))


def relaxed():
    """Save every successful split for the leading single-row checks."""
    age_ok = {h:candidates(h) for h in BANDS}
    full = {(y,N-y) for y in range(2,N-1)}
    order = list(dict.fromkeys([PARTNER,BIRTH,INLAWS,*TARGETS]))
    surviving = {(h,scenario): age_ok[h].copy() for h in BANDS for scenario in ('all','omit_partner')}
    progress = []
    for (h,scenario),pairs in surviving.items():
        progress.append((h,scenario,'age SE necessary condition',len(pairs),len(pairs&full)))
    witness = []
    for name in order:
        test = set().union(*surviving.values())
        if name == PARTNER:
            test |= full
        if not test:
            break
        records = list(matches(test,name))
        witness.extend([name, *row] for row in records)
        for (h,scenario),pairs in surviving.items():
            if scenario=='omit_partner' and name==PARTNER:
                continue
            if not pairs:
                continue
            good = {(row[0],row[1]) for row in records if h==max(BANDS) or row[-1]}
            pairs.intersection_update(good)
            progress.append((h,scenario,name,len(pairs),len(pairs&full)))
        if name == PARTNER:
            for h in BANDS:
                p = [row for row in records if row[0]+row[1]==N and (h==max(BANDS) or row[-1])]
                print('Support alone at N=552', h, len(p), 'tables. Event counts', sorted({row[0] for row in p}))
    save('intersections.csv', ('tolerance','scenario','last_constraint_added','pairs_N_at_most_552','pairs_N_552'),progress)
    save('splits.csv',('contrast','Y','U','a','b','c','d','OR','lower','upper','printed_match'),witness)
    for entry in progress:
        print(*entry)
    for k,pairs in surviving.items():
        print('Final',k,sorted(pairs))


if __name__=='__main__':
    save('arithmetic.csv',('contrast','direction','a','b','c','d','OR','lower','upper','refit','refit_low','refit_high',
                           'delta_OR','delta_low','delta_high','printed_match','wider_match'),literal())
    save('threshold.csv',('minimum_score','events','positive_nested_tables','printed_matches','wider_matches',
                          'best_a','best_b','best_c','best_d','OR','lower','upper'),threshold())
    relaxed()
