"""Verify adjusted necessary conditions by independent two-variable linear programs."""
from pathlib import Path
import csv
from math import log, sqrt
from scipy.optimize import linprog
from scipy.stats import norm

ROOT=Path(__file__).resolve().parents[1]
def rows(f):
    with f.open(encoding='utf-8-sig',newline='') as fp:
        return list(csv.DictReader(fp))
def possible(r,band,floor):
    A,b=[],[]
    for key,d in [('aor',0),('al',-norm.ppf(.975)),('au',norm.ppf(.975))]:
        s=r[key]
        if not s:
            continue
        e=float(s)
        h=.5*10**(-len(s.partition('.')[2]))
        if band=='wider':
            h=max(h,min(.02,e/20))
        A.append([1,d])
        b.append(log(e+h))
        if e-h>0:
            A.append([-1,-d])
            b.append(-log(e-h))
    fit=linprog([0,0],A_ub=A,b_ub=b,bounds=[(None,None),(floor,None)],
                options={'primal_feasibility_tolerance':1.e-9})
    assert fit.status in [0,2]
    return fit.success
def run(cohort='calibration'):
    count=0
    for paper in rows(ROOT/'screening'/cohort/'shortlist.csv'):
        if paper['action']!='joint':continue
        folder=ROOT/'studies'/paper['pmcid']
        allrows=rows(folder/'inputs.csv')
        checked=rows(folder/'adjusted.csv')
        assert len(checked)==sum(bool(r['aor'] or r['al'] or r['au']) for r in allrows)
        for r in checked:
            g=[v for v in allrows if v['model']==r['model'] and v['variable']==r['variable']
               and v['level'] in [r['level'],r['reference']]]
            assert len(g)==2
            var=sum((int(v['cases'])+int(v['controls']))/
                    (int(v['cases'])*int(v['controls'])) for v in g)
            if paper['pmcid']=='PMC11524500':
                # No model-based lower bound for a sandwich estimator.
                assert r['min_se']==''
                var=0
            else:
                assert abs(float(r['min_se'])**2-var)<1e-9
            for band in ['printed','wider']:
                ok=possible(r,band,sqrt(var))
                assert ok==(r[band]=='open'),(paper['pmcid'],r)
                if not ok:
                    assert possible(r,band,0)==(r[band]=='se_bound')
            count+=1
    print('Adjusted triples independently checked at both precisions:',count)
if __name__=='__main__':
    run()
