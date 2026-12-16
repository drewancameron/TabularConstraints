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
linked <- read.csv("linked.csv")
counts <- read.csv("counts.csv")
stopifnot(all(as.numeric(d$cases)+as.numeric(d$controls)==counts$t3_n),
          all(counts$gap==counts$t3_n-linked$n),
          all(which(counts$gap!=0)==c(7,11,19,20)))
# Enumerate each finite table on the linked totals independently of reconcile.py.
splits <- read.csv("splits.csv")
matches <- readtext("matches.csv")
for (key in splits$scenario) {
  var <- sub("_reversed","",key)
  target <- d[d$variable==var & d$reference=="0",c("cor","cl","cu")]
  ns <- linked$n[linked$variable==var]
  if(key=="previous_reversed") ns <- rev(ns)
  a <- as.matrix(expand.grid(lapply(ns[-length(ns)],function(n) 0:min(n,109))))
  a <- cbind(a,109-rowSums(a))
  b <- sweep(-a,2,ns,"+")
  feasible <- rowSums(a<0 | b<0)==0
  valid <- rowSums(a<=0 | b<=0)==0
  expect <- splits[splits$scenario==key,]
  stopifnot(sum(feasible)==expect$splits,sum(valid)==expect$finite)
  a <- a[valid,]
  b <- b[valid,]
  ref <- ncol(a)
  w <- p <- rep(TRUE,nrow(a))
  for (j in seq_len(ref-1)) {
    ratio <- a[,j]*b[,ref]/(b[,j]*a[,ref])
    h <- qnorm(.975)*sqrt(1/a[,j]+1/b[,j]+1/a[,ref]+1/b[,ref])
    delta <- abs(sweep(cbind(ratio,ratio*exp(-h),ratio*exp(h)),2,num(target)[j,],"-"))
    p <- p & apply(delta<=.005,1,all)
    w <- w & apply(delta<=.02,1,all)
  }
  stopifnot(sum(p)==expect$printed,sum(w)==expect$wider)
  if(any(w)) {
    hit <- matches[matches$scenario==key,]
    stopifnot(paste(a[w,],collapse="|")==hit$cases,paste(b[w,],collapse="|")==hit$controls)
  }
}
cat("Linked margins and every conditional split count verified.\n")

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

# Narrower check only, while preserving the literal d above.
hyp <- d
for(i in seq_len(nrow(matches))) {
  v <- sub("_reversed","",matches$scenario[i])
  hyp$cases[hyp$variable==v] <- strsplit(matches$cases[i],"|",fixed=TRUE)[[1]]
  hyp$controls[hyp$variable==v] <- strsplit(matches$controls[i],"|",fixed=TRUE)[[1]]
}
for(i in seq_len(nrow(cc))) {
  r <- cc[i,]
  k <- hyp[hyp$variable==r$variable,]
  cells <- num(k[match(c(r$reference,r$level),k$level),c("cases","controls")])
  x <- wald(cbind(1,rep(c(0,1),rowSums(cells))),rep(c(1,0,1,0),as.vector(t(cells))))
  err <- abs(x-num(r[c("cor","cl","cu")]))
  if (r$variable=="support" && r$level=="poor") err[3] <- NA
  stopifnot(max(err,na.rm=TRUE)<=.005+1e-10)
}
keep <- function(fit) {
  delta <- as.matrix(fit[c("delta_or","delta_lower","delta_upper")])
  bands <- pmax(.005,pmin(.02,.05*num(fit[c("aor","al","au")])))
  delta[fit$variable=="gravidity" & fit$level=="1",1] <- 0
  a <- abs(delta)/bands
  fit$retained_wider <- apply(a,1,max)<=1
  fit$retained_max_wider_units <- apply(a,1,max)
  fit
}
initial <- keep(joint(readtext("conditional_best.csv"),hyp))
stopifnot(abs(max(initial$retained_max_wider_units)-min(read.csv("conditional_runs.csv")$max_wider_units))<1e-7)
tbl <- readtext("focused_best.csv")
fit <- keep(joint(tbl,hyp))
stopifnot(all(fit$retained_wider),abs(max(fit$retained_max_wider_units)-min(read.csv("focused_runs.csv")$max_wider_units))<1e-7)
write.csv(fit,"conditional_refits.csv",row.names=FALSE)
read_overlap <- function(name,csv) {
  tbl <- readtext(paste0(name,".csv"))
  refit <- keep(joint(tbl,hyp))
  stopifnot(all(refit$retained_wider))
  ov <- read.csv(csv)
  total <- as.numeric(tbl$cases)+as.numeric(tbl$controls)
  both <- tbl$intention=="unintended" & tbl$previous=="yes"
  for(i in seq_len(nrow(ov))) {
    tbl$cases <- scan(text=ov$cases_in_pool_row_order[i],quiet=TRUE)
    tbl$controls <- total-tbl$cases
    check <- keep(joint(tbl,hyp))
    stopifnot(all(check$retained_wider),sum(tbl$cases[both])==ov$overlap[i],
              max(abs(check$or-refit$or))<1e-8)
  }
  cat(name,nrow(ov),"allocations verified.\n")
  list(rows=ov$overlap,fit=data.frame(pool=name,refit))
}
first <- read_overlap("focused_best","overlaps.csv")
low <- read_overlap("extreme_13","overlaps_extreme_13.csv")
high <- read_overlap("polished","overlaps_polished.csv")
stopifnot(setequal(first$rows,16:50),setequal(low$rows,13:47),setequal(high$rows,23:58),
          setequal(c(low$rows,high$rows),13:58))
write.csv(rbind(low$fit,high$fit),"endpoint_refits.csv",row.names=FALSE)
for(path in c("upper_miss","extreme_best","large_best","narrow_best")) {
  if(file.exists(paste0(path,".csv"))) {
    res <- keep(joint(readtext(paste0(path,".csv")),hyp))
    cat(path,"maximum wider units",max(res$retained_max_wider_units),"\n")
  }
}
for(path in list.files(pattern="^large_[0-9]+[.]csv$")) {
  tbl <- readtext(path)
  stopifnot(all(keep(joint(tbl,hyp))$retained_wider),
            sum(as.numeric(tbl$cases[tbl$intention=="unintended" & tbl$previous=="yes"]))==
              as.integer(sub(".csv","",sub("large_","",path))))
}
cat("All 46 conditional overlaps verified.\n")
for(name in c("extreme_13","polished","narrow_best")) {
  tbl <- readtext(paste0(name,".csv"))
  both <- tbl$intention=="unintended" & tbl$previous=="yes"
  stopifnot(all(keep(joint(tbl,hyp))$retained_wider),
            sum(as.numeric(tbl$cases[both]))==if(name=="extreme_13") 13 else 58)
}
