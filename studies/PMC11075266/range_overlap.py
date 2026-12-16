"""Enumerate attainable overlaps for an example pooled table from focus.py."""
from conditional import *
from scipy.optimize import Bounds, LinearConstraint, milp

if __name__=='__main__':
    name=sys.argv[1] if len(sys.argv)>1 else 'focused_best'
    rows=read(name+'.csv')
    both=np.array([int(r['intention']=='unintended' and r['previous']=='yes') for r in rows])
    counts=np.array([int(r['cases'])+int(r['controls']) for r in rows])
    idx=np.array([sum(s*next(i for i,v in enumerate(g) if v['level']==r[k])
                      for s,g,k in zip(stride,groups,keys)) for r in rows])
    A=np.vstack((X[idx].T,both))
    out=[]
    # Both factors present, and neither factor present, bound the overlap
    # from above. Pooled counts with exactly one factor bound it from below.
    u=A[1+next(i for i,r in enumerate(terms) if r['variable']=='intention')]
    v=A[1+next(i for i,r in enumerate(terms) if r['variable']=='previous')]
    low=max(13,58-int((u*(1-v))@counts),64-int(((1-u)*v)@counts))
    high=min(58,int(both@counts),13+int(((1-u)*(1-v))@counts))
    print('pooled cells',int(both@counts),int((u*(1-v))@counts),int(((1-u)*v)@counts),int(((1-u)*(1-v))@counts))
    print('algebraic bounds for this pool',low,high)
    for k in range(low,high+1):
        rhs=np.r_[events,k]
        sol=milp(np.zeros(len(rows)),integrality=1,bounds=Bounds(0,counts),constraints=LinearConstraint(A,rhs,rhs))
        if not sol.success:
            print('unresolved',k)
            continue
        x=np.rint(sol.x).astype(int)
        assert (A@x==rhs).all() and (0<=x).all() and (x<=counts).all()
        out.append(dict(overlap=k,cases_in_pool_row_order=' '.join(map(str,x))))
    write(here,'overlaps' if name=='focused_best' else 'overlaps_'+name,out,list(out[0]))
    print('obtained',len(out),'values')
