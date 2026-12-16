# Independent direct checks using base R. Run in this directory.
d <- read.csv("inputs.csv", colClasses="character")
d$cases <- as.integer(d$cases)
d$controls <- as.integer(d$controls)
d$reference <- as.integer(d$reference)
vars <- unique(d$variable)
a <- d[d$reference==0,]
crude <- read.csv("crude.csv")
adj <- read.csv("adjusted.csv")
stopifnot(all(crude$level==a$level), all(adj$level==a$level))
z <- qnorm(.975)
width <- function(x,wide) {
  half <- 0.5*10^(-nchar(sub("^.*\\.","",x)))
  if (wide) pmax(half,pmin(.02,.05*as.numeric(x))) else half
}
target <- function(i,adjust=FALSE) {
  k <- if (adjust) c("aor","al","au") else c("cor","cl","cu")
  unlist(a[i,k],use.names=FALSE)
}
checkSE <- function(t,s,wide) {
  b <- width(t,wide)
  L <- log(as.numeric(t)-b)
  U <- log(as.numeric(t)+b)
  # Intersect all admissible SE ranges (log OR common to all 3).
  lo <- max(0,(L[3]-U[2])/(2*z),(L[1]-U[2])/z,(L[3]-U[1])/z)
  hi <- min((U[3]-L[2])/(2*z),(U[1]-L[2])/z,(U[3]-L[1])/z)
  if (hi<lo-1e-10) "wald_symmetry" else if (hi<s-1e-10) "se_bound" else "open"
}
for (i in seq_len(nrow(a))) {
  b <- rbind(d[d$variable==a$variable[i]&d$reference==1,],a[i,])
  y <- rep(c(1,0,1,0),as.vector(rbind(b$cases,b$controls)))
  indicator <- rep(0:1,b$cases+b$controls)
  m <- glm(y~indicator,
           family=binomial(),control=glm.control(epsilon=1e-13))
  s <- sqrt(vcov(m)[2,2])
  value <- exp(coef(m)[2]+c(0,-z,z)*s)
  stopifnot(m$converged, abs(value-unlist(crude[i,c("calc_or","calc_lower","calc_upper")]))<2e-5,
            abs(s-adj$min_se[i])<2e-7)
  for (tag in c("printed","wider")) {
    t <- target(i)
    fail <- c("or","lower","upper")[abs(value-as.numeric(t))>width(t,tag=="wider")+1e-10]
    stopifnot(crude[i,tag]==(if (length(fail)) paste(fail,collapse="+") else "pass"),
              adj[i,tag]==checkSE(target(i,TRUE),s,tag=="wider"))
  }
}
cat("Verified",nrow(a),"crude triples and adjusted interval conditions in both bands.\n")

# Figures 1–3, abstract, and Tables 1–3. The current measurements can be
# assigned within outcome groups independently of discharge measurements.
N <- 187+112+57-9-28-1
event <- 112L
roundset <- function(p) which(abs(100*(0:N)/N-p)<=.05+1e-12)-1L
stopifnot(N==318,length(roundset(35.2))==1,roundset(35.2)==event,
          vapply(c(3.8,22.0,74.2,4.1,20.1,75.8,6.6,28.6),roundset,integer(1))==
            c(12,70,236,13,64,241,21,91))
# One possible 3x3 cross-tabulation supporting both event definitions, no edema-only cases.
current <- matrix(c(4,0,8, 0,43,27, 9,21,206),nrow=3,byrow=TRUE)
stopifnot(rowSums(current)==c(12,70,236),colSums(current)==c(13,64,241),
          sum(current[1,])+sum(current[-1,1])==21,sum(current[2:3,2:3])-206==91)
descriptive <- c(160,158,38,84,122,51,23,76,242,268,30,20,92,68,158,
                 235,83,33,285,204,114,65,66,60,65,62)
stopifnot(d$cases+d$controls==descriptive,
          sum(d$cases[d$variable=="wealth"])==206, sum(d$controls[d$variable=="wealth"])==112)

# All four wealth contrasts share the richest group. For every possible number
# of its cases, filter each other group separately before taking a product.
wealth <- d$variable=="wealth"
n <- descriptive[wealth]
ids <- which(a$variable=="wealth")
survivors <- function(wide) {
  all <- list()
  for (y5 in seq_len(n[5]-1)) {
    possible <- vector("list",4)
    for (i in 1:4) {
      y <- seq_len(n[i]-1)
      s <- sqrt(1/y + 1/(n[i]-y) + 1/y5 + 1/(n[5]-y5))
      or <- y*(n[5]-y5)/((n[i]-y)*y5)
      t <- target(ids[i])
      delta <- sweep(cbind(or,or*exp(-z*s),or*exp(z*s)),2,as.numeric(t),"-")
      possible[[i]] <- y[apply(sweep(abs(delta),2,width(t,wide),"-")<=1e-10,1,all)]
    }
    if (any(lengths(possible)==0)) next
    g <- cbind(expand.grid(possible),y5)
    all[[length(all)+1]] <- g[rowSums(g)==event,,drop=FALSE]
  }
  do.call(rbind,all)
}
for (wide in c(FALSE,TRUE)) {
  s <- survivors(wide)
  stopifnot(nrow(s)==1,as.numeric(s[1,])==d$controls[wealth])
}
# Conditional reversal of Yes and No in wealth only.
d[wealth,c("cases","controls")] <- d[wealth,c("controls","cases")]
pools <- c("conditional_fit","conditional_zero")
overlap_levels <- function(p) p$age=="lt24" & p$diarrhea=="yes"
attain <- 0:34

