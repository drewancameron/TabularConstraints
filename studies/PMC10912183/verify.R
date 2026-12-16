# Run in this directory with Rscript --vanilla verify.R.
d <- read.csv("inputs.csv")
# Table 1 demographics and wealth, Table 2 child DDS, Figure 1 text food security.
published <- c(92,373,196, 456,205, 84,38,111,207,221, 275,386, 661-379,379,
               132,132,128,168,101)
stopifnot(identical(which(d$cases+d$controls!=published),4:5))
print(cbind(descriptive=published[4:5],regression=(d$cases+d$controls)[4:5]))
cr <- read.csv("crude.csv")
for(v in unique(d$variable)){
  z <- d[d$variable==v,]
  stopifnot(z$reference[1]==1, sum(z$cases)==96, sum(z$controls)==565)
  z$x <- factor(z$level,levels=z$level)
  m <- glm(cbind(cases,controls)~x, data=z, family=binomial(),
           control=glm.control(epsilon=1.e-10))
  b <- coef(m)[-1]
  w <- sqrt(diag(vcov(m)))[-1]*qnorm(.975)
  ans <- exp(cbind(b,b-w,b+w))
  got <- as.matrix(cr[cr$variable==v,c("calc_or","calc_lower","calc_upper")])
  stopifnot(m$converged,max(abs(ans-got))<1.e-5)
  if(v=="child_DDS") print(rbind(literal=ans[1,], reversed=1/ans[1,c(1,3,2)]))
}
# Under a log-Wald CI, the square of the OR equals lower times upper.
z <- d[d$reference==0,]
tol <- function(x) pmax(.005,pmin(.02,.05*x))
bad <- (z$aor+tol(z$aor))^2 < (z$al-tol(z$al))*(z$au-tol(z$au)) |
       (z$aor-tol(z$aor))^2 > (z$al+tol(z$al))*(z$au+tol(z$au))
stopifnot(sum(bad)==8)
print(z[bad,c("variable","level","aor","al","au")])
