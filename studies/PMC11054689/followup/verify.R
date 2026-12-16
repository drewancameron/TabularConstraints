# Independent checks of analytical bounds, integer witnesses and all Wald/LR targets.
options(contrasts=c("contr.treatment", "contr.poly"), digits=12)
x <- read.csv("../inputs.csv", stringsAsFactors=FALSE,check.names=FALSE)
res <- read.csv("bounds.csv", stringsAsFactors=FALSE,check.names=FALSE)
target <- subset(x,reference==0)
p <- target$aor
l <- target$al
u <- target$au
ref <- subset(x,reference==1)
ref <- ref[match(target$variable,ref$variable),]
a <- target$cases
b <- target$controls
c0 <- ref$cases
d <- ref$controls
z <- sqrt(qchisq(.95,1))
N <- 471
nr <- a+b
nf <- c0+d
stopifnot(nrow(x)==25,nrow(target)==18,nrow(res)==36)
near <- function(x,y,eps=1e-7) {
    stopifnot(max(abs(x-y))<eps)
}

# Parameterize two-group profile by the change k in fitted event counts,
# with the reference group losing k as the comparison group gains k.
shift <- function(y1,f1,y2,f2) {
    obs <- c(y1,f1,y2,f2)
    devdiff <- function(k) {
        mu <- obs+c(k,-k,-k,k)
        2*sum(obs*log(obs/mu))-z^2
    }
    distance <- function(x) {
        k <- uniroot(devdiff,sort(c(0,x*(1-1e-12))),tol=1e-12)$root
        abs(sum(c(1,-1,-1,1)*log((obs+c(k,-k,-k,k))/obs)))
    }
    c(distance(-min(y1,f2)),distance(min(f1,y2)))
}
lr <- mapply(shift,a,b,c0,d)
radius <- 2*z*sqrt((nr+nf)/(nr*nf))
best <- vapply(target$variable, function(v) {
    tab <- subset(x,variable==v)
    s <- tab$cases+tab$controls
    min(combn(s,2,function(pair) 2*z*sqrt(sum(1/pair))))
},numeric(1))
all471 <- 4*z/sqrt(N)
wald <- z*sqrt(1/a+1/b+1/c0+1/d)
for(bandName in c("printed","wider")) {
    r <- subset(res,band==bandName)
    eps <- function(v) if(bandName=="printed") rep(.005,length(v)) else pmax(.005,pmin(.02,.05*v))
    stopifnot(all(r$variable==target$variable),all(r$level==target$level),all(r$reference==ref$level))
    near(r$n,nr)
    near(r$n_ref,nf)
    near(r$point,p)
    near(r$lower,l)
    near(r$upper,u)
    near(r$point_tol,eps(p))
    near(r$lower_tol,eps(l))
    near(r$upper_tol,eps(u))
    near(r$max_left,log(p+eps(p))-log(l-eps(l)))
    near(r$max_right,log(u+eps(u))-log(p-eps(p)))
    near(r$max_width,log(u+eps(u))-log(l-eps(l)))
    near(r$radius,radius)
    near(r$radius_best_pair,best)
    near(r$radius_any_471,all471)
    near(r$min_total_n,ceiling(16*z^2/pmin(r$max_width/2,r$max_left,r$max_right)^2))
    near(r$wald_margin_radius,wald)
    near(r$lr_margin_left,lr[1,])
    near(r$lr_margin_right,lr[2,])
    check <- function(key,left,right) {
        lo <- (l-eps(l))*exp(left)
        hi <- (u+eps(u))*exp(-right)
        exclude <- pmax(lo,p-eps(p))>pmin(hi,p+eps(p))
        stopifnot(all(r[[paste0("excluded_",key)]]==exclude))
        stopifnot(all(r[[paste0("width_excluded_",key)]]==(lo>hi)))
        cat(bandName,key,"excluded jointly",sum(exclude),"width alone",sum(lo>hi),"\n")
    }
    check("counts",radius,radius)
    check("best_pair",best,best)
    check("any_471",all471,all471)
    check("wald_margin",wald,wald)
    check("lr_margin",lr[1,],lr[2,])
}

