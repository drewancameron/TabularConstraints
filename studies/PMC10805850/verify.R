# Base R verification from individual observations expanded from the saved profiles.
input <- function(p) read.csv(p,colClasses="character",na.strings=NULL)
d <- input("inputs.csv")
target <- d[d$reference=="0",]
num <- function(x) {
    out <- as.matrix(x)
    storage.mode(out) <- "double"
    out
}
half <- function(s) {
    digits <- ifelse(grepl(".",s,fixed=TRUE),nchar(sub(".*\\.","",s)),0L)
    matrix(0.5*10^(-digits),ncol=3)
}
wald <- function(X,y) {
    m <- glm.fit(X,y,family=binomial(),control=glm.control(epsilon=1e-12,maxit=100))
    stopifnot(m$converged,!m$boundary,m$rank==ncol(X))
    p <- m$fitted.values
    b <- m$coefficients[-1]
    zse <- qnorm(.975)*sqrt(diag(solve(crossprod(X,X*(p*(1-p)))))[-1])
    exp(cbind(estimate=b,lower=b-zse,upper=b+zse))
}
cr <- read.csv("crude.csv")
for (j in seq_len(nrow(cr))) {
    r <- cr[j,]
    k <- d[d$variable==r$variable,]
    q <- k[match(c(r$reference,r$level),k$level),]
    nc <- num(q[c("cases","controls")])
    X <- cbind(1,rep(c(0,1),rowSums(nc)))
    y <- rep(c(1,0,1,0),as.vector(t(nc)))
    z <- wald(X,y)
    t0 <- q[2,c("cor","cl","cu")]
    h <- half(as.matrix(t0))
    w <- pmax(h,pmin(.02,.05*num(t0)))
    delta <- z-num(t0)
    stopifnot(max(abs(z-num(r[c("calc_or","calc_lower","calc_upper")])))<1e-8,
              (r$printed=="pass")==all(abs(delta)<=h+1e-10),
              (r$wider=="pass")==all(abs(delta)<=w+1e-10))
}
expected <- num(target[c("aor","al","au")])
h <- half(as.matrix(target[c("aor","al","au")]))
wide <- pmax(h,pmin(.02,.05*expected))
test <- function(tab,cases,controls) {
    stopifnot(all(cases>=0), all(controls>=0),all(cases==floor(cases)),all(controls==floor(controls)))
    for (j in seq_len(nrow(d))) {
        ix <- tab[[d$variable[j]]]==d$level[j]
        stopifnot(sum(cases[ix])==as.numeric(d$cases[j]),sum(controls[ix])==as.numeric(d$controls[j]))
    }
    ix <- rep(seq_len(nrow(tab)),cases+controls)
    X <- cbind(1,sapply(seq_len(nrow(target)),function(j)
        as.numeric(tab[[target$variable[j]]][ix]==target$level[j])))
    y <- rep(rep(c(1,0),length(cases)),as.vector(rbind(cases,controls)))
    stopifnot(length(y)==N,sum(y)==E)
    wald(X,y)
}
N <- 343
E <- 253
n <- as.integer(d$cases)+as.integer(d$controls)
stopifnot(all(n==c(193,150,235,108,141,82,65,55,273,70,275,68,137,206,25,159,148,11,226,117)),
          n[19]!=26,identical(which(abs(100*(0:N)/N-65.9)<=.05)-1L,226L),all(cr$wider=="pass"))
# Item score extension of the conditional outcome. The blank fifth
# fatigue cell is forced to zero if this item is complete.
items <- read.csv("items.csv")
t0 <- as.matrix(items[-1])
stopifnot(sum(t0[8,])==250,sum(t0[6,1:4])==343)
t0[6,5] <- 0
tab <- read.csv("item_profiles.csv")
stopifnot(all(tab$n>0),all(tab$n==floor(tab$n)),sum(tab$n)==N,sum(tab$n*tab$poor)==E)
for(j in setdiff(1:9,8)) {
    v <- rep(tab[[items$item[j]]],tab$n)
    stopifnot(all(tabulate(v,5)==t0[j,]))
}
part <- rowSums(tab[2:9])
stopifnot(max(part[tab$poor==0])+5<=19,min(part[tab$poor==1])+1>=20)
keep <- function(pool) matrix(TRUE,nrow(target),3)
upper <- 7
pools <- list()
out <- list()
for (file in list.files(pattern="^(fit|near|miss)_[a-z0-9]+[.]csv$")) {
    key <- sub("[.]csv$","",file)
    witness <- startsWith(key,"fit_")
    tab <- input(file)
    a <- as.numeric(tab$cases)
    b <- as.numeric(tab$controls)
    calc <- test(tab,a,b)
    pools[[key]] <- list(tab=tab,n=a+b,calc=calc)
    delta <- calc-expected
    wanted <- keep(key)
    ok <- all(abs(delta[wanted])<=wide[wanted]+1e-10)
    if(witness)stopifnot(ok)
    colnames(delta) <- c("diff_estimate","diff_lower","diff_upper")
    out[[key]] <- data.frame(pool=key,target[c("variable","level","aor","al","au")],
         calc,delta,printed=apply(abs(delta)<=h,1,all),wider=apply(abs(delta)<=wide,1,all),
         retained_pass=ok,row.names=NULL)
    cat(key,"max retained adjusted discrepancy",max(abs(delta[wanted])),"\n")
}
write.csv(do.call(rbind,out),"refits.csv",row.names=FALSE)
q <- input("range.csv")
stopifnot(identical(c(q$group,q$first,q$first_level,q$second,q$second_level),c("controls","residence","rural","traditional","yes")))
alloc <- input("reallocations.csv")
stopifnot(as.numeric(q$outer_low)==0,as.numeric(q$outer_high)==upper)
for (j in seq_len(nrow(alloc))) {
    r <- alloc[j,]
    p <- pools[[r$pool]]
    x <- scan(text=r$cases_in_pool_row_order,quiet=TRUE)
    stopifnot(startsWith(r$pool,"fit_"),length(x)==nrow(p$tab))
    ii <- p$tab[[q$first]]==q$first_level & p$tab[[q$second]]==q$second_level
    stopifnot(sum(if (q$group=="cases") x[ii] else p$n[ii]-x[ii])==as.numeric(r$intersection))
    fit <- test(p$tab,x,p$n-x)
    stopifnot(max(abs(fit-p$calc))<1e-8)
}
stopifnot(identical(sort(as.integer(alloc$intersection)),0:upper))
cat(nrow(cr),"crude results checked and",nrow(alloc),"reallocations verified.\n")
