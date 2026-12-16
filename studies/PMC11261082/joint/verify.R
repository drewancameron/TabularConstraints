# Verify the search's two closest adjusted candidates on expanded records.
m <- read.csv("../inputs.csv")
logbook <- read.csv("search_log.csv")
t <- m[m$reference==0,]
want <- as.matrix(t[c("aor","al","au")])
tol <- pmax(.005,pmin(.02,.05*want))
verify <- function(coding) {
  tab <- read.csv(paste0(coding,"_best.csv"),check.names=FALSE)
  stopifnot(identical(names(tab),c(t$variable,"cases","controls")),
            sum(tab$cases)==176, sum(tab$controls)==376)
  x <- matrix(0L,nrow(tab),nrow(t))
  for(j in seq_len(nrow(t))){
    v <- t$variable[j]
    block <- m[m$variable==v,]
    stopifnot(all(tab[[v]] %in% block$level))
    for(k in c("cases","controls")){
      n <- tab[[k]]
      stopifnot(all(n==floor(n)),all(n>=0),
                all(tapply(n,tab[[v]],sum)[block$level]==block[[k]]))
    }
    x[,j] <- as.integer(tab[[v]]==t$level[j])
    if(coding=="reversed_family" && v=="Type of family") x[,j] <- 1-x[,j]
  }
  ii <- seq_len(nrow(x))
  X <- cbind(1,x[c(rep(ii,tab$cases),rep(ii,tab$controls)),])
  fit <- glm.fit(X,rep(c(1,0),c(176,376)),family=binomial(),
                 control=glm.control(epsilon=1e-13,maxit=100))
  stopifnot(fit$converged,!fit$boundary,fit$rank==22)
  b <- coef(fit)[-1]
  p <- fitted(fit)
  h <- qnorm(.975)*sqrt(diag(solve(crossprod(X,X*(p*(1-p))))))[-1]
  got <- exp(cbind(estimate=b,lower=b-h,upper=b+h))
  delta <- got-want
  colnames(delta) <- c("delta_point","delta_lower","delta_upper")
  diff <- abs(delta)/tol
  a <- logbook[logbook$coding==coding,]
  best <- a[which.min(a$max_scaled_error),]
  stopifnot(abs(max(diff)-best$max_scaled_error)<1e-6,
            sum(diff>1)==best$failed_wider,sum(abs(delta)>.005)==best$failed_printed)
  worst <- which(diff==max(diff),arr.ind=TRUE)[1,]
  cat(coding,"max scaled error",max(diff),"for",t$variable[worst[1]],colnames(got)[worst[2]],
      "calculated",got[worst[1],worst[2]],"published",want[worst[1],worst[2]],"\n")
  data.frame(coding,seed=best$seed,variable=t$variable,want,got,delta,
             failed_printed=rowSums(abs(delta)>.005),failed_wider=rowSums(diff>1))
}
write.csv(do.call(rbind,lapply(unique(logbook$coding),verify)),"refits.csv",row.names=FALSE)
