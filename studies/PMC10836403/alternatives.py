"""Coding and subtraction checks. These leave inputs.csv unchanged."""
import csv
from pathlib import Path
from math import sqrt, exp
from decimal import Decimal
from statistics import NormalDist

root = Path(__file__).resolve().parent
with (root/'inputs.csv').open() as f:
    rows = list(csv.DictReader(f))
with (root/'linked.csv').open() as f:
    totals = {(r['variable'],r['level']):int(r['expected_total']) for r in csv.DictReader(f)}
z=NormalDist().inv_cdf(.975)


def crude(a,b,c,d):
    point = a*d/(b*c)
    factor = exp(z*sqrt(1/a+1/b+1/c+1/d))
    return [point, point/factor, point*factor]


def check(x,t):
    h = float(Decimal('.5').scaleb(Decimal(t).as_tuple().exponent))
    gap = abs(x-float(t))
    return gap<=h+1e-12, gap<=max(h,min(.02,.05*float(t)))+1e-12


with (root/'alternatives.csv').open('w',newline='') as f:
    w = csv.writer(f)
    w.writerow(['scenario','model','variable','level','reference','event','nonevent','event_ref',
                'nonevent_ref','cor','cl','cu','calc_or','calc_lower','calc_upper','printed','wider'])
    for r in rows:
        if r['reference']=='1': continue
        v,model = r['variable'],r['model']
        ref = next(q for q in rows if q['model']==model and q['variable']==v and q['reference']=='1')
        a,b,c,d = [int(row[k]) for row in (r,ref) for k in ('cases','controls')]
        t = [r[k] for k in ('cor','cl','cu')]
        scenarios = [('reverse_event',b,a,d,c,t)]
        if model=='depression' and v in ('age','income'):
            x = totals[v,r['level']]-b
            y = totals[v,ref['level']]-d
            scenarios.append(('derived_yes',x,b,y,d,t))
        if model=='anxiety' and v=='income' and r['level']=='none_social_savings':
            scenarios.append(('transpose_limits',a,b,c,d,[t[0],t[2],t[1]]))
        for scenario,i,j,k,l,want in scenarios:
            actual = crude(i,j,k,l)
            ok = [check(q,t) for q,t in zip(actual,want)]
            w.writerow([scenario,model,v,r['level'],ref['level'],i,j,k,l,*want,*actual,
                        all(q[0] for q in ok),all(q[1] for q in ok)])
