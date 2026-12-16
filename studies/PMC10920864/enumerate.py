"""Enumerate all integer profiles for two outcome groups. Check paired bound."""
import csv
import itertools
from pathlib import Path
import numpy as np
from scipy.special import expit
from scipy.stats import norm

D = Path(__file__).resolve().parent
P = np.array(list(itertools.product([0, 1], repeat=3)))
X = np.c_[np.ones(8), P]
rows = list(csv.DictReader((D/'inputs.csv').open()))
T = np.array([[float(r[k]) for k in ['aor','al','au']] for r in rows if r['aor']])
Z = norm.ppf(.975)
W = .02
lo, hi = np.log(T-W), np.log(T+W)

def profiles(n, e, l, g):
    # Free cells 111, 110, 101, 011, then all four remaining counts are forced.
    tables = []
    for a in range(min(e,l,g)+1):
        for b in range(min(e,l)-a+1):
            for c in range(min(e-a-b,g-a)+1):
                for d in range(min(l-a-b,g-a-c)+1):
                    t = [0,g-a-c-d,l-a-b-d,d,e-a-b-c,c,b,a]
                    t[0] = n-sum(t)
                    if t[0]>=0:tables.append(t)
    t = np.array(tables)
    assert (t@X == [n,e,l,g]).all()
    return t

def bound(pool, cases, slopes, low):
    # Max slopes give the minimum intercept that could yield this case count.
    l,h = np.full(len(pool),-15.),np.full(len(pool),15.)
    offset = P@slopes
    for _ in range(42):
        m = (l+h)/2
        less = (pool*expit(m[:,None]+offset)).sum(1) < cases
        l[less] = m[less]
        h[~less] = m[~less]
    return (l if low else h)[:,None]

def solve(pool, sufficient):
    b = np.tile(np.r_[-2.5,np.log(T[:,0])],(len(pool),1))
    for _ in range(50):
        p = expit(b@X.T)
        I = X.T@((pool*p*(1-p))[:,:,None]*X)
        delta = np.linalg.solve(I,(sufficient-(pool*p)@X)[:,:,None])[:,:,0]
        b += delta
        if abs(delta).max()<1e-12:break
    else:raise ArithmeticError('Check nonconvergence')
    se = np.diagonal(np.linalg.inv(I),axis1=1,axis2=2)[:,1:]**.5
    return np.exp(b[:,1:,None] + se[:,:,None]*np.array([0,-Z,Z]))

def ordinary():
    results, saved = [], []
    scenarios = [(50,0,0,50,0,0,0)]
    for u,v in itertools.product(range(2),repeat=2):
        scenarios.append((49,u,v,50,0,0,0))
        scenarios.extend((49,u,v,49,*p) for p in P)
    for N,u,v,M,j,k,r in scenarios:
        controls = np.array([M,5-j,6-k,7-r])
        ref = profiles(*controls)
        sufficient = np.array([N,19-u,26,18-v])
        case = profiles(*sufficient)
        # Encode the free cells into independent base-100 slots.
        radix = 100**np.arange(4)
        keys = lambda x: x[:,[7,6,5,3]]@radix
        ids = keys(case)[:,None]+keys(ref)
        idx, copies = np.unique(ids,return_counts=True)
        pp = profiles(*(sufficient+controls))
        pp = pp[np.argsort(keys(pp))]
        pool = pp[np.searchsorted(keys(pp),idx)]
        assert (keys(pool)==idx).all()
        lower = expit(bound(pool,N,hi[:,0],True)+P@lo[:,0])
        upper = expit(bound(pool,N,lo[:,0],False)+P@hi[:,0])
        F = np.c_[X,1-P]
        need = np.r_[sufficient,N-sufficient[1:]]
        possible = (((pool*lower)@F<=need+1.e-8)&((pool*upper)@F>=need-1.e-8)).all(1)
        cols = np.flatnonzero(possible)
        n_or = n_fit = n_wide = 0
        if len(cols):
            z = solve(pool[cols],sufficient)
            for i,m in zip(cols,z):
                gap = abs(m-T)
                yes = gap[:,0].max()<=W+1e-10
                ok = gap.max()<=W+1e-10
                n_or += int(yes)
                n_fit += int(ok)
                if ok: n_wide+=int(copies[i])
                saved.append([N,u,v,M,j,k,r,*pool[i],copies[i],*m.ravel(),gap[:,0].max(),gap.max(),int(ok)])
        results.append([N,u,v,M,j,k,r,len(case),len(ref),ids.size,len(idx),len(cols),n_or,n_fit,n_wide])
        print(results[-1])
    with (D/'ordinary.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow('cases removed_eye removed_gout controls removed_control_eye removed_control_liver removed_control_gout case_tables control_tables allocations pools score_survivors or_pools joint_pools joint_allocations'.split())
        w.writerows(results)
    with (D/'survivors.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['cases','removed_eye','removed_gout','controls','removed_control_eye','removed_control_liver','removed_control_gout',*[f'n{i:03b}' for i in range(8)],'copies',
                    *[a+'_'+b for a in ['eye','liver','gout'] for b in ['or','lo','hi']],
                    'max_or_gap','max_gap','joint'])
        w.writerows(saved)

def paired():
    # For d = exposed profile in case minus control profile, set t = d'beta.
    # Contribution to conditional information along direction v is
    # (v'd)^2 sigmoid(t) sigmoid(-t). Bound it by a linear combination
    # of conditional scores, discordance counts, and number of pairs.
    d=np.array(list(itertools.product([-1,0,1],repeat=3)))
    L=d.clip(min=0)@lo[:,0]+d.clip(max=0)@hi[:,0]
    U=d.clip(min=0)@hi[:,0]+d.clip(max=0)@lo[:,0]
    nearest=np.maximum(L,np.minimum(U,0))
    info=(d@[.52,1,.41])**2 * expit(nearest)*expit(-nearest)
    q=d@[-.023,.053,-.0085]
    ceiling=.023+.021*d[:,0]**2+.010*d[:,2]**2+q*np.tanh(np.where(q>=0,L,U)/2)
    assert np.min(ceiling-info)>.0009
    # Score equations imply sum d tanh(t/2) = sum d for any conditional MLE.
    bound=.023*50+.021*24+.010*25-.023*13+.053*21-.0085*10
    required=(2*Z/(hi[1,2]-lo[1,1]))**2
    print('Information ceiling and required floor',bound,required)
    assert bound<required
    with (D/'paired.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow('eye liver gout log_odds_min log_odds_max upper_information lower_majorant slack'.split())
        w.writerows(zip(*d.T,L,U,info,ceiling,ceiling-info))

if __name__=='__main__':
    paired()
    ordinary()
