# Run in this directory using Rscript --vanilla verify.R.
readtext <- function(path) read.csv(path,colClasses="character",check.names=FALSE)
d <- readtext("inputs.csv")
cc <- readtext("crude.csv")
ac <- readtext("adjusted.csv")
num <- function(x) matrix(as.numeric(as.matrix(x)),nrow=nrow(x))
half <- function(x) {
  v <- as.matrix(x)
  matrix(0.5 * 10^(-nchar(sub(".*\\.","",v))),nrow=nrow(v))
}
wald <- function(X,y) {
  fit <- glm.fit(X,y,family=binomial(),control=glm.control(epsilon=1e-12,maxit=100))
  stopifnot(fit$converged, !fit$boundary, fit$rank==ncol(X))
  p <- fit$fitted.values
  v <- solve(crossprod(X, X*(p*(1-p))))
  h <- qnorm(.975)*sqrt(diag(v))[-1]
  b <- fit$coefficients[-1]
  exp(cbind(or=b,lower=b-h,upper=b+h))
}
# Check all crude components by expanding counts and refitting independent GLMs.
# For each adjusted triple test the necessary inequalities in (beta, halfwidth)
# by enumerating all intersections of the seven boundary lines.
possible <- function(x,w,h) {
  A <- rbind(c(1,0),c(1,-1),c(1,1))
  A <- rbind(A,-A,c(0,-1))
  rhs <- c(log(x+w),-log(x-w),-h)
  any(combn(7,2,function(j) {
    B <- A[j,]
    if(det(B)==0) return(FALSE)
    all(A%*%solve(B,rhs[j]) <= rhs + 1e-10)
  }))
}
for (i in seq_len(nrow(cc))) {
  r <- cc[i,]
  a <- ac[i,]
  k <- subset(d,model==r$model & variable==r$variable)
  k <- k[match(c(r$reference,r$level),k$level),]
  stopifnot(all(a[c("model","variable","level","reference")]==r[c("model","variable","level","reference")]),
            all(k[2,c("cor","cl","cu")]==r[c("cor","cl","cu")]),
            all(k[2,c("aor","al","au")]==a[c("aor","al","au")]))
  cells <- num(k[c("cases","controls")])
  calc <- wald(cbind(1,rep(c(0,1),rowSums(cells))),rep(c(1,0,1,0),as.vector(t(cells))))
  stopifnot(max(abs(calc-num(r[c("calc_or","calc_lower","calc_upper")])))<1e-8)
  for (band in c("printed","wider")) {
    width <- function(v) if (band=="printed") half(v) else pmax(half(v),pmin(.02,.05*num(v)))
    t1 <- r[c("cor","cl","cu")]
    fail <- c("or","lower","upper")[abs(calc-num(t1))>width(t1)+1e-10]
    stopifnot(r[[band]] == if(length(fail)) paste(fail,collapse="+") else "pass")
    t2 <- a[c("aor","al","au")]
    x <- as.vector(num(t2))
    w <- as.vector(width(t2))
    h <- qnorm(.975)*sqrt(sum(1/cells))
    expected <- if (!possible(x,w,0)) "wald_symmetry" else if (!possible(x,w,h)) "se_bound" else "open"
    stopifnot(a[[band]]==expected)
  }
}
cat(nrow(cc),"crude refits and adjusted interval conditions verified.\n")
# Refit on expanded records, verifying all margins against the scenario.
joint <- function(tbl,rows) {
  n1 <- as.numeric(tbl$cases)
  n0 <- as.numeric(tbl$controls)
  stopifnot(all(c(n1,n0)>=0),all(c(n1,n0)==floor(c(n1,n0))))
  for(i in seq_len(nrow(rows))) {
    sel <- tbl[[rows$variable[i]]]==rows$level[i]
    stopifnot(sum(n1[sel])==as.numeric(rows$cases[i]),sum(n0[sel])==as.numeric(rows$controls[i]))
  }
  sel <- rows[rows$reference=="0",]
  design <- sapply(seq_len(nrow(sel)),function(i) as.numeric(tbl[[sel$variable[i]]]==sel$level[i]))
  calc <- wald(cbind(1,design[rep(seq_len(nrow(tbl)),n1+n0),]),
               rep(rep(c(1,0),length(n1)),as.vector(rbind(n1,n0))))
  pub <- sel[c("aor","al","au")]
  delta <- calc-num(pub)
  colnames(delta) <- c("delta_or","delta_lower","delta_upper")
  wide <- pmax(half(pub),pmin(.02,.05*num(pub)))
  data.frame(sel[c("variable","level")],pub,calc,delta,
             printed=apply(abs(delta)<=half(pub)+1e-10,1,all),
             wider=apply(abs(delta)<=wide+1e-10,1,all),
             max_wider_units=apply(abs(delta)/wide,1,max),row.names=NULL)
}
# Independently produce every allowed marginal table with three binary indicators.
profile <- as.matrix(expand.grid(c=0:1,b=0:1,a=0:1))[,3:1]
design <- cbind(1,profile)
all_tables <- function(n,a,b,c) {
  g <- expand.grid(t=0:min(a,b,c),ab=0:min(a,b),ac=0:min(a,c),bc=0:min(b,c))
  tbl <- with(g,cbind(n-a-b-c+ab+ac+bc+2*t,c-t-ac-bc,b-t-ab-bc,bc,a-t-ab-ac,ac,ab,t))
  tbl[rowSums(tbl<0)==0,]
}
pools <- all_tables(82,20,23,23)
yes <- all_tables(34,11,15,6)
no <- all_tables(48,9,8,17)
stopifnot(nrow(yes)==752,nrow(no)==990,nrow(pools)==19954)
# Vectorized floating-point check of score bounds at very fine resolution.
mask <- cbind(design,1-profile)
events <- c(34,11,15,6,23,19,28)
lo <- 0
hi <- 10
pmaxs <- exp(profile %*% log(c(3.37,6.58,.1995)))
pmins <- exp(profile %*% log(c(3.33,6.54,.1805)))
for (s in 1:32) {
  mid <- (lo+hi)/2
  odds <- outer(rep(mid,length.out=nrow(pools)),as.vector(pmaxs))
  small <- rowSums(sweep((pools*(odds/(1+odds)))%*%mask,2,events,"-")< -1e-9)>0
  lo <- ifelse(small,mid,lo)
  hi <- ifelse(small,hi,mid)
}
odds <- outer(lo,as.vector(pmins))
keep <- rowSums(sweep((pools*(odds/(1+odds)))%*%mask,2,events,"-")>1e-9)==0
pools <- pools[keep,]
kept <- read.csv("candidates.csv",check.names=FALSE)
stopifnot(nrow(pools)==3)
records <- read.csv("allocations.csv")
d1 <- subset(d,model=="isolation")
key <- data.frame(residence=ifelse(profile[,1]==1,"lt5","ge5"),
                  barriers=ifelse(profile[,2]==1,"yes","no"),
                  interest=ifelse(profile[,3]==1,"yes","no"))
