"""Exhaust the 2x2 support cells obtainable by deleting any number of records."""
import csv
from math import exp,sqrt,log
from pathlib import Path
from statistics import NormalDist
F=Path(__file__).resolve().parent
data=list(csv.DictReader((F/'inputs.csv').open()))
no,yes=sorted((r for r in data if r['variable']=='Support from partner'),key=lambda r:r['reference'])
A,B,C,D=(int(r[k]) for r in (no,yes) for k in ('cases','controls'))
point,lo,hi=[float(no[key]) for key in ('cor','cl','cu')]
z=NormalDist().inv_cdf(.975)
saved=[]
for tol in [.005,.02]:
    best_point=best_full=0
    eligible=full=0
    for a in range(1,A+1):
        for b in range(1,B+1):
            for c in range(1,C+1):
                # The point estimate restricts the only remaining cell d.
                start=max(1,int((point-tol)*b*c/a)-1)
                stop=min(D,int((point+tol)*b*c/a)+1)
                for d in range(start,stop+1):
                    odds=a*d/(b*c)
                    if abs(odds-point)>tol+1e-12: continue
                    n=a+b+c+d
                    best_point=max(n,best_point)
                    eligible+=1
                    radius=z*sqrt(1/a+1/b+1/c+1/d)
                    low,high=odds*exp(-radius),odds*exp(radius)
                    if max(abs(low-lo),abs(high-hi))>tol+1e-12: continue
                    full+=1
                    best_full=max(n,best_full)
                    saved.append([tol,n,a,b,c,d,odds,low,high])
    print('band',tol,'point splits',eligible,'largest n',best_point,
          'joint splits',full,'largest n',best_full or 'none')
with (F/'possible_subsets.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['tolerance','N','no_cases','no_controls','yes_cases','yes_controls','OR','lower','upper'])
    w.writerows(sorted(saved,key=lambda r:-r[1]))

age=next(r for r in data if r['variable']=='Age group (years)' and r['reference']=='0')
for tol in [.005,.02]:
    # Given Y events and N-Y non-events, splitting each group exactly in half
    # minimizes the reciprocal-cell variance for any binary predictor.
    candidates=[(n,a+c) for h,n,a,b,c,d,*rest in saved if h==tol]
    smallest=min(2*sqrt(1/y+1/(n-y)) for n,y in candidates)
    largest=log((float(age['cu'])+tol)/(float(age['cl'])-tol))/(2*z)
    assert smallest>largest
    print('band',tol,'minimum possible age SE',smallest,'allowed at most',largest)
