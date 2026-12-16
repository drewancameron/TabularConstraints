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
stopifnot(all(as.numeric(d$cases)+as.numeric(d$controls)==
            c(151,43,32,76,100,36,14,171,55,24,143,59,126,57,18,25)))
fit <- joint(readtext("closest.csv"),d)
stopifnot(abs(max(fit$max_wider_units)-min(read.csv("runs.csv")$max_wider_units))<1e-7)
for(path in c("refined.csv","combination.csv")){
  chk <- joint(readtext(path),d)
  stopifnot(max(abs(chk$or-fit$or))<1e-8)
}
fit <- joint(readtext("restarted.csv"),d)
e <- as.matrix(fit[c("delta_or","delta_lower","delta_upper")])
w <- pmax(.005,pmin(.02,.05*num(fit[c("aor","al","au")])))
stopifnot(abs(max(fit$max_wider_units)-min(read.csv("restarts.csv")$max_wider_units))<1e-7,
          sum(abs(e)>w)==21)
write.csv(fit,"refits.csv",row.names=FALSE)
print(fit)

source("points/check.R")
