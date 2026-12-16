# Independent verification of the conditional integer allocations.
# Run in this study directory with Rscript --vanilla verify.R.
args <- commandArgs(trailingOnly=TRUE)
if (!length(args)) args <- "base"
stopifnot(length(args)==1, args %in% c("base","endpoints","pairs"))
endpoints <- args!="base"
out <- switch(args, base=".", endpoints="endpoints", pairs="endpoints/pairs")
m <- read.csv("inputs.csv", stringsAsFactors = FALSE)
duration <- read.csv("duration.csv")
stopifnot(nrow(duration)==1, as.logical(duration$printed),as.logical(duration$wider))
m$cases[m$variable=="duration"] <- as.integer(duration[1,1:3])
stopifnot(identical(m$cases[m$variable=="duration"], c(26L,81L,62L)))
linked <- read.csv("linked.csv")
stopifnot(all(m$variable==linked$variable),all(m$level==linked$level),
          all(m$cases+m$controls==linked$expected_total))
v <- unique(m$variable)
# Check every crude contrast and endpoint after the conditional substitution.
crude <- do.call(rbind,lapply(v,function(name){
    g <- m[m$variable==name,]
    g$level <- relevel(factor(g$level),ref=g$level[g$reference==1])
    fit <- glm(cbind(cases,controls) ~ level,data=g,family=binomial(),
               control=glm.control(epsilon=1e-10))
    b <- coef(fit)[-1]
    X <- model.matrix(fit)
    prob <- fitted(fit)
    w <- (g$cases+g$controls)*prob*(1-prob)
    d <- qnorm(.975)*sqrt(diag(solve(crossprod(X,X*w))))[-1]
    names_by_row <- paste0("level", g$level[g$reference==0])
    pred <- exp(cbind(estimate=b,lower=b-d,upper=b+d))[names_by_row,]
    pred <- matrix(pred,ncol=3,dimnames=list(NULL,c("estimate","lower","upper")))
    want <- as.matrix(g[g$reference==0,c("cor","cl","cu")])
    stopifnot(max(abs(pred-want))<=.0005)
    data.frame(variable=name,level=g$level[g$reference==0],pred)
}))
write.csv(crude,file.path(out,"conditional_crude.csv"),row.names=FALSE)
t <- m[m$reference == 0L,]
want <- as.matrix(t[c("aor","al","au")])
tol <- pmax(.0005, pmin(.02, .05 * want))
ix <- read.csv(file.path(out,"intersections.csv"), stringsAsFactors = FALSE)
stopifnot(all(ix$result == "attained"))
verify <- function(cells) {
    for (name in v) {
        d <- m[m$variable == name,]
        lev <- c(d$level[d$reference == 1], d$level[d$reference == 0])
        cells[[name]] <- factor(cells[[name]], levels = lev)
        stopifnot(!anyNA(cells[[name]]))
        for (g in c("cases", "controls")) {
            x <- cells[[g]]
            stopifnot(all(x>=0), all(x==floor(x)))
            totals <- tapply(x, cells[[name]], sum)
            stopifnot(all(totals[d$level] == d[[g]]))
        }
    }
    stopifnot(sum(cells$cases)==169, sum(cells$controls)==225)
    # Re-expand to ungrouped records for a fit independent of Python's score solver.
    people <- rbind(cells[rep(seq_len(nrow(cells)),cells$cases),v],
                    cells[rep(seq_len(nrow(cells)),cells$controls),v])
    people$outcome <- c(rep(1,169),rep(0,225))
    fit <- glm(outcome ~ ., data=people, family=binomial(),
               control=glm.control(epsilon=1e-13,maxit=100))
    stopifnot(fit$converged, !fit$boundary, fit$rank==21)
    b <- coef(fit)[-1]
    stopifnot(identical(names(b),paste0(t$variable,t$level)))
    p <- fitted(fit)
    X <- model.matrix(fit)
    se <- sqrt(diag(solve(crossprod(X, X * (p*(1-p))))))[-1]
    ci <- qnorm(.975)*se
    est <- exp(cbind(estimate=b,lower=b-ci,upper=b+ci))
    stopifnot(all(abs(est-want)<=tol))
    est
}

results <- list()
keys <- if(endpoints) ix$pool_target else ix$seed
ids <- switch(args,base=c(3,6),endpoints=c(9,23),pairs=setdiff(0:32,c(9,15,22,23)))
stopifnot(setequal(keys,ids))
for (seed in ids) {
    cells <- read.csv(file.path(out,sprintf("conditional_%d.csv",seed)),stringsAsFactors=FALSE)
    refit <- verify(cells)
    d <- ix[keys==seed,]
    pair <- cells$employment=="unemployed" & cells$prior_depression=="yes"
    pooled <- cells$cases + cells$controls
    n <- sum(pooled[pair])
    if(endpoints) stopifnot(n==seed)
    stopifnot(identical(d$cases_in_pair,seq.int(max(0L,n-9L),min(23L,n))))
    for (i in seq_len(nrow(d))) {
        x <- as.integer(strsplit(d$cases_in_conditional_row_order[i]," ",fixed=TRUE)[[1]])
        stopifnot(length(x)==nrow(cells), sum(x[pair])==d$cases_in_pair[i])
        cells$cases <- x
        cells$controls <- pooled-x
        result <- verify(cells)
        stopifnot(max(abs(result-refit))<1.e-7)
    }
    delta <- refit - want
    colnames(delta) <- paste0("delta_",colnames(delta))
    results[[as.character(seed)]] <- data.frame(seed=seed,t[c("variable","level","aor","al","au")],
        refit, delta, printed=apply(abs(delta)<=.0005,1,all), wider=apply(abs(delta)<=tol,1,all))
}
report <- do.call(rbind,results)
if(endpoints) {
    names(report)[1] <- "pool_target"
    base <- read.csv("intersections.csv")
    if(args=="pairs") {
        edge <- read.csv("endpoints/intersections.csv")
        stopifnot(all(edge$result=="attained"))
        together <- function(d) {
            data.frame(cases=d$cases_in_pair,noncases=d$pooled_count-d$cases_in_pair,
                       total=d$pooled_count)
        }
        combined <- rbind(together(base),together(edge),together(ix))
        stopifnot(nrow(combined)==240L, all(table(combined$cases,combined$noncases)==1L),
                  setequal(combined$cases,0:23),setequal(combined$noncases,0:9))
        write.csv(combined[order(combined$cases,combined$noncases),],
                  file.path(out,"attained.csv"),row.names=FALSE)
    }
    stopifnot(all(base$result=="attained"),
              setequal(c(base$cases_in_pair,ix$cases_in_pair),0:23),
              setequal(ix$pooled_count-ix$cases_in_pair,0:9))
}
write.csv(report,file.path(out,"refits.csv"),row.names=FALSE)
cat("All conditional margins, 60 crude and 60 adjusted targets pass wider bands for", length(ids), "candidates and all",
    nrow(ix),"reassignments.\n")
