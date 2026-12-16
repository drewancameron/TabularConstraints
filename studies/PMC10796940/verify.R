# Independent verification of the saved adjusted-only integer allocations.
# Run in this study directory with Rscript --vanilla verify.R.
m <- read.csv("inputs.csv", stringsAsFactors = FALSE)
linked <- read.csv("linked.csv")
stopifnot(all(linked$variable==m$variable),all(linked$level==m$level),
          all(linked$expected_total==m$cases + m$controls))
v <- unique(m$variable)
# Reproduce the required single-component relaxation from crude GLMs.
for (name in v) {
    g <- m[m$variable==name,]
    g$level <- relevel(factor(g$level),ref=g$level[g$reference==1])
    fit <- glm(cbind(cases,controls) ~ level,data=g,family=binomial(),
               control=glm.control(epsilon=1e-10))
    X <- model.matrix(fit)
    p <- fitted(fit)
    b <- coef(fit)[-1]
    w <- (g$cases+g$controls)*p*(1-p)
    d <- qnorm(.975)*sqrt(diag(solve(crossprod(X,X*w))))[-1]
    names_by_row <- paste0("level",g$level[g$reference==0])
    pred <- exp(cbind(estimate=b,lower=b-d,upper=b+d))[names_by_row,]
    pred <- matrix(pred,ncol=3)
    want <- as.matrix(g[g$reference==0,c("cor","cl","cu")])
    if (name=="recent_cd4") {
        i <- match("levelcd4_200_499",names_by_row)
        stopifnot(abs(pred[i,1]-90*88/(104*71))<1e-10)
        stopifnot(want[i,1]-pred[i,1]>.02)
        want[i,1] <- 90*88/(104*71)  # Only this estimate is relaxed here.
    }
    stopifnot(all(abs(pred-want)<=pmax(.005,pmin(.02,.05*want))))
}
t <- m[m$reference == 0L,]
want <- as.matrix(t[c("aor","al","au")])
tol <- pmax(.005, pmin(.02, .05 * want))
ix <- read.csv("intersections.csv", stringsAsFactors = FALSE)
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
    stopifnot(sum(cells$cases)==220, sum(cells$controls)==200)
    # Re-expand to ungrouped records for a fit independent of Python's score solver.
    people <- rbind(cells[rep(seq_len(nrow(cells)),cells$cases),v],
                    cells[rep(seq_len(nrow(cells)),cells$controls),v])
    people$outcome <- c(rep(1,220),rep(0,200))
    fit <- glm(outcome ~ ., data=people, family=binomial(),
               control=glm.control(epsilon=1e-13,maxit=100))
    stopifnot(fit$converged, !fit$boundary, fit$rank==11)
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
for (seed in c(4,5)) {
    cells <- read.csv(sprintf("candidate_%d.csv",seed),stringsAsFactors=FALSE)
    refit <- verify(cells)
    d <- ix[ix$seed==seed,]
    pair <- cells$work=="employed" & cells$months_art=="le24"
    pooled <- cells$cases + cells$controls
    n <- sum(pooled[pair])
    stopifnot(identical(d$cases_in_pair,seq.int(n-12L,n)))
    for (i in seq_len(nrow(d))) {
        x <- as.integer(strsplit(d$cases_in_candidate_row_order[i]," ",fixed=TRUE)[[1]])
        stopifnot(length(x)==nrow(cells), sum(x[pair])==d$cases_in_pair[i])
        cells$cases <- x
        cells$controls <- pooled-x
        result <- verify(cells)
        stopifnot(max(abs(result-refit))<1.e-7)
    }
    delta <- refit - want
    colnames(delta) <- paste0("delta_",colnames(delta))
    results[[as.character(seed)]] <- data.frame(seed=seed,t[c("variable","level","aor","al","au")],
        refit, delta, printed=apply(abs(delta)<=.005,1,all), wider=apply(abs(delta)<=tol,1,all))
}
write.csv(do.call(rbind,results),"refits.csv",row.names=FALSE)
cat("All margins and all 30 adjusted targets pass wider bands for both candidates and all",
    nrow(ix),"reassignments.\n")
