"""Exhaustive follow-up checks for Table 4 BMI. Run after explore.py."""
import itertools as it
import csv
import numpy as np
from explore import ROOT, Z, EPS, T2, T4, N, EVENTS, BANDS, rows, bounds, targets, save, options

HEADER=['a1','b1','a2','b2','a3','b3','c','d']
NAMES=['underweight','normal','overweight']
MEASURES=[s+'_'+m for s in NAMES for m in ['point','lower','upper']]
PERMS=list(it.permutations(range(4)))
ORDER=[('nonadherent',0),('adherent',1)]
def sewindow(i,band):
    # Project log-linear limits onto SE. The point must share the same center as both endpoints.
    (tl,th),(ll,lh),(ul,uh)=np.log(bounds(targets(rows[i],True),band))
    return max(0,tl-lh,ul-th,(ul-lh)/2)/Z, min(th-ll,uh-tl,(uh-ll)/2)/Z

def crude(t):
    # array dimensions [table, level, event/non-event]
    a,b=t[:,:3,0],t[:,:3,1]
    c,d=t[:,3:,0],t[:,3:,1]
    x=a*d/(b*c)
    s=np.sqrt(1/a+1/b+1/c+1/d)
    return np.stack([x,x*np.exp(-Z*s),x*np.exp(Z*s)],axis=2),s

def accepted(x,band):
    lo,hi=np.array([bounds(targets(r),band) for r in rows[:3]]).transpose(2,0,1)
    return (lo-EPS<=x)&(x<=hi+EPS)

def satisfies_bound(s,band):
    lo,hi=np.array([sewindow(i,band) for i in range(3)]).T
    return np.maximum(s,lo)<=hi+EPS

def splits():
    a,c,d=np.indices((T2[0]-1,T2[2]-1,T2[3]-1)).reshape(3,-1)+1
    b=EVENTS-a-c-d
    y=np.column_stack([a,b,c,d])[(b>0)&(b<T2[1])]
    return np.stack([y,T2-y],axis=2)

def fixed():
    t2=splits()
    t4=np.array([T4])
    assert len(t2)==53680
    summary=[]; diag=[]; adj=[]
    for source,t in [('Table2',t2),('Table4',t4)]:
        vals,s=crude(t)
        for band in BANDS:
            adjok=satisfies_bound(s,band)
            alive=adjok.all(axis=1)
            for i in range(3):
                window=sewindow(i,band)
                survivors=t[alive]
                ranges=[v for a in survivors[:,:,0].T for v in (a.min(),a.max())] if alive.any() else [None]*8
                adj.append([source,band,NAMES[i],len(t),s[:,i].min(),s[:,i].max(),*window,
                            adjok[:,i].sum(),alive.sum(),*ranges])
        for event,col in ORDER:
            for perm in PERMS:
                p=''.join(str(i+1) for i in perm)
                ordered=t[:,perm,::1-2*col]
                x,s=crude(ordered)
                for band in BANDS:
                    ok=accepted(x,band)
                    n_ok=ok.sum(axis=(1,2))
                    allpts=ok[:,:,0].all(axis=1)
                    adjok=satisfies_bound(s,band).all(axis=1)
                    summary.append([source,event,p,band,len(t),allpts.sum(),(n_ok==9).sum(),
                                    (n_ok==8).sum(),n_ok.max(),((n_ok==8)&adjok).sum()])
                    for k in np.flatnonzero(n_ok==8):
                        j=int(np.flatnonzero(~ok[k])[0])
                        diag.append([source,event,p,band,MEASURES[j],x[k].ravel()[j],
                                     int(adjok[k]),*ordered[k].ravel(),*x[k].ravel()])
    save('fixed.csv',['source','event','row_mapping','band','tested','three_points','nine_of_nine',
                      'eight_of_nine','max_components','eight_and_adjusted_bound'],summary)
    save('one_released.csv',['source','event','row_mapping','band','released','recalculated','meets_adj_bound',
                             *HEADER,*MEASURES],diag)
    save('information.csv',['source','band','level','tested','min_floor','max_floor','required_lo','required_hi',
                            'row_survivors','all_three_survivors',*[f'{x}_{k}' for x in HEADER[::2] for k in ['min','max']]],adj)

def released():
    tables=list(csv.DictReader((ROOT/'joint.csv').open()))
    summaries=[]
    pairs=[]
    for band in BANDS:
        t=np.array([[int(r[k]) for k in HEADER] for r in tables if r['band']==band]).reshape(-1,4,2)
        x,s=crude(t)
        assert accepted(x,band).all()
        ab=satisfies_bound(s,band).all(axis=1)
        n=t.sum(axis=(1,2))
        for event,col in ORDER:
            actual=t[:,:,::1-2*col]
            y=actual[:,:,0].sum(axis=1)
            allowed=(y<=EVENTS)&(n-y<=N-EVENTS)
            t2=(t.sum(axis=2)<=T2).all(axis=1)
            # For T2, level totals and 260/145 caps suffice because unassigned people
            # can always be distributed into the residual row capacities.
            t4=(actual<=T4).all(axis=(1,2))
            t2perm=(np.sort(t.sum(axis=2),axis=1)<=sorted(T2)).all(axis=1)
            t4perm=np.any([(actual[:,perm,:]<=T4).all(axis=(1,2)) for perm in PERMS],axis=0)
            for tag,which in [('N405',(n==N)), ('N405_outcomes',(n==N)&allowed), ('outcome_caps',allowed),
                              ('Table2_caps',allowed&t2), ('Table4_caps',allowed&t4),
                              ('Table2_caps_any_order',allowed&t2perm), ('Table4_caps_any_order',allowed&t4perm)]:
                z=n[which]
                summaries.append([band,event,tag,len(z),min(z,default=None),max(z,default=None),
                                  (which&ab).sum(),max(n[which&ab],default=None)])
        for i in range(3):
            allpairs=options(targets(rows[i]),band)
            v=np.array([(*ab,*ref) for ref,parts in allpairs.items() for ab in parts]).reshape(-1,2,2)
            for event,col in ORDER:
                actual=v[:,:,::1-2*col]
                allowed=(actual.sum(axis=1)<=[EVENTS,N-EVENTS]).all(axis=1)
                t4=(actual<=np.array(T4)[[i,3]]).all(axis=(1,2))
                t2=(v.sum(axis=2)<=np.array(T2)[[i,3]]).all(axis=1)
                pairs.append([band,event,NAMES[i],len(v),allowed.sum(),(allowed&t2).sum(),(allowed&t4).sum()])
    save('subsets.csv',['band','event','constraints','n_tables','min_n','max_n','pass_adjusted_bound','max_n_passing_bound'],summaries)
    save('separate.csv',['band','event','level','n_pairs','outcome_caps','Table2_caps','Table4_caps'],pairs)

if __name__=='__main__':
    fixed()
    released()
