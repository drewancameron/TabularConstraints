"""Reassign the 38 non-events conditionally on the point-only pool."""
from search_points import *
from scipy.optimize import milp, Bounds, LinearConstraint
p=read('points/example.csv')
n=np.bincount(p,minlength=m.g)
M=m.X.T
x=m.grid
indicator=(x[:,2]==0)&(x[:,3]==0)
rows=[]
for k in range(11):
    A=np.vstack([M,indicator])
    b=np.r_[M@n-m.events,k]
    r=milp(np.zeros(len(n)),integrality=1,bounds=Bounds(0,n),constraints=LinearConstraint(A,b,b))
    if r.success:
        u=np.rint(r.x).astype(int)
        assert (A@u==b).all()
        rows.append([k,*u[n>0]])
print('Attained', [r[0] for r in rows])
with (D/'overlap.csv').open('w',newline='') as file:
    writer=csv.writer(file)
    writer.writerow(['managers_five_days',*['n'+str(i) for i in np.flatnonzero(n)]])
    writer.writerows(rows)