fits <- list()
for(i in 1:3) {
  n <- as.numeric(kept[i,2:9])
  stopifnot(sum(rowSums(sweep(pools,2,n,"-")!=0)==0)==1)
  split <- yes[rowSums(sweep(yes,2,n,"-")>0)==0,]
  stopifnot(nrow(split)==kept$splits[i])
  fit <- joint(data.frame(key,cases=split[1,],controls=n-split[1,]),d1)
  stopifnot(all(fit$wider)==(i==2),!all(fit$printed))
  if (i==2) {
    stopifnot(setequal(apply(split,1,paste,collapse=","),apply(records[,3:10],1,paste,collapse=",")))
    write.csv(fit,"refits.csv",row.names=FALSE)
  }
}
# Table 1 margins on both outcomes can also be retained. Fix 15 respondents
# with both outcomes for this extension, with the following lonely pooled counts.
q <- c(5,5,10,4,4,2,0,0)
stopifnot(all(q%*%design==c(30,6,14,11)))
for (i in seq_len(nrow(records))) {
  u <- as.numeric(records[i,3:10])
  v <- as.numeric(records[i,11:18])
  stopifnot(all(u+v==as.numeric(kept[2,2:9])),
            sum(u[profile[,1]*profile[,2]==1])==records$overlap[i],
            sum(pmax(q-v,0))<=15,sum(pmin(q,u))>=15,all(joint(data.frame(key,cases=u,controls=v),d1)$wider))
}
# Other final terms in Table 1. For one indicator at a time assign its
# positives across the four joint-outcome cells of sizes 15, 19, 15 and 33.
t <- c(17,19,9,24)
l <- c(16,20,10,24)
n <- c(31,38,15,45)
stopifnot(all(pmax(0,t-19,l-15,t+l-n)<=pmin(15,t,l,33-n+t+l)))
stopifnot(setequal(records$overlap,0:5),nrow(records)==158)
print(table(records$overlap))
cat("Enumeration and every saved isolation allocation verified.\n")