# Refit on individual rows after reconstructing each grouped table.
# Profile by fixing a coefficient, refitting the rest with an offset.
verify <- function(seed) {
    tab <- read.csv(paste0("points_",seed,".csv"),stringsAsFactors=FALSE)
    vars <- unique(x$variable)
    stopifnot(identical(names(tab),c(vars,"cases","controls")),
              all(tab$cases>=0),all(tab$controls>=0),
              all(tab$cases==round(tab$cases)),all(tab$controls==round(tab$controls)),
              all(tab$cases+tab$controls>0),!anyDuplicated(tab[vars]),
              sum(tab$cases)==375,sum(tab$controls)==96)
    for(v in vars) {
        tabv <- subset(x,variable==v)
        levels <- with(tabv,c(level[reference==1],level[reference==0]))
        tab[[v]] <- factor(tab[[v]],levels)
        stopifnot(!anyNA(tab[[v]]))
        for (i in seq_len(nrow(tabv))) {
            ix <- tab[[v]]==tabv$level[i]
            stopifnot(sum(tab$cases[ix])==tabv$cases[i],sum(tab$controls[ix])==tabv$controls[i])
        }
    }
    rows <- c(rep(seq_len(nrow(tab)),tab$cases),rep(seq_len(nrow(tab)),tab$controls))
    dat <- tab[rows,vars]
    y <- rep(c(1,0),c(375,96))
    X <- model.matrix(~.,data=dat)
    stopifnot(all(colnames(X)[-1]==paste0(target$variable,target$level)))
    opt <- glm.control(epsilon=1e-12,maxit=100)
    fit <- glm.fit(X,y,family=binomial(),control=opt)
    stopifnot(fit$converged,!fit$boundary,fit$rank==19,max(abs(crossprod(X,y-fit$fitted.values)))<1e-7)
    bh <- coef(fit)
    se <- sqrt(diag(chol2inv(qr.R(fit$qr))))[-1]
    estimate <- exp(bh[-1])
    if(seed==11054691) {
        stopifnot(all(as.integer(tab$likes)<=as.integer(tab$ads)),
                  all(abs(estimate-p)<=eps(p)))
    } else {
        stopifnot(all(abs(estimate-p)<=.005))
    }
    profile <- function(i) {
        prod <- X[,i]
        loss <- function(delta) {
            constrained <- glm.fit(X[,-i],y,offset=prod*(bh[i]+delta),
                                   family=binomial(),control=opt)
            stopifnot(constrained$converged,!constrained$boundary,constrained$rank==18)
            constrained$deviance-fit$deviance-z^2
        }
        vapply(c(-1,1),function(s) {
            k <- s*z*se[i-1]
            while(loss(k)<0) k <- 1.5*k
            exp(bh[i]+uniroot(loss,sort(c(0,k)),tol=1e-10)$root)
        },numeric(1))
    }
    ci <- vapply(2:19,profile,numeric(2))
    stopifnot(all(log(estimate/ci[1,])>=lr[1,]-1e-7),
              all(log(ci[2,]/estimate)>=lr[2,]-1e-7),all(z*se>=wald-1e-7))
    cat("Seed",seed,"occupied profiles",nrow(tab),"max OR error",max(abs(estimate-p)),"\n")
    compare <- function(method,lower,upper) {
        printed <- abs(estimate-p)<=.005 & abs(lower-l)<=.005 & abs(upper-u)<=.005
        wider <- abs(estimate-p)<=eps(p) & abs(lower-l)<=eps(l) & abs(upper-u)<=eps(u)
        data.frame(seed,method,target[c("variable","level","aor","al","au")],reference=ref$level,
                   estimate,lower,upper,delta_point=estimate-p,delta_lower=lower-l,delta_upper=upper-u,
                   printed,wider,row.names=NULL)
    }
    rbind(compare("Wald",estimate*exp(-z*se),estimate*exp(z*se)),
          compare("LR",ci[1,],ci[2,]))
}
v1 <- verify(11054689)
v2 <- verify(11054690)
stopifnot(max(abs(v1$estimate-v2$estimate))>1e-5)
v3 <- verify(11054691)
write.csv(rbind(v1,v2,v3),"refits.csv",row.names=FALSE)
cat(R.version.string,"\n")
