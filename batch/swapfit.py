"""Sparse within-outcome exchanges for independent categorical logistic main effects.

Adapted from studies/PMC11616239/conditional.py. Profile indices encode combinations
of factor levels in mixed radix. Only the required design rows need to be materialized.
"""
from statistics import NormalDist
import numpy as np
from scipy.special import expit

z=NormalDist().inv_cdf(.975)


class SwapFit:
    def __init__(self,groups,stride,design,Y,target,tol,matches):
        self.groups=groups
        self.stride=stride
        self.design=design
        self.Y=Y
        self.target=target
        self.tol=tol
        self.matches=matches
        self.sizes=np.array([len(g) for g in groups])
        assert all(sum(int(r["cases"]) for r in g)==Y[0] for g in groups)
        assert len(set(sum(int(r["controls"]) for r in g) for g in groups))==1
        assert target.shape==tol.shape==(3,len(Y)-1)

    def level(self,profile,k):
        return profile//self.stride[k] % self.sizes[k]

    def initial(self,rng):
        # Cases precede controls. Each array entry identifies a predictor profile.
        groups,stride=self.groups,self.stride
        return np.concatenate([sum(rng.permutation(np.repeat(np.arange(len(g)),
                               [int(r[k]) for r in g]))*s for g,s in zip(groups,stride))
                               for k in ('cases','controls')])


    def fit(self,profile,b):
        design=self.design(profile)
        for _ in range(30):
            p=expit(design@b)
            w=p*(1-p)
            V=np.linalg.inv(design.T@(w[:,None]*design))
            delta=V@(self.Y-design.T@p)
            if abs(delta).max()<1e-11: break
            b=b+delta/max(1.,abs(delta).max()/2)
        else: raise ValueError("No convergence")
        se=np.sqrt(V.diagonal()[1:])
        theta=np.stack((b[1:],b[1:]-z*se,b[1:]+z*se))
        # Derivatives per profile count, holding X'y fixed.
        B=-(design@V)[:,1:]**2/(2*se)
        U=design.T@(B*(w*(1-2*p))[:,None])
        def influence(ii):
            x=self.design(ii)
            prob=expit(x@b)[:,None]
            S=x@V
            A=S[:,1:]
            db=-prob*A
            dse=-prob*((1-prob)*A**2/(2*se)+S@U)
            return np.stack((db, db-z*dse, db+z*dse),axis=1)
        return b,theta,influence


    def optimize(self,profile,b,rng,exponent,budget,batch,compound):
        target,tol,stride=self.target,self.tol,self.stride
        n=self.Y[0]
        b,theta,influence=self.fit(profile,b)
        scale=(target/tol)**exponent
        centre=np.log(target)
        width=.7 * scale * tol / target
        def loss(error):
            return np.sum(np.maximum(0,abs(error)-width)**2 + .04*error**2,axis=(-1,-2))
        stalled=0
        for _ in range(budget):
            r=(centre-theta)*scale
            score=loss(r)
            i=rng.integers(len(profile),size=batch)
            j=rng.integers(0,np.where(i<n,n,len(profile)-n))+np.where(i<n,0,n)
            k=rng.integers(len(self.groups),size=batch)
            delta=(self.level(profile[j],k)-self.level(profile[i],k))*stride[k]
            keep=(delta!=0)&(profile[i]+delta!=profile[j])
            i,j,delta=i[keep],j[keep],delta[keep]
            u=profile[i]+delta
            v=profile[j]-delta
            names,index=np.unique(np.r_[profile,u,v],return_inverse=True)
            A=influence(names)*scale
            idx=index[:len(profile)]
            a,c=np.split(index[len(profile):],2)
            J=A[a]+A[c]-A[idx[i]]-A[idx[j]]
            scores=loss(r-J)
            moves=[(scores[q], [q]) for q in np.argsort(scores)[:5]]
            if compound and len(i)>=192:
                # Try pairs of disjoint swaps with complementary local influence.
                q1=rng.choice(len(i),size=192,replace=False)
                norms=np.sum(J*J,axis=(-1,-2))
                err=(r-J[q1]).reshape(len(q1),-1)
                pair_err=norms[None,:]+np.sum(err*err,axis=1)[:,None]-2*err@J.reshape(len(i),-1).T
                subset=np.argpartition(pair_err.ravel(),80)[:80]
                x,y=np.unravel_index(subset,pair_err.shape)
                x=q1[x]
                d=loss(r-J[x]-J[y])
                for a in np.argsort(d):
                    many=[x[a],y[a]]
                    if len(set(i[many])|set(j[many]))==4: moves.append((d[a],many))
                    if len(moves)==15: break
            for _,m in sorted(moves,key=lambda z:z[0]):
                trial=profile.copy()
                trial[i[m]],trial[j[m]]=u[m],v[m]
                try: new,theta2,inf=self.fit(trial,b)
                except (ValueError,np.linalg.LinAlgError): continue
                if loss((centre-theta2)*scale)<score-1e-11:
                    profile,b,theta,influence=trial,new,theta2,inf
                    stalled=0
                    break
            else:
                stalled+=1
                if stalled>=10: break
            if self.matches(theta): break
        return profile,b,theta
