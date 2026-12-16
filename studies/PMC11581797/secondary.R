# Run in the study folder, directly verifying all adjusted targets.
d <- read.csv('inputs.csv',colClasses='character')
target <- subset(d,reference=='0')
tgt <- as.matrix(target[c('aor','al','au')])
tol <- ifelse(grepl('\\.',tgt),10^(-nchar(sub('^.*\\.','',tgt)))/2,.5)
dim(tol) <- dim(tgt)
storage.mode(tgt) <- 'numeric'
wide <- pmax(tol,pmin(.02,.05*tgt))
check <- function(f){
  x <- read.csv(f)
  stopifnot(all(x$cases>=0),all(x$controls>=0),all(x$cases==floor(x$cases)),all(x$controls==floor(x$controls)))
  for(i in seq_len(nrow(d))){
    ok <- x[[d$variable[i]]]==d$level[i]
    stopifnot(sum(x$cases[ok])==as.numeric(d$cases[i]),sum(x$controls[ok])==as.numeric(d$controls[i]))
  }
  z <- sapply(seq_len(nrow(target)),function(i) as.numeric(x[[target$variable[i]]]==target$level[i]))
  X <- cbind(1,z[rep(seq_len(nrow(x)),x$cases+x$controls),])
  y <- rep(rep(c(1,0),nrow(x)),as.vector(rbind(x$cases,x$controls)))
  fit <- glm.fit(X,y,family=binomial(),control=glm.control(epsilon=1e-12,maxit=100))
  stopifnot(fit$converged,!fit$boundary,fit$rank==ncol(X))
  p <- fit$fitted.values
  se <- sqrt(diag(solve(crossprod(X,X*(p*(1-p))))))[-1]
  q <- se*qnorm(.975)
  b <- fit$coefficients[-1]
  vals <- exp(cbind(estimate=b,lower=b-q,upper=b+q))
  diff <- vals - tgt
  colnames(diff) <- paste0('delta_',colnames(diff))
  data.frame(candidate=f,target[c('variable','level')],vals,diff,printed=apply(abs(diff)<=tol,1,all),
      wider=apply(abs(diff)<=wide,1,all),worst=apply(abs(diff)/wide,1,max),row.names=NULL)
}
res <- do.call(rbind,lapply(list.files(pattern='^(candidate|refined)_.*[.]csv$'),check))
write.csv(res,'secondary_refits.csv',row.names=FALSE)
print(tapply(res$worst,res$candidate,max))
print(subset(res,candidate=='candidate_84.csv'))
