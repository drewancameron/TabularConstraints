# Verify grouped tables independently of the Python optimizer and direct calculations.
# Run Rscript --vanilla studies/PMC11220119/verify.R PMC... at the project root.
source('R/constraints.R')
pid <- commandArgs(TRUE)[1]
folder <- file.path('studies',pid)
read <- function(filename) read.csv(file.path(folder,filename), colClasses='character',
                                    check.names=FALSE,na.strings='')
save_rows <- function(filename,d) write.csv(d,file.path(folder,filename),row.names=FALSE)
m <- read('inputs.csv')
m$cases <- as.numeric(m$cases)
m$controls <- as.numeric(m$controls)
m$reference <- m$reference=='1'
vars <- unique(m$variable)
vlev <- setNames(lapply(vars,function(v) {
    d <- subset(m,variable==v)
    c(d$level[d$reference],d$level[!d$reference])
}),vars)
levels_to_model <- function(x,vars) {
  for(v in vars) x[[v]] <- factor(x[[v]],levels=vlev[[v]])
  stopifnot(!anyNA(x))
  x
}
match_rows <- function(fn,kind,targets,fit) {
    cols <- if(kind=='crude') c('cor','cl','cu') else c('aor','al','au')
    reported <- as.matrix(targets[cols])
    width <- function(s) 10^(-ifelse(grepl('.',s,fixed=TRUE),nchar(sub('^[^.]+[.]','',s)),0))
    unit <- matrix(width(reported),nrow(reported))
    target <- matrix(as.numeric(reported),nrow(reported))
    diff <- as.matrix(fit)-target
    stopifnot(!anyNA(diff))
    wider <- pmax(unit/2,pmin(.02,.05*target))
    ok <- function(lo,hi) apply(diff >= -lo-1e-10 & diff <= hi+1e-10,1,all)
    data.frame(allocation=fn,kind,targets[c('variable','level')],fit,
               delta_or=diff[,1],delta_lower=diff[,2],delta_upper=diff[,3],
               printed=ok(unit/2,unit/2),wider=ok(wider,wider),
               uniform02=ok(.02,.02),round_or_truncate=ok(unit/2,unit),row.names=NULL)
}
fit <- function(x,vars,kind,fn) {
    X <- model.matrix(~.,data=x[vars],contrasts.arg=lapply(vlev[vars],contr.treatment))
    y <- as.matrix(x[c('cases','controls')])
    nz <- rowSums(y)>0
    g <- glm.fit(X[nz,,drop=FALSE],y[nz,,drop=FALSE],family=binomial(),
                 control=glm.control(epsilon=1e-9,maxit=75))
    stopifnot(g$converged,!g$boundary,g$rank==ncol(X))
    p <- g$fitted.values
    V <- solve(crossprod(X[nz,,drop=FALSE],X[nz,,drop=FALSE]*(rowSums(y)[nz]*p*(1-p))))
    f <- wald(g$coefficients,sqrt(diag(V)))
    d <- subset(m,!reference & variable %in% vars)
    if (kind=='adjusted') d <- d[!is.na(d$aor),]
    ids <- match(paste0(d$variable,d$level),colnames(X))
    stopifnot(!anyNA(ids))
    match_rows(fn,kind,d,f[ids,])
}
# Fit each crude model independently on the two outcome counts per level.
direct <- do.call(rbind,lapply(vars,function(v){
    x <- m[m$variable==v,c('cases','controls','level')]
    names(x)[3] <- v
    fit(levels_to_model(x,v),v,'crude','published_counts')
}))
d <- read('crude.csv')
stopifnot(identical(d$variable,direct$variable),identical(d$level,direct$level),
          max(abs(direct$estimate-as.numeric(d$calc_or)))<1e-7,
          max(abs(direct$lower-as.numeric(d$calc_lower)))<1e-7,
          max(abs(direct$upper-as.numeric(d$calc_upper)))<1e-7,
          identical(d$printed=='pass',direct$printed),identical(d$wider=='pass',direct$wider))
