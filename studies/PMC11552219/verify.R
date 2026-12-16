# Run in this study directory. No search or random seeds.
raw <- read.csv("inputs.csv",colClasses="character")
rows <- raw[raw$reference=="0",]
calc <- function(a,b,c,d) {
    X <- cbind(1,rep(c(1,0),c(a+b,c+d)))
    y <- rep(c(1,0,1,0),c(a,b,c,d))
    mod <- glm.fit(X,y,family=binomial(),control=glm.control(epsilon=1e-12))
    p <- mod$fitted.values
    stopifnot(mod$converged,mod$rank==2)
    se <- sqrt(solve(crossprod(X,X*(p*(1-p))))[2,2])
    exp(mod$coefficients[2]+c(0,-1,1)*qnorm(.975)*se)
}
bands <- function(s) {
    h <- ifelse(grepl(".",s,fixed=TRUE),0.5*10^(-nchar(sub(".*\\.","",s))),0.5)
    rbind(printed=h,wider=pmax(h,pmin(.02,.05*as.numeric(s))))
}
cr <- read.csv("crude.csv")
out <- list()
for (j in 1:4) {
    r <- rows[j,]
    t <- raw[raw$variable==r$variable,]
    s <- unlist(r[c("cor","cl","cu")])
    a <- as.integer(t$cases[1])
    b <- as.integer(t$controls[1])
    c0 <- as.integer(t$cases[2])
    d <- as.integer(t$controls[2])
    # Construct an admissible log-Wald triple for each row in isolation.
    # This checks the necessary condition only, without asserting a joint fit.
    v0 <- unlist(r[c("aor","al","au")])
    x <- as.numeric(r$aor)
    hi <- as.numeric(r$au)
    lo <- x^2/hi
    stopifnot(all(abs(c(x,lo,hi)-as.numeric(v0))<=bands(v0)[1,]),
              log(hi/x)/qnorm(.975)>=sqrt(sum(1/c(a,b,c0,d))))
    for (reverse in c(FALSE,TRUE)) {
        v <- if(reverse) calc(c0,d,a,b) else calc(a,b,c0,d)
        if(!reverse) stopifnot(max(abs(v-as.numeric(cr[j,c("calc_or","calc_lower","calc_upper")])))<1e-8)
        del <- v-as.numeric(s)
        ok <- apply(bands(s),1,function(z) all(abs(del)<=z+1e-10))
        if(!reverse) stopifnot(all(ok==(unlist(cr[j,c("printed","wider")])=="pass")))
        out[[length(out)+1]] <- data.frame(variable=r$variable,reverse,estimate=v[1],
            lower=v[2],upper=v[3],diff_estimate=del[1],diff_lower=del[2],diff_upper=del[3],
            printed=ok[1],wider=ok[2],row.names=NULL)
    }
}
print(checks <- do.call(rbind,out))
write.csv(checks,"directions.csv",row.names=FALSE)
stopifnot(!any(checks$wider[checks$variable=="bb"]))
# Tables 2, 3 and 5
tr <- read.csv("treatments.csv")
typ <- setNames(tr$n[tr$block=="type"],tr$category[tr$block=="type"])
drug <- tr$n[tr$block=="drugs"]
stopifnot(sum(drug)==240,sum(typ)==241, sum(typ[grep("alone",names(typ))])==118,
          sum(typ[grep("CCB",names(typ))])==146,drug[1]==95,
          sum(typ[grep("alone",names(typ))])-typ["BB_alone"]==116,
          240-sum(typ[grep("alone",names(typ))])+typ["BB_alone"]==124)
stopifnot(as.integer(rows$cases)+as.integer(rows$controls)==c(146,8,154,146),
          colSums(matrix(as.integer(raw$cases),2))==57,
          colSums(matrix(as.integer(raw$controls),2))==c(182,183,183,182))
# Adjusted score certificate. Each case cell is fixed. Vary noncase
# cells over all residual completions or complete-case exclusions.
target <- rows$aor
low <- as.numeric(target)-bands(target)[2,]
high <- as.numeric(target)+bands(target)[2,]
D <- list()
for (noncase in 181:183) {
    rx <- if(noncase==181) 118:119 else if(noncase==182) 119 else 119:120
    for (ccb in rx) for (bb in rx) for (tg in (3-(183-noncase)):3)
      for (bp in (111-(183-noncase)):111) {
        # x'(y-ybar) multiplied by N
        num <- noncase*as.integer(rows$cases)-57*c(ccb,tg,bp,bb)
        stopifnot(all(num*log(low)<0),all(num*log(high)<0))
        D[[length(D)+1]] <- data.frame(n=57+noncase,ccb,goiter=tg,controlled=bp,bb,
           max_N_dot=sum(pmax(num*log(low),num*log(high))))
    }
}
stopifnot(length(D)==44)
write.csv(do.call(rbind,D),"scores.csv",row.names=FALSE)
# Enumerate tables for each crude treatment triple, freeing the
# treatment margins but fixing 57 cases and each possible noncase N.
matched <- list()
for (j in c(1,4)) for (n in 181:183) {
    s <- unlist(rows[j,c("cor","cl","cu")])
    x <- expand.grid(cases_yes=1:56,controls_yes=1:(n-1))
    a <- x$cases_yes
    b <- x$controls_yes
    ratio <- a*(n-b)/(b*(57-a))
    zse <- qnorm(.975)*sqrt(1/a+1/b+1/(57-a)+1/(n-b))
    delta <- abs(sweep(cbind(ratio,ratio*exp(-zse),ratio*exp(zse)),2,as.numeric(s)))
    passes <- function(bound) rowSums(sweep(delta,2,bound)<=1e-11)==3
    x$printed <- passes(bands(s)[1,])
    x$wider <- passes(bands(s)[2,])
    x$variable <- rows$variable[j]
    x$n <- n+57
    matched[[length(matched)+1]] <- x[x$wider,]
}
hits <- do.call(rbind,matched)
write.csv(hits,"possible_crude.csv",row.names=FALSE)
print(subset(hits,printed|variable=="bb"))
stopifnot(sum(hits$printed)==2,all(hits$cases_yes[hits$variable=="bb"]!=27))
