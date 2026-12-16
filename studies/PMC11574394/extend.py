"""Range one event overlap, holding a passing pooled table fixed."""
import csv
from itertools import product
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from conditional import Model, here, enumerate_room, write

m=Model(here)
enumerate_room(m)
n=np.zeros(m.g,dtype=int)
with (here/'closest.csv').open() as f:
    for row in csv.DictReader(f):
        i=sum(s*l.index(row[k]) for s,l,k in zip(m.strides,m.levels,m.keys))
        n[i] = int(row['cases'])+int(row['controls'])

def range_group(n, label):
    vals=np.exp(m.fit(np.r_[n,0*n])[0])
    print(label,n,vals,np.max(abs(vals-m.want)/m.precise))
    A=np.vstack([m.X.T,m.grid[:,0]*m.grid[:,1]])
    witnesses=[]
    for k in range(106,117):
        rhs=np.r_[m.events,k]
        sol=milp(np.zeros(m.g),integrality=1,bounds=Bounds(0,n),constraints=LinearConstraint(A,rhs,rhs))
        if not sol.success:
            print('no split',k)
            continue
        x=np.rint(sol.x).astype(int)
        assert (A@x==rhs).all() and (x<=n).all() and (x>=0).all()
        for profile,a,b in zip(m.grid,x,n-x):
            entry=dict(zip(m.keys,('yes' if i else 'no' for i in profile)))
            witnesses.append(dict(overlap=k,**entry,cases=a,controls=b))
    write(here,label,witnesses,list(witnesses[0]))

range_group(n,'range')
