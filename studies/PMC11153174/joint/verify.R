# Standalone check. Expand grouped allocations, then fit ordinary individual-level GLMs.
read_raw <- function(path) read.csv(path, colClasses="character",check.names=FALSE)
d <- read_raw("../inputs.csv")
m <- d[d$reference=="0",]
repeats <- read_raw("repeats.csv")
log <- read.csv("conditional_log.csv")
stopifnot(all(log$seed==1:6))
vars <- unique(d$variable)
sizes <- c(445,105,63+8, 331,190,85,15, 277,253,91, 121,267,158,75,
           482,139, 296,325, 260,361, 267,354)
stopifnot(all(as.numeric(d$cases)+as.numeric(d$controls)==sizes))
targets <- function(tbl,keys) {
  vals <- as.matrix(tbl[keys])
  hw <- matrix(.5*10^(-nchar(sub(".*\\.","",vals))),nrow(tbl))
  storage.mode(vals) <- "double"
  list(value=vals, printed=hw, wider=pmax(hw,pmin(.02,.05*vals)))
}
adjusted <- targets(m,c("aor","al","au"))
crude <- targets(m,c("cor","cl","cu"))
narrative <- targets(repeats,c("aor","al","au"))
i <- as.integer(repeats$term)
exc <- which(repeats$source=="Results" & i==2)
stopifnot(length(exc)==1,narrative$value[exc,1]-narrative$wider[exc,1]>
          adjusted$value[2,1]+adjusted$wider[2,1])
fit <- function(dat,vars) {
  model <- glm(reformulate(vars,"event"), data=dat, family=binomial(),
               control=glm.control(epsilon=1e-13,maxit=100))
  stopifnot(model$converged,model$rank==length(coef(model)),!model$boundary)
  b <- coef(model)[-1]
  M <- model.matrix(model)
  p <- fitted(model)
  se <- sqrt(diag(solve(crossprod(M,M*(p*(1-p))))))[-1]
  stopifnot(max(abs(sqrt(diag(vcov(model)))[-1]-se))<1e-6)
  h <- qnorm(.975)*se
  cbind(estimate=exp(b),lower=exp(b-h),upper=exp(b+h),se=se)
}
rows <- function(tab,target,calc) {
  delta <- calc[,1:3]-target$value
  data.frame(tab,calc,delta_point=delta[,1],delta_low=delta[,2],delta_high=delta[,3],
             n_fail_printed=rowSums(abs(delta)>target$printed),
             n_fail_wider=rowSums(abs(delta)>target$wider),row.names=NULL)
}
verify <- function(k) {
  g <- read.csv(log$allocation[k])
  stopifnot(identical(names(g),c(vars,"cases","controls")),!anyDuplicated(g[vars]),
            all(g$cases>=0),all(g$controls>=0),all(g$cases%%1==0),all(g$controls%%1==0),
            sum(g$cases)==139,sum(g$controls)==482)
  for(v in vars){
    block <- d[d$variable==v,]
    stopifnot(block$reference[1]=="1",all(block$reference[-1]=="0"))
    g[[v]] <- factor(g[[v]],levels=block$level)
    stopifnot(!anyNA(g[[v]]))
    for(n in c("cases","controls"))
      stopifnot(all(tapply(g[[n]],g[[v]],sum)==as.integer(block[[n]])))
  }
  a <- g[c(rep(seq_len(nrow(g)),g$cases),rep(seq_len(nrow(g)),g$controls)),vars]
  a$event <- rep(c(1,0),c(139,482))
  f <- fit(a,vars)
  stopifnot(nrow(f)==14, abs(max(f[,"se"])-log$largest_se[k])<1e-8)
  adj <- rows(m[c("variable","level","aor","al","au")],adjusted,f)
  nar <- rows(repeats,narrative,f[i,])
  stopifnot(sum(adj$n_fail_wider)==log$failed_table_wide[k],
            sum(adj$n_fail_printed)==log$failed_table_printed[k])
  if(startsWith(log$allocation[k],"match_")) {
    stopifnot(sum(adj$n_fail_wider)==0,sum(nar$n_fail_wider)==1,
              nar$n_fail_wider[exc]==1,abs(max(f[,"se"])-.65)<=.005)
  }
  fc <- do.call(rbind,lapply(vars,function(v) fit(a,v)))
  cr <- rows(m[c("variable","level","cor","cl","cu")],crude,fc)
  stopifnot(all(which(cr$n_fail_wider!=0)==c(6,7,8)),sum(cr$n_fail_wider)==3)
  revised <- crude$value
  revised[6:7,1] <- c(4.61,7.56)
  revised[8,2] <- 1.19
  stopifnot(all(abs(fc[,1:3]-revised)<=crude$wider))
  if(k==1) write.csv(cr,"crude.csv",row.names=FALSE)
  cat(log$allocation[k],"table failures",sum(adj$n_fail_wider),
      "narrative failures",sum(nar$n_fail_wider),"max SE",max(f[,"se"]),"\n")
  list(table=data.frame(seed=k,adj),repeats=data.frame(seed=k,nar))
}
allfits <- lapply(seq_len(nrow(log)),verify)
for(type in c("table","repeats"))
  write.csv(do.call(rbind,lapply(allfits,"[[",type)),paste0(type,"_refit.csv"),row.names=FALSE)
