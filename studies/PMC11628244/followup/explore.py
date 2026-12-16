import csv, math, itertools
from collections import defaultdict
from pathlib import Path
from statistics import NormalDist
ROOT = Path(__file__).resolve().parent
Z = NormalDist().inv_cdf(.975)
EPS = 1e-10
N = 405
EVENTS = 260
T2 = [21,208,153,23]
with (ROOT.parent/'inputs.csv').open(newline='') as fp:
    rows=[r for r in csv.DictReader(fp) if r['variable']=='bmi']
T4 = [(int(r['cases']),int(r['controls'])) for r in rows]
assert T4 == [(92,16),(89,44),(56,46),(23,39)] and rows[-1]['reference']=='1'
BANDS=['printed','wider','uniform02']
def targets(row,adjusted=False):
    terms=['aor','al','au'] if adjusted else ['cor','cl','cu']
    return tuple(float(row[k]) for k in terms)
def width(x,band):
    # Every printed BMI component has exactly two decimal places.
    return {'printed':.005,'wider':max(.005,min(.02,.05*x)),'uniform02':.02}[band]
def bounds(goal,band):
    return [(x-width(x,band),x+width(x,band)) for x in goal]
def fit(a,b,c,d):
    theta=a*d/(b*c)
    w=Z*math.sqrt(1/a+1/b+1/c+1/d)
    return theta,theta*math.exp(-w),theta*math.exp(w)
def passes(fitted,goal,band):
    return all(abs(v-x)<=width(x,band)+EPS for v,x in zip(fitted,goal))

def options(goal,band):
    """Find all 2x2 integer tables with that triple and at most 405 observations."""
    (tlo,thi),(llo,lhi),(ulo,uhi)=bounds(goal,band)
    if max(tlo,math.sqrt(llo*ulo))>min(thi,math.sqrt(lhi*uhi))+EPS:
        return {}
    s2lo=(math.log(ulo/lhi)/(2*Z))**2
    s2hi=(math.log(uhi/llo)/(2*Z))**2
    g=defaultdict(list)
    for c in range(1,N-2):
        for d in range(1,N-c-1):
            left=N-c-d
            # q = 1/a + 1/b and t=a/b=OR*c/d. Then b=(1+1/t)/q.
            qmin=max(4/left,s2lo-1/c-1/d)
            qmax=s2hi-1/c-1/d
            if qmax+EPS<qmin: continue
            kmin,kmax=tlo*c/d,thi*c/d
            bmin=max(1,math.ceil((1+1/kmax)/qmax-EPS))
            bmax=min(math.floor((1+1/kmin)/qmin+EPS),math.floor(left/(1+kmin)+EPS))
            for b in range(bmin,bmax+1):
                for a in range(max(1,math.ceil(b*kmin-EPS)),min(left-b,math.floor(b*kmax+EPS))+1):
                    if passes(fit(a,b,c,d),goal,band): g[c,d].append((a,b))
    return dict(g)
def save(filename,fields,records):
    with (ROOT/filename).open('w',newline='') as fp:
        w=csv.writer(fp)
        w.writerow(fields)
        w.writerows(records)

def freely():
    combos=[]
    summary=[]
    pairwise=[]
    for band in BANDS:
        choices=[options(targets(r),band) for r in rows[:3]]
        keys=set.intersection(*(set(v) for v in choices))
        for row,opts in zip(rows[:3],choices):
            pairs=[(a,b,c,d) for (c,d),ab in opts.items() for a,b in ab]
            pairwise.append([band,row['level'],len(pairs),len(opts),min(map(sum,pairs),default=None),max(map(sum,pairs),default=None)])
        count=0
        ntotal=0
        for ref in sorted(keys):
            for levels in itertools.product(*(o[ref] for o in choices)):
                count+=1
                table=levels+(ref,)
                y,n0=map(sum,zip(*table))
                if y+n0>N:continue
                ntotal+=1
                combos.append([band,y+n0,y,n0,*itertools.chain.from_iterable(table)])
        summary.append([band,len(keys),count,ntotal])
    save('pairs.csv',['band','level','n_pairs','n_reference_splits','min_two_group_n','max_two_group_n'],pairwise)
    save('joint.csv',['band','n','events','nonevents','a1','b1','a2','b2','a3','b3','c','d'],combos)
    save('shared.csv',['band','shared_references','cartesian_tables','at_most_405'],summary)
if __name__=='__main__':
    freely()
