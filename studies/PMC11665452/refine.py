"""Refine the Table 5-only allocation with paired swaps in normalized log-OR space."""
from search import (np, HERE, X, Z, target, wide, fit, influence, scale, profiles, strides,
                    csv, variables, cats, pairs, n1, nprof)

def load():
    with (HERE / 'trial.csv').open() as f:
        rows = list(csv.DictReader(f))
    levels = [[r['level'] for r in group] for group in cats]
    index = np.array([[levels[j].index(r[v]) for j,v in enumerate(variables)] for r in rows]) @ strides
    return np.concatenate([np.repeat(index,[int(r[k]) for r in rows]) for k in ('cases','controls')])

def refine(ids, seed, steps):
    rng = np.random.default_rng(seed)
    # Work in units of the halfwidth of each OR or CI endpoint's log band.
    low, high = np.log(target-wide), np.log(target+wide)
    mid, half = .5*(high+low), .5*(high-low)
    z = np.array([0.,-Z,Z])
    def residual(actual):
        return ((np.log(actual)-mid)/half).ravel()
    def loss(x):
        return np.sum(np.maximum(np.abs(x)-.9,0)**2 + .003*x*x,axis=-1)
    _, b, cov, se, actual = fit(ids, np.zeros(X.shape[1]))
    x = residual(actual)
    best = loss(x), ids.copy(), actual, 0
    for it in range(1,steps+1):
        beta, stderr = np.split(influence(ids, b, cov, se)/scale, 2, axis=1)
        D = ((beta[:,:,None] + stderr[:,:,None]*z)/half).reshape(len(beta),-1)
        i,j = pairs.T
        d = ((profiles[ids[j]] - profiles[ids[i]])*strides)
        i = np.tile(i,d.shape[1])
        j = np.tile(j,d.shape[1])
        d = d.T.ravel()
        keep = (d!=0) & (d!=ids[j]-ids[i])
        i,j,d = i[keep],j[keep],d[keep]
        # Suppress duplicate changes to total profile counts.
        I,J = ids[i], ids[j]
        key = (np.minimum(I,J)*nprof + np.maximum(I,J))*nprof + np.minimum(I+d,J-d)
        _,sel = np.unique(key,return_index=True)
        i,j,d = i[sel], j[sel],d[sel]
        A = D[ids[i]+d] + D[ids[j]-d] - D[ids[i]] - D[ids[j]]
        v = x+A
        scores = loss(v)
        # Pair good directions with cancelling moves. Use a matrix product for
        # squared distances. Check actual feasibility and objective by refitting.
        rank = np.argsort(scores)
        k = np.r_[rank[:320],rng.choice(rank[320:],100,replace=False)]
        err2 = np.sum(v[k]**2,axis=1)[:,None]+np.sum(A**2,axis=1)+2*(v[k] @ A.T)
        p = np.argpartition(err2.ravel(), 400)[:400]
        l,r = k[p//len(A)],p%len(A)
        choices = [(scores[h],[h]) for h in rank[:15]]
        choices += [(score,[u,t]) for score,u,t in zip(loss(v[l]+A[r]),l,r)]
        for _,moves in sorted(choices,key=lambda pair:pair[0])[:36]:
            if len(set(i[moves])|set(j[moves]))!=2*len(moves):continue
            tr = ids.copy()
            tr[i[moves]] += d[moves]
            tr[j[moves]] -= d[moves]
            _, b2, cov2, se2, act2 = fit(tr,b)
            x2 = residual(act2)
            if loss(x2)<loss(x)-1.e-9:
                ids, b, cov, se, actual, x = tr,b2,cov2,se2,act2,x2
                if loss(x)<best[0]:
                    best = loss(x),ids.copy(),actual,it
                break
        else:
            ids = best[1].copy()
            # Favor a small displacement to escape local minima.
            _, b, cov, se, actual = fit(ids, b)
            beta, stderr = np.split(influence(ids, b, cov, se)/scale, 2, axis=1)
            D = ((beta[:,:,None]+stderr[:,:,None]*z)/half).reshape(len(beta), -1)
            a, c = pairs.T
            q = rng.integers(len(cats), size=len(a))
            shift = (profiles[ids[c],q]-profiles[ids[a],q])*strides[q]
            u = D[ids[a]+shift]+D[ids[c]-shift]-D[ids[a]]-D[ids[c]]
            mag = np.linalg.norm(u,axis=1)
            ok = np.flatnonzero((mag>.001)&(mag<15))
            if not len(ok):break
            idx = rng.choice(ok)
            ids[a[idx]] += shift[idx]
            ids[c[idx]] -= shift[idx]
            _, b, cov,se,actual = fit(ids,b)
            x = residual(actual)
        if np.all(np.abs(best[2]-target)<=wide):break
    return best

if __name__ == '__main__':
    candidates = []
    with (HERE / 'refinement.csv').open('w',newline='') as f:
        w = csv.writer(f)
        w.writerow(['seed','steps','best_step','loss','max_abs_OR_scale_gap','printed_components','wider_components'])
        for seed in range(9101,9104):
            steps=220
            best=refine(load(),seed,steps)
            candidates.append(best)
            err = np.abs(best[2]-target)
            stat=[seed,steps,best[3],best[0],np.max(err), (err<=.0005).sum(),(err<=wide).sum()]
            print(*stat,flush=True)
            w.writerow(stat)
    _, ids, actual, _ = min(candidates,key=lambda r:r[0])
    grouped = np.column_stack([np.bincount(a,minlength=nprof) for a in [ids[:n1],ids[n1:]]])
    with (HERE/'refined.csv').open('w', newline='') as out:
        w=csv.writer(out)
        w.writerow(variables+['cases','controls'])
        for j in np.flatnonzero(grouped.sum(axis=1)):
            w.writerow([group[profiles[j,k]]['level'] for k,group in enumerate(cats)]+list(grouped[j]))
    np.savetxt(HERE/'refined_fit.csv',actual,delimiter=',',comments='',header='estimate,lower,upper')
