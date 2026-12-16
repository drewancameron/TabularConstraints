# Run in this directory with Rscript --vanilla verify.R.
d <- read.csv("inputs.csv")
# Table 2 BMI, Table 1 family size and income, Table 2 treatment and membership,
# Figure 2 text on susceptibility and benefits, Table 2 glycemia,
# Table 3 food security, Table 2 depression. Knowledge is not supplied separately.
published <- c(21,208,153,23, 277,128, 112,177,116, 17,268,120, 327,78,
               405-203,203, 405-182,182, 130,275, NA,NA, 336,69, 305,68,32)
stopifnot(identical(which(d$cases+d$controls!=published),1:4))
print(cbind(descriptive=published[1:4],regression=(d$cases+d$controls)[1:4]))
cr <- read.csv("crude.csv")
for(v in unique(d$variable)){
  z <- d[d$variable==v,]
  stopifnot(sum(z$cases)==260, sum(z$controls)==145)
  z$x <- relevel(factor(z$level,levels=z$level),ref=which(z$reference==1))
  m <- glm(cbind(cases,controls)~x, data=z, family=binomial(),
           control=glm.control(epsilon=1.e-10))
  b <- coef(m)[-1]
  w <- sqrt(diag(vcov(m)))[-1]*qnorm(.975)
  ans <- exp(cbind(b,b-w,b+w))
  got <- as.matrix(cr[cr$variable==v,c("calc_or","calc_lower","calc_upper")])
  stopifnot(m$converged,max(abs(ans-got)) < 1.e-5)
  if(v=="bmi"){
    print(ans)
    stopifnot(abs(ans[1,1]-1.09)>.02,abs(1/ans[1,1]-1.09)>.02)
  }
}
# Independently enumerate all splits by the first THREE BMI counts.
grid <- expand.grid(a=1:20,b=1:207,c=1:152)
grid$d <- 260-rowSums(grid)
events <- as.matrix(grid[grid$d>=1 & grid$d<=22,])
controls <- sweep(-events,2,published[1:4],"+")
stopifnot(nrow(events)==53680)
odds <- events/controls
est <- odds[,1:3]/odds[,4]
variances <- 1/events+1/controls
w <- sqrt(variances[,1:3]+variances[,4])*qnorm(.975)
for(point in list(est,1/est)){
  gap <- function(values,field) abs(sweep(values,2,field[1:3],"-"))
  max_gap <- pmax(gap(point,d$cor),gap(point*exp(-w),d$cl),gap(point*exp(w),d$cu))
  # All components have half-unit <= .005. Even uniform .02 is too narrow.
  closest <- min(apply(max_gap,1,max))
  print(closest)
  stopifnot(closest>.02)
}
