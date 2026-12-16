# Run in this directory with Rscript --vanilla verify.R.
d <- read.csv("inputs.csv")
# Table 1 and Table 2 totals in Table 3 category order.
published <- c(445,105,63+8, 331,190,85,15, 277,253,91, 121,267,158,75,
               482,139, 296,325, 260,361, 267,354)
stopifnot(all(d$cases+d$controls==published))
# Table 1 participation, a necessary upper bound on the high intersection.
components <- c(own_health=389,purchases=262,visiting=216)
high <- sum(published[d$variable=="autonomy" & d$level=="High"])
stopifnot(high > min(components), 621-high > min(components))
print(c(high=high, maximum_high=min(components)))
# Recompute the contrasts in separate grouped binomial fits.
cr <- read.csv("crude.csv")
for(v in unique(d$variable)){
  z <- d[d$variable==v,]
  stopifnot(z$reference[1]==1, sum(z$cases)==139, sum(z$controls)==482)
  z$x <- factor(z$level, levels=z$level)
  m <- glm(cbind(cases,controls)~x, data=z, family=binomial(),
           control=glm.control(epsilon=1.e-10))
  b <- coef(m)[-1]
  w <- sqrt(diag(vcov(m)))[-1]*qnorm(.975)
  ans <- exp(cbind(b,b-w,b+w))
  got <- as.matrix(cr[cr$variable==v,c("calc_or","calc_lower","calc_upper")])
  stopifnot(m$converged,max(abs(ans-got)) < 1.e-5)
  if(v=="income"){
    print(ans)
    stopifnot(all(abs(ans[,1]-z$cor[-1])>.02),
              all(abs(1/ans[,1]-z$cor[-1])>.02),
              all(abs(ans[,2]-z$cl[-1])<.005),
              all(abs(ans[,3]-z$cu[-1])<.005))
  }
}