# Verify every original profile table and each reallocation with a fresh
# person-level GLM. The outcome totals in every predictor category are fixed,
# so each crude fit only needs computing once.
for (v in vars) {
  u <- d[d$variable==v,]
  stopifnot(sum(u$cases)==event,sum(u$controls)==N-event)
}
a <- d[d$reference==0,]
report <- function(calc,adjusted,allocation) {
  t <- t(vapply(seq_len(nrow(a)),function(i) target(i,adjusted),character(3)))
  wide <- matrix(width(as.vector(t),TRUE),ncol=3)
  half <- matrix(width(as.vector(t),FALSE),ncol=3)
  delta <- calc-matrix(as.numeric(t),ncol=3)
  stopifnot(abs(delta)<=wide+1e-10)
  data.frame(allocation=allocation,model=if(adjusted) "adjusted" else "crude",
             variable=a$variable,level=a$level,or=t[,1],lower=t[,2],upper=t[,3],
             calc_or=calc[,1],calc_lower=calc[,2],calc_upper=calc[,3],
             delta_or=delta[,1],delta_lower=delta[,2],delta_upper=delta[,3],
             max_printed_units=apply(abs(delta)/half,1,max),
             max_wider_units=apply(abs(delta)/wide,1,max))
}
triple <- function(b,s) cbind(exp(b),exp(b-z*s),exp(b+z*s))
direct <- t(vapply(seq_len(nrow(a)),function(i) {
  ref <- d[d$variable==a$variable[i]&d$reference==1,]
  w <- c(a$cases[i],a$controls[i],ref$cases,ref$controls)
  triple(log(w[1]*w[4]/(w[2]*w[3])),sqrt(sum(1/w)))
},numeric(3)))
results <- list(report(direct,FALSE,"all"))
refit <- function(p,y,k=NULL) {
  n <- p$cases+p$controls
  stopifnot(sum(y)==event,sum(n)==N,all(y==as.integer(y)),all(y>=0 & y<=n),
            all(p$cases>=0),all(p$controls>=0),all(n==as.integer(n)))
  for (i in seq_len(nrow(d))) {
    which_level <- p[[d$variable[i]]]==d$level[i]
    stopifnot(sum(y[which_level])==d$cases[i], sum((n-y)[which_level])==d$controls[i])
  }
  if (!is.null(k)) stopifnot(sum(y[overlap_levels(p)])==k)
  rows <- rep(seq_len(nrow(p)),times=n)
  data <- p[rows,]
  cases <- rep(c(1,0),nrow(p))
  response <- rep(cases,times=as.vector(rbind(y,n-y)))
  indicators <- vapply(seq_len(nrow(a)),
        function(i) as.integer(data[[a$variable[i]]]==a$level[i]),integer(N))
  fit <- glm(response~indicators,family=binomial(),control=glm.control(epsilon=1e-13))
  stopifnot(fit$converged,fit$rank==nrow(a)+1,all(is.finite(coef(fit))))
  X <- model.matrix(fit)
  prob <- fitted(fit)
  V <- solve(crossprod(X,prob*(1-prob)*X))
  stopifnot(max(abs(crossprod(X,response-prob)))<1e-7, max(abs(V-vcov(fit)))<1e-6)
  triple(coef(fit)[-1],sqrt(diag(V)[-1]))
}
assignments <- read.csv("overlap.csv")
stopifnot(identical(sort(assignments$intersection),attain),all(assignments$pool %in% pools))
for (name in pools) {
  p <- read.csv(paste0(name,".csv"))
  calc <- refit(p,p$cases)
  results[[length(results)+1]] <- report(calc,TRUE,name)
  for (i in which(assignments$pool==name)) {
    y <- scan(text=assignments$cases_in_pool_row_order[i],quiet=TRUE)
    stopifnot(length(y)==nrow(p))
    changed <- refit(p,y,assignments$intersection[i])
    stopifnot(max(abs(changed-calc))<1e-7)
  }
}
out <- do.call(rbind,results)
write.csv(out,"refits.csv",row.names=FALSE)
print(out[which.max(out$max_wider_units),],digits=9)
cat("Verified all",length(attain),"overlaps from",min(attain),"through",max(attain),"inclusive.\n")