save_rows('verify_crude.csv',direct)
print(colSums(direct[,c('printed','wider','uniform02','round_or_truncate')]))
if(pid=='PMC11581797') quit(save='no')
profile <- function(filename) {
    x <- read(filename)
    x$cases <- as.numeric(x$cases)
    x$controls <- as.numeric(x$controls)
    levels_to_model(x,vars)
}
margins <- function(x) {
    stopifnot(all(x$cases>=0),all(x$controls>=0),
              all(floor(x$cases)==x$cases),all(floor(x$controls)==x$controls))
    n <- t(vapply(seq_len(nrow(m)),function(i){
        idx <- x[[m$variable[i]]]==m$level[i]
        c(sum(x$cases[idx]),sum(x$controls[idx]))
    },numeric(2)))
    data.frame(m[c('variable','level','cases','controls')],profile_cases=n[,1],
               profile_controls=n[,2],match=n[,1]==m$cases & n[,2]==m$controls)
}
if(pid %in% c('PMC11676556','PMC11104620')){
    x <- profile('profiles.csv')
    tab <- margins(x)
    save_rows('source_margins.csv',tab)
    print(tab[!tab$match,])
    crude <- do.call(rbind,lapply(vars,function(v) fit(x,v,'crude','S1')))
    if(pid=='PMC11676556') {
        stopifnot(all(tab$match))
        adj <- rbind(fit(x,setdiff(vars,'education'),'adjusted','S1_five'),
                     fit(x,vars,'adjusted','S1_six'))
        print(subset(adj,variable=='exercise'))
    } else {
        stopifnot(setequal(tab$variable[!tab$match],c('fluid','second')))
        adj <- fit(x,vars,'adjusted','S1_seven')
    }
    print(aggregate(adj[c('printed','wider','uniform02','round_or_truncate')],list(adj$allocation),sum))
    save_rows('source_refit.csv',rbind(crude,adj))
} else {
    route <- pid=='PMC11220119'
    band <- if(route) 'wider' else 'uniform02'
    stopifnot(all(direct[[band]]))
    seeds <- if(route) 83:85 else 83:88
    base <- if(route) 83 else 85
    candidates <- do.call(rbind,lapply(seeds,function(i){
        x <- profile(sprintf('candidate_%s.csv',i))
        stopifnot(all(margins(x)$match))
        fit(x,vars,'adjusted',paste0('seed',i))
    }))
    save_rows('candidate_refits.csv',candidates)
    print(aggregate(candidates[c('printed','wider','uniform02','round_or_truncate')],
                    list(candidates$allocation),sum))
    x <- profile(sprintf('candidate_%s.csv',base))
    n <- x$cases+x$controls
    splits <- read('splits.csv')
    stopifnot(all(as.integer(splits$profile)==seq_len(nrow(x))))
    ref <- subset(candidates,allocation==paste0('seed',base))
    runs <- do.call(rbind,lapply(names(splits)[-1],function(label){
        x$cases <- as.integer(splits[[label]])
        x$controls <- n-x$cases
        stopifnot(all(margins(x)$match))
        k <- if(route) sum(x$cases[x$route=='Others' & x$history=='Unknown']) else
            sum(x$controls[x$sex=='Female' & x$alcohol=='Yes'])
        f <- fit(x,vars,'adjusted',label)
        mat <- c('estimate','lower','upper')
        stopifnot(identical(label,paste0('k',k)),all(f[[band]]),
                  max(abs(f[mat]-ref[mat])) < 1e-7)
        data.frame(k=k,valid_integer_margins=TRUE,band=band,adjusted_contrasts=nrow(f),
                   max_error=max(abs(f[c('delta_or','delta_lower','delta_upper')])))
    }))
    stopifnot(identical(as.numeric(runs$k),as.numeric(if(route)0:9 else 0:7)))
    save_rows('range.csv',runs)
}
