# Refit each saved allocation on one row per respondent.
d <- read.csv("inputs.csv")
a <- read.csv("allocations.csv")
s <- read.csv("enumeration.csv")
expect <- as.matrix(d[d$reference==0,c("aor","al","au")])
P <- as.matrix(expand.grid(lab=0:1,rx=0:1,nonsevere=0:1,severe=0:1))[,4:1]
stopifnot(!anyDuplicated(a), all(a$width==.02), nrow(a)==sum(s$allocations))
N <- as.matrix(a[,5:20])
Y <- as.matrix(a[,21:36])
stopifnot(all(N>=Y),all(Y>=0),all(N==round(N)),all(Y==round(Y)),
          all(rowSums(Y)==132),all(rowSums(N-Y)==156),
          all(rowSums(Y[,13:16])==a$overlap_cases),
          all(rowSums((N-Y)[,13:16])==a$overlap_controls))
for(i in 1:4) for(j in 0:1) {
  r <- d[2*i-1+j,]
  cols <- P[,i]==j
  stopifnot(all(rowSums(Y[,cols])==r$cases),all(rowSums((N-Y)[,cols])==r$controls))
}
stopifnot(132+5==137,156+3==159,137+159==296)
for(k in seq_len(nrow(s))){
  sub <- which(a$variance==s$variance[k] & a$width==s$width[k])
  stopifnot(length(sub)==s$allocations[k],
            nrow(unique(N[sub,,drop=FALSE]))==s$joint_pools[k])
}
refit <- function(i) {
  x <- cbind(1,P[rep(1:16,N[i,]),])
  y <- rep(rep(1:0,16),as.vector(rbind(Y[i,],N[i,]-Y[i,])))
  fit <- glm.fit(x,y,family=binomial(),control=glm.control(epsilon=1e-13))
  stopifnot(fit$converged,fit$rank==5L,!fit$boundary)
  p <- fit$fitted.values
  bread <- solve(crossprod(x,x*(p*(1-p))))
  meat <- crossprod(x*(y-p))
  multiplier <- if(a$variance[i]=="stata") 288/287 else 1
  se <- sqrt(diag(bread%*%meat%*%bread*multiplier))[-1]
  b <- fit$coefficients[-1]
  calc <- exp(cbind(b,b-qnorm(.975)*se,b+qnorm(.975)*se))
  stopifnot(all(abs(calc-expect)<=a$width[i]),max(abs(calc-expect))>.005)
  as.vector(calc)
}
fits <- t(vapply(seq_len(nrow(a)),refit,numeric(12)))
gap <- apply(abs(sweep(fits,2,as.vector(expect))),1,max)
groups <- split(seq_len(nrow(a)),list(a$variance,a$overlap_cases,a$overlap_controls),drop=TRUE)
counts <- do.call(rbind,lapply(groups,function(ii){
  k <- ii[which.min(gap[ii])]
  data.frame(a[k,1:4],allocations=length(ii),row_index=k,max_gap=gap[k])
}))
write.csv(counts,"overlap.csv",row.names=FALSE)
selected <- do.call(rbind,lapply(counts$row_index,function(i){
  calc <- matrix(fits[i,],4,3)
  diff <- calc-expect
  data.frame(variance=a$variance[i],row_index=i,variable=d$variable[d$reference==0],expect,
             estimate=calc[,1],lower=calc[,2],upper=calc[,3],
             delta_or=diff[,1],delta_lower=diff[,2],delta_upper=diff[,3])
}))
write.csv(selected,"refits.csv",row.names=FALSE)
cat("All",nrow(a),"allocations verified. Smallest maximum gap by covariance\n")
print(tapply(gap,a$variance,min))
