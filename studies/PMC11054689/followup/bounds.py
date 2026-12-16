"""Necessary endpoint and width checks for all contrasts, with no synthetic refit."""
import math
import csv

from scipy.optimize import brentq
from scipy.stats import norm

from model import levels, targets, coeffs, tol, counts, DIR

z=norm.ppf(.975)
def curvature(n1,n2):
    return 2*z*math.sqrt(1/n1+1/n2)

def exact_lr(signed_distance, a, b, c, d):
    """Largest possible 2 log-likelihood loss under a shift of this size.

    By Jensen this is at most the loss in the marginal two-group model.
    Compute its profiled loss by matching the sum of fitted event counts.
    """
    def shifted_events(u,y,f):
        return (y+f)*y/(y+f*math.exp(-u))
    def dev(u,y,f):
        return (y+f)*math.log1p(y/(y+f)*math.expm1(u))-y*u
    t=brentq(lambda t: shifted_events(t+signed_distance,a,b)+
        shifted_events(t,c,d)-a-c, -11,11)
    return 2*(dev(t+signed_distance,a,b)+dev(t,c,d))

def check_band(lo,hi,lowradius,highradius):
    left=math.log(hi[0]/lo[1])
    right=math.log(hi[2]/lo[0])
    width=math.log(hi[2]/lo[1])
    # Intersection of allowed point values and the two endpoint conditions.
    return (left >= lowradius and right >= highradius and width >= lowradius+highradius)

out=[]
for band, eps in tol.items():
    for r, x, e, (a,b) in zip(targets,coeffs,eps,counts):
        group=next(g for g in levels if r in g)
        ref=next(row for row in group if row['reference']=='1')
        c,d=int(ref['cases']),int(ref['controls'])
        ns=sorted((int(g['cases'])+int(g['controls']) for g in group),reverse=True)
        lo,hi=x-e,x+e
        left=math.log(hi[0]/lo[1])
        right=math.log(hi[2]/lo[0])
        width=math.log(hi[2]/lo[1])
        h=curvature(a+b,c+d)
        h_pair=curvature(*ns[:2])
        h_total=4*z/math.sqrt(471)
        hw=z*math.sqrt(1/a+1/b+1/c+1/d)
        hp_l,hp_u=(brentq(lambda u: exact_lr(sign*u,a,b,c,d)-z*z,0,10)
                  for sign in (-1,1))
        record=dict(band=band,variable=r['variable'],level=r['level'],reference=ref['level'],
            n=a+b,n_ref=c+d,point=x[0],lower=x[1],upper=x[2],
            point_tol=e[0],lower_tol=e[1],upper_tol=e[2],
            max_left=left,max_right=right,max_width=width,
            radius=h,radius_best_pair=h_pair,radius_any_471=h_total,
            min_total_n=math.ceil((4*z/min(left,right,width/2))**2),
            wald_margin_radius=hw,lr_margin_left=hp_l,lr_margin_right=hp_u)
        for scenario,hl,hr in [('counts',h,h),('best_pair',h_pair,h_pair),('any_471',h_total,h_total),
                    ('wald_margin',hw,hw),('lr_margin',hp_l,hp_u)]:
            record['excluded_'+scenario]=int(not check_band(lo,hi,hl,hr))
            record['width_excluded_'+scenario]=int(width < hl+hr)
        out.append(record)

with (DIR/'bounds.csv').open('w',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=out[0].keys())
    writer.writeheader()
    writer.writerows(out)
for band in tol:
    print(band)
    for key in (k for k in out[0] if 'excluded' in k):
        fails=[i+1 for i,r in enumerate(r for r in out if r['band']==band) if r[key]]
        print(key, len(fails), fails)
print(next(t for t in out if t['variable']=='ads' and t['n']==119 and t['band']=='wider'))
