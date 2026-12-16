# Run in this directory with Rscript --vanilla verify.R.
d <- read.csv("inputs.csv")
# Published category totals from Tables 1, 2 and 4.
published <- c(139,332, 424,31,16, 136,277,58, 36,174,176,85,
               44,87,119,221, 296,112,40,23, 50,104,192,97,28)
stopifnot(all(d$cases+d$controls==published),
          all(tapply(d$cases,d$variable,sum)==375),
          all(tapply(d$controls,d$variable,sum)==96))
z <- d[d$reference==0,]
tol <- function(x) pmax(.005,pmin(.02,.05*x))
bad <- (z$aor+tol(z$aor))^2 < (z$al-tol(z$al))*(z$au-tol(z$au)) |
       (z$aor-tol(z$aor))^2 > (z$al+tol(z$al))*(z$au+tol(z$au))
stopifnot(sum(bad)==10)
# For each contrast even the maximum Bernoulli information n/4 within
# each group yields this lower bound on the model-based log OR SE.
n <- z$cases+z$controls
ref <- d[d$reference==1,]
nr <- (ref$cases+ref$controls)[match(z$variable,ref$variable)]
min_se <- 2*sqrt(1/n+1/nr)
max_se <- log((z$au+tol(z$au))/(z$al-tol(z$al)))/(2*qnorm(.975))
out <- data.frame(z[c("variable","level","aor","al","au")], n, nr, min_se,
                  max_se, width_impossible=max_se<min_se,center_impossible=bad)
write.csv(out,"widths.csv",row.names=FALSE)
print(out[out$width_impossible,])
