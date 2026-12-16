"""Compare printed margins. Enumerate case splits on linked row totals."""
import sys
from pathlib import Path
import csv
from math import sqrt,exp
from itertools import product
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parents[1]/'batch'))
from check import Z, tolerance, write

def read(filename):
    with (root/filename).open() as f:
        return list(csv.DictReader(f))

rows,links=read('inputs.csv'),read('linked.csv')
reconciled=[]
for r,x in zip(rows,links,strict=True):
    assert r['variable']==x['variable'] and r['level'].replace('2_34','2_4')==x['level']
    a,b,n=int(r['cases']),int(r['controls']),int(x['n'])
    p,q=float(x['case_pct_t3']),float(x['control_pct_t3'])
    # Enumerate integers on the linked denominators. A blank field means none.
    opts=[str(i) for i in range(n+1)
          if abs(i*100/n-p)<=.05+1e-11 and abs((n-i)*100/n-q)<=.05+1e-11]
    reconciled.append(dict(**x,t3_level=r['level'],t3_n=a+b,gap=a+b-n,
                           calculated_case_pct=100*a/(a+b),calculated_control_pct=100*b/(a+b),
                           cases_compatible_with_both_pct_on_linked_n='|'.join(opts)))
write(root,'counts',reconciled,list(reconciled[0]))

def scan(var,swap=False):
    subset=[r for r in rows if r['variable']==var]
    idx=next(i for i,r in enumerate(subset) if r['reference']=='1')
    ns=[int(r['n']) for r in links if r['variable']==var]
    if swap: ns=ns[::-1]
    label=var if not swap else 'previous_reversed'
    count,finite=0,0
    hits=[]
    for v in product(*(range(min(109,s)+1) for s in ns[:-1])):
        a=(*v,109-sum(v))
        if not 0<=a[-1]<=ns[-1]: continue
        count+=1
        b=tuple(s-y for s,y in zip(ns,a))
        if min(a+b)==0: continue
        finite+=1
        values=[]
        for j,r in enumerate(subset):
            if j==idx: continue
            est=a[j]*b[idx]/(b[j]*a[idx])
            z=Z*sqrt(1/a[j]+1/b[j]+1/a[idx]+1/b[idx])
            values.extend(zip([est,est*exp(-z),est*exp(z)], [r[k] for k in ('cor','cl','cu')]))
        def passes(band): return all(abs(v-float(t))<tolerance(t,band)+1e-11 for v,t in values)
        if passes('wider'):
            hits.append(dict(scenario=label,cases='|'.join(map(str,a)),controls='|'.join(map(str,b)),
                        estimates='|'.join(format(v,'.10g') for v,t in values),printed=int(passes('printed'))))
    return dict(scenario=label,splits=count,finite=finite,printed=sum(r['printed'] for r in hits),
                wider=len(hits)),hits

totals,successes=[],[]
for var in ('gravidity','intention','previous','support','previous_reversed'):
    summary,hits=scan(var.split('_')[0],var.endswith('_reversed'))
    print(summary,hits)
    totals.append(summary)
    successes.extend(hits)
write(root,'splits',totals,list(totals[0]))
write(root,'matches',successes,list(successes[0]))
