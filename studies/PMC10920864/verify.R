# Independent R check. For ordinary logit, relax outcome splits entirely:
# check all pooled tables with the pooled one-way margins.
r <- read.csv("inputs.csv")
d <- r[r$reference==0,]
stopifnot(all(r$cases[r$reference==1]+d$cases==50),
          all(r$controls[r$reference==1]+d$controls==50),
          all(d$cases==c(19,26,18)),all(d$controls==c(5,6,7)),
          sqrt(prod(c(d$al[3],d$au[3])+.0005))<d$aor[3]-.0005)
P <- as.matrix(expand.grid(gout=0:1,liver=0:1,eye=0:1))[,3:1]
eta <- P%*%log(d$aor)
Plo <- as.vector(P%*%log(d$aor-.02))
Phi <- as.vector(P%*%log(d$aor+.02))
tables <- function(x) {
  n <- x[1]; e <- x[2]; l <- x[3]; g <- x[4]
  f <- as.matrix(expand.grid(a=0:min(e,l,g),b=0:min(e,l),c=0:min(e,g),d=0:min(l,g)))
  z <- cbind(g-rowSums(f[,c(1,3,4)]),l-rowSums(f[,c(1,2,4)]),f[,4],
             e-rowSums(f[,1:3]),f[,3],f[,2],f[,1])
  z <- cbind(n-rowSums(z),z)
  z[rowSums(z<0)==0,,drop=FALSE]
}
# Counts must give a common intercept. Independently bound each of four
# intercept solutions at the two slope corners. A disjoint pair excludes a fit.
root <- function(n,offset,target) {
  l <- rep(-12,nrow(n)); h <- rep(12,nrow(n))
  for(k in 1:22) {
    mid <- (h+l)/2
    low <- rowSums(n*plogis(outer(mid,offset,"+")))<target
    l[low] <- mid[low]; h[!low] <- mid[!low]
  }
  list(l=l,h=h)
}
s <- read.csv("ordinary.csv")
stopifnot(nrow(s)==37,all(s$or_pools==0),sum(s$score_survivors)==2,
          sum(s$controls==50)==5, sum(s$controls==49)==32, !anyDuplicated(s[,1:7]))
refitted <- 0
for(i in seq_len(nrow(s))) {
  y <- c(s$cases[i],d$cases-c(s$removed_eye[i],0,s$removed_gout[i]))
  u <- c(s$controls[i],d$controls-as.numeric(s[i,5:7]))
  stopifnot(nrow(tables(y))==s$case_tables[i],nrow(tables(u))==s$control_tables[i],
            s$allocations[i]==s$case_tables[i]*s$control_tables[i])
  n <- tables(y+u)
  nr <- nrow(n)
  lo <- rep(-12,nr); hi <- rep(12,nr)
  for(j in c(2:4,1)) {
    sel <- if(j==1) 1:8 else which(P[,j-1]==1)
    a <- root(n[,sel,drop=FALSE],Phi[sel],y[j])$l
    b <- root(n[,sel,drop=FALSE],Plo[sel],y[j])$h
    lo <- pmax(lo,a); hi <- pmin(hi,b)
    keep <- lo<=hi+1e-7
    if(!any(keep)) break
    lo <- lo[keep]; hi <- hi[keep]; n <- n[keep,,drop=FALSE]
  }

  if(any(keep)) for(h in seq_len(nrow(n))) {
    refitted <- refitted+1
    x <- cbind(1,P)
    b <- c(-2,log(d$aor))
    for(k in 1:20) {
      p <- plogis(as.vector(x%*%b))
      v <- solve(crossprod(x,x*(n[h,]*p*(1-p))))
      b <- b + as.vector(v%*%(y-crossprod(x,n[h,]*p)))
    }
    stopifnot(max(abs(y-crossprod(x,n[h,]*p)))<1e-8,
              max(abs(exp(b[-1])-d$aor))>.02)
  }
}
cat("All 37 ordinary scenarios excluded after intercept bounds and",refitted,"relaxed refits.\n")
saved <- read.csv("survivors.csv")
for(i in seq_len(nrow(saved))) {
  n <- as.numeric(saved[i,8:15])
  target <- c(49,d$cases-c(saved$removed_eye[i],0,saved$removed_gout[i]))
  x <- cbind(1,P)
  b <- c(-2,log(d$aor))
  for(j in 1:20) {
    p <- plogis(as.vector(x%*%b))
    v <- solve(crossprod(x,x*(n*p*(1-p))))
    b <- b + as.vector(v%*%(target-crossprod(x,n*p)))
  }
  stopifnot(abs(max(abs(exp(b[-1])-d$aor))-saved$max_or_gap[i])<1e-8,
            max(abs(exp(b[-1])-d$aor))>.02)
}
# Paired proof. Evaluate all 27 difference vectors and all 8 slope corners.
b <- as.matrix(expand.grid(lapply(d$aor,function(x) log(x+c(-.02,.02)))))
D <- unique(do.call(rbind,lapply(1:8,function(i)sweep(P,2,P[i,],"-"))))
R <- D%*%t(b)
q <- as.vector(D%*%c(-.023,.053,-.0085))
edge <- apply(q*(2*plogis(R)-1),1,min)
z <- ifelse(apply(R,1,min)*apply(R,1,max)<=0,0,apply(abs(R),1,min))
major <- .023+.021*D[,1]^2+.010*D[,3]^2+edge
upper <- dlogis(z)*as.vector(D%*%c(.52,1,.41))^2
slack <- major-upper
stopifnot(nrow(D)==27,all(slack>.0009),
          max(abs(sort(slack)-sort(read.csv("paired.csv")$slack)))<1e-10)
bound <- .023*50+.021*24+.010*25-.023*13+.053*21-.0085*10
need <- (2*qnorm(.975)/log((d$au[2]+.02)/(d$al[2]-.02)))^2
stopifnot(bound<need)
cat("Paired information at most",bound,"versus at least",need,"required.\n")
