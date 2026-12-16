# From the project root. Refit every available crude contrast, then verify
# the grouped pooled-table searches and all saved reallocations on individual rows.
round3 <- identical(commandArgs(trailingOnly=TRUE),"round3")
cohort <- if(round3) "round3" else "calibration"
ids <- subset(read.csv(file.path("screening",cohort,"shortlist.csv")), action == "joint")$pmcid
read_input <- function(p) read.csv(p,check.names=FALSE,colClasses="character",na.strings=NULL)
to_numeric <- function(d) {
  out <- as.matrix(d)
  out[out==""] <- NA
  storage.mode(out) <- "numeric"
  out
}
width <- function(s) {
  digits <- ifelse(grepl(".",s,fixed=TRUE), nchar(sub(".*\\.","",s)),0L)
  0.5*10^(-digits)
}
glm_wald <- function(X, y) {
  fit <- glm.fit(X,y,family=binomial(),control=glm.control(epsilon=1e-12,maxit=100))
  stopifnot(fit$converged, !fit$boundary, fit$rank==ncol(X))
  p <- fit$fitted.values
  v <- solve(crossprod(X, X*(p*(1-p))))
  se <- sqrt(diag(v))[-1]
  b <- fit$coefficients[-1]
  q <- qnorm(.975)
  exp(cbind(or=b,lower=b-q*se,upper=b+q*se))
}
verify_crude <- function(id) {
  f <- file.path("studies",id)
  d <- read_input(file.path(f,"inputs.csv"))
  cc <- read_input(file.path(f,"crude.csv"))
  for (j in seq_len(nrow(cc))) {
    r <- cc[j,]
    k <- subset(d,model==r$model & variable==r$variable)
    k <- k[match(c(r$reference,r$level),k$level),]
    t <- to_numeric(k[c("cases","controls")])
    if (any(t==0)) {stopifnot(r$printed=="zero_cell"); next}
    y <- rep(c(1,0,1,0),as.vector(t(t)))
    X <- cbind(1,rep(c(0,1),rowSums(t)))
    calc <- glm_wald(X,y)
    recorded <- to_numeric(r[c("calc_or","calc_lower","calc_upper")])
    stopifnot(max(abs(calc-recorded))<1e-7)
    target <- to_numeric(r[c("cor","cl","cu")])
    tol <- width(unlist(r[c("cor","cl","cu")]))
    wide <- pmax(tol,pmin(.02,.05*as.numeric(target)))
    stopifnot((r$printed=="pass")==all(abs(calc-target)<=tol+1e-10,na.rm=TRUE),
              (r$wider=="pass")==all(abs(calc-target)<=wide+1e-10,na.rm=TRUE))
  }
  nrow(cc)
}
cat("Contrasts independently checked with glm.fit:",sum(vapply(ids,verify_crude,integer(1))),"\n")

verify_joint <- function(id) {
  f <- file.path("studies",id)
  d <- read_input(file.path(f,"inputs.csv"))
  d <- d[d$variable %in% d$variable[d$aor!=""],]
  target <- d[d$aor!="",]
  if (id %in% c("PMC10820830","PMC11069254")) {
    g <- read.csv(file.path(f,"linked.csv"),stringsAsFactors=FALSE)
    n <- if(id=="PMC10820830") 398 else 460
    total <- if(id=="PMC10820830") 193 else 361
    stopifnot(all(g$N==g$cases+g$controls),
              all(tapply(g$cases,g$variable,sum)==total),
              all(tapply(g$controls,g$variable,sum)==n-total),
              all(abs(100*g$N/n-g$pct_total)<=.05+1e-11),
              all(abs(100*g$cases/g$N-g$pct_cases)<=.05+1e-11),
              all(abs(100*g$controls/g$N-g$pct_controls)<=.05+1e-11))
    link <- merge(g,d,by=c("variable","level"),suffixes=c(".table",".fit"))
    stopifnot(nrow(link)==nrow(d),all(link$cases.table==as.integer(link$cases.fit)),
              all(link$controls.table==as.integer(link$controls.fit)))
  }
  expected <- to_numeric(target[c("aor","al","au")])
  half <- matrix(width(as.vector(as.matrix(target[c("aor","al","au")]))),ncol=3)
  wide <- pmax(half,pmin(.02,.05*expected))
  test <- function(tab,cases,controls) {
    stopifnot(all(cases>=0), all(controls>=0),all(cases==floor(cases)),all(controls==floor(controls)))
    for (j in seq_len(nrow(d))) {
      ii <- tab[[d$variable[j]]]==d$level[j]
      stopifnot(sum(cases[ii])==as.numeric(d$cases[j]),sum(controls[ii])==as.numeric(d$controls[j]))
    }
    # Build indicators explicitly in source target order, expanding each profile.
    M <- sapply(seq_len(nrow(target)),function(j)
      as.numeric(tab[[target$variable[j]]]==target$level[j]))
    X <- cbind(1,M[rep(seq_len(nrow(tab)),cases+controls),,drop=FALSE])
    y <- rep(rep(c(1,0),length(cases)),as.vector(rbind(cases,controls)))
    calc <- glm_wald(X,y)
    stopifnot(all(abs(calc-expected)<=wide+1e-11))
    calc
  }
  summaries <- list()
  pools <- list()
  for (path in list.files(f,"^(fit_[0-9]+|closest)[.]csv$",full.names=TRUE)) {
    key <- sub(".csv$","",basename(path))
    tab <- read_input(path)
    cases <- as.numeric(tab$cases)
    controls <- as.numeric(tab$controls)
    calc <- test(tab,cases,controls)
    pools[[key]] <- list(tab=tab,n=cases+controls,calc=calc)
    delta <- calc-expected
    colnames(calc) <- c("estimate","lower","upper")
    colnames(delta) <- paste0("diff_",colnames(calc))
    summaries[[key]] <- data.frame(pool=key,target[c("variable","level","aor","al","au")],
                               calc,delta,printed=apply(abs(delta)<=half,1,all),
                               wider=apply(abs(delta)<=wide,1,all),row.names=NULL)
  }
  qs <- read_input(file.path(f,"range.csv"))
  alloc <- read_input(file.path(f,"reallocations.csv"))
  for (j in seq_len(nrow(alloc))) {
    r <- alloc[j,]
    p <- pools[[r$pool]]
    x <- scan(text=r$cases_in_pool_row_order,quiet=TRUE)
    stopifnot(length(x)==nrow(p$tab))
    q <- qs[qs$question==r$question,]
    ii <- p$tab[[q$first]]==q$first_level & p$tab[[q$second]]==q$second_level
    stopifnot(sum(if (q$group=="cases") x[ii] else p$n[ii]-x[ii])==as.numeric(r$intersection))
    fit <- test(p$tab,x,p$n-x)
    stopifnot(max(abs(fit-p$calc))<1e-8)
  }
  for (j in seq_len(nrow(qs))) {
    q <- qs[j,]
    ix <- as.numeric(alloc$intersection[alloc$question==q$question])
    stopifnot(length(unique(ix))==as.numeric(q$n_distinct),
              min(ix)==as.numeric(q$attained_low),max(ix)==as.numeric(q$attained_high))
  }
  out <- do.call(rbind,summaries)
  write.csv(out,file.path(f,"refits.csv"),row.names=FALSE)
  cat(id,nrow(alloc),"verified reallocations,",length(pools),"pooled tables. Largest component gaps\n")
  print(tapply(apply(abs(out[grep("^diff_",names(out))]),1,max),out$pool,max))
}
if(!round3) for (id in c("PMC11069254","PMC10820830","PMC10927344")) verify_joint(id)
