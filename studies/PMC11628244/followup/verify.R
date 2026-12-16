# Independent base R confirmation of the positive integer enumeration.
z <- qnorm(.975)
goals <- list(c(1.09,.29,4.40), c(1.05,.41,2.69), c(.50,.19,1.29))
delta <- function(g,band) switch(band, printed=rep(.005,3),
    wider=pmax(.005,pmin(.02,.05*g)),uniform02=rep(.02,3))
checks <- function(a,b,c,d,g,band) {
    val <- a*d/(b*c)
    r <- exp(z*sqrt(1/a+1/b+1/c+1/d))
    dif <- abs(sweep(cbind(val,val/r,val*r),2,g,'-'))
    sweep(dif,2,delta(g,band)+1e-10,'<=')
}

# Loops over c and all (a,b) with a+b+c<405. Bound d by the point alone.
grid <- as.matrix(expand.grid(a=1:402,b=1:402))
grid <- grid[rowSums(grid)<=403,]
possible <- function(g) {
    do.call(rbind,lapply(1:402,function(c0){
        v <- grid[rowSums(grid)+c0<405,,drop=FALSE]
        ratio <- c0*v[,2]/v[,1]
        first <- pmax(1,ceiling((g[1]-.02)*ratio-1e-9))
        last <- pmin(405-c0-rowSums(v),floor((g[1]+.02)*ratio+1e-9))
        k <- which(last>=first)
        if (!length(k)) return(NULL)
        n <- last[k]-first[k]+1L
        i <- rep(k,n)
        d <- first[i]+sequence(n)-1L
        w <- cbind(v[i,,drop=FALSE],c=c0,d=d)
        agree <- checks(w[,1],w[,2],w[,3],w[,4],g,'uniform02')
        w[rowSums(agree)==3,,drop=FALSE]
    }))
}
allpairs <- lapply(goals,possible)
joint <- read.csv('joint.csv')
pairs <- read.csv('pairs.csv')
key <- function(d) sort(do.call(paste,as.list(d)))
for (band in c('printed','wider','uniform02')) {
    parts <- lapply(1:3,function(i){
        w <- allpairs[[i]]
        agree <- checks(w[,1],w[,2],w[,3],w[,4],goals[[i]],band)
        df <- as.data.frame(w[rowSums(agree)==3,,drop=FALSE])
        names(df)[1:2] <- paste0(c('a','b'),i)
        df
    })
    stopifnot(all(sapply(parts,nrow)==pairs$n_pairs[pairs$band==band]))
    if (!nrow(parts[[1]])) {
        stopifnot(!any(joint$band==band))
        next
    }
    stopifnot(min(rowSums(parts[[1]]))==if (band=='wider') 55 else 46)
    sets <- Reduce(function(x,y) merge(x,y,by=c('c','d')),parts)
    sets <- sets[rowSums(sets)<=405,names(joint)[5:12]]
    stopifnot(identical(key(sets),key(joint[joint$band==band,5:12])))
    n <- rowSums(sets)
    y <- rowSums(sets[c('a1','a2','a3','c')])
    stopifnot(!any(n==405 & y %in% c(145,260)))
    if (band=='wider') {
        stopifnot(all(sort(y[n==405])==c(32,32,62,371)),max(n[y<=260&n-y<=145])==279)
    }
    cat(band,nrow(sets),'distinct tables, checked all integer cells.\n')
}
# Independent check of the one-component relaxation at published labels.
u <- as.matrix(expand.grid(a=1:20,b=1:207,c=1:152))
u <- cbind(u,260-rowSums(u))
u <- u[u[,4]>=1 & u[,4]<=22,,drop=FALSE]
v <- matrix(c(21,208,153,23),nrow=nrow(u),ncol=4,byrow=TRUE)-u
stopifnot(nrow(u)==53680)
s <- do.call(cbind,lapply(1:3,function(i) checks(u[,i],v[,i],u[,4],v[,4],goals[[i]],'wider')))
r <- which(rowSums(s)>=8)
stopifnot(length(r)==1,all(u[r,]==c(15,147,82,16)),identical(unname(which(!s[r,])),3L))
m <- glm(cbind(as.numeric(u[r,]),as.numeric(v[r,])) ~ relevel(factor(1:4),ref='4'),family=binomial)
m0 <- coef(m)[-1]
mse <- sqrt(diag(vcov(m)))[-1]
refit <- c(t(exp(cbind(m0,m0-z*mse,m0+z*mse))))
stopifnot(max(abs(refit-as.numeric(read.csv('one_released.csv')[1,16:24])))<1e-5)
cat('Underweight upper limit',refit[3],'in unique 8/9 match.\n')
