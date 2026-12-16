"""Room split sensitivity conditional on both outcome totals."""
from pathlib import Path
import sys, csv
import numpy as np
from math import exp, log, sqrt
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parents[1]/'batch'))
from search import Model
from check import Z, tolerance, write

def enumerate_room(m):
    n1,n0=m.margin[3].sum(axis=1)
    neg=[int(g[:,0].sum()) for g in m.margin]
    max_or=m.want[:,0]+m.tol[:,0]
    lower=m.margin[3][0,1]/m.margin[3][:,1].sum()-sum(t*log(r) for t,r in zip(neg,max_or))/(4*(n1+n0))
    assert lower>n1/(n1+n0)
    print('lower bound on mean fitted risk vs observed',lower,n1/(n1+n0))
    with (here/'inputs.csv').open() as f:
        row,=[r for r in csv.DictReader(f) if r['variable']=='room' and r['reference']=='0']
    entries=[row[k] for k in ('cor','cl','cu')]
    results=[]
    for a in range(1,n1):
        for b in range(1,n0):
            c,d=n1-a,n0-b
            est=a*d/(b*c)
            width=Z*sqrt(1/a+1/b+1/c+1/d)
            vals=(est,est*exp(-width),est*exp(width))
            def passes(band):
                return all(abs(v-float(q))<=tolerance(q,band) for v,q in zip(vals,entries))
            if passes('wider'):
                results.append(dict(yes_events=a,yes_nonevents=b,no_events=c,no_nonevents=d,
                                    OR=est,lower=vals[1],upper=vals[2],printed=int(passes('printed'))))
    write(here,'splits',results,list(results[0]))
    alt,=[r for r in results if r['yes_nonevents']==int(row['controls']) and r['printed']]
    m.margin[3][0]=[alt['no_events'],alt['yes_events']]
    m.events[-1]=alt['yes_events']

def overlap(x):
    return int(x[:m.g]@(m.grid[:,0]*m.grid[:,1]))

if __name__=='__main__':
    m=Model(here)
    enumerate_room(m)
    logs=[]
    best=np.inf
    for seed in range(1,201):
        rng=np.random.default_rng(seed)
        err,x,theta=m.search(rng)
        exact=(np.abs(np.exp(theta)-m.want)/m.precise).max()
        logs.append(dict(seed=seed,overlap=overlap(x),max_wider=err,max_printed=exact))
        if err<best:
            print(seed,overlap(x),err,exact,flush=True)
            m.save(x,'closest')
            best=err
    write(here,'runs',logs,list(logs[0]))
