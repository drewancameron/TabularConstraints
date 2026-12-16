# Independent binomial refits of each saved crude table, including row-specific
# sensitivity examples. No estimate is interpreted as an adjusted effect.
targets <- subset(read.csv("../inputs.csv"), reference == 0)
files <- c("arithmetic.csv", "anchors.csv", "coverage_examples.csv", "splits.csv")
checked <- 0
for (path in files) {
  d <- read.csv(path)
  cols <- if (path == "arithmetic.csv") c("refit", "refit_low", "refit_high") else c("OR","lower","upper")
  for (i in seq_len(nrow(d))) {
    r <- d[i, ]
    m <- with(r, glm(cbind(c(a,c),c(b,d)) ~ c(1,0), family=binomial(),
                     control=glm.control(epsilon=1e-10,maxit=50)))
    stopifnot(m$converged,m$rank==2L)
    triplet <- exp(coef(m)[2] + sqrt(vcov(m)[2,2])*qnorm(.975)*c(0,-1,1))
    stopifnot(max(abs(triplet-unlist(r[cols])))<1e-5)
    target <- unlist(targets[targets$variable==r$contrast,c("cor","cl","cu")])
    error <- max(abs(triplet-target)) - 1e-10  # inclusive boundaries
    if (path == "arithmetic.csv") {
      stopifnot((error <= .005)==as.logical(r$printed_match),
                (error <= .02)==as.logical(r$wider_match))
    } else if (path=="splits.csv") {
      stopifnot(error<=.02, (error<=.005)==as.logical(r$printed_match))
    } else {
      stopifnot(error<=r$tolerance)
    }
    checked <- checked+1
  }
}
message("Verified ",checked," binomial refits.")
