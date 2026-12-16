# Independent direct checks using base R. Run in this directory.
d <- read.csv("inputs.csv", colClasses="character")
d$cases <- as.integer(d$cases)
d$controls <- as.integer(d$controls)
d$reference <- as.integer(d$reference)
vars <- unique(d$variable)
a <- d[d$reference==0,]
crude <- read.csv("crude.csv")
adj <- read.csv("adjusted.csv")
stopifnot(all(crude$level==a$level), all(adj$level==a$level))
z <- qnorm(.975)
width <- function(x,wide) {
  half <- 0.5*10^(-nchar(sub("^.*\\.","",x)))
  if (wide) pmax(half,pmin(.02,.05*as.numeric(x))) else half
}
target <- function(i,adjust=FALSE) {
  k <- if (adjust) c("aor","al","au") else c("cor","cl","cu")
  unlist(a[i,k],use.names=FALSE)
}
checkSE <- function(t,s,wide) {
  b <- width(t,wide)
  L <- log(as.numeric(t)-b)
  U <- log(as.numeric(t)+b)
  # Intersect all admissible SE ranges (log OR common to all 3).
  lo <- max(0,(L[3]-U[2])/(2*z),(L[1]-U[2])/z,(L[3]-U[1])/z)
  hi <- min((U[3]-L[2])/(2*z),(U[1]-L[2])/z,(U[3]-L[1])/z)
  if (hi<lo-1e-10) "wald_symmetry" else if (hi<s-1e-10) "se_bound" else "open"
}
for (i in seq_len(nrow(a))) {
  b <- rbind(d[d$variable==a$variable[i]&d$reference==1,],a[i,])
  y <- rep(c(1,0,1,0),as.vector(rbind(b$cases,b$controls)))
  indicator <- rep(0:1,b$cases+b$controls)
  m <- glm(y~indicator,
           family=binomial(),control=glm.control(epsilon=1e-13))
  s <- sqrt(vcov(m)[2,2])
  value <- exp(coef(m)[2]+c(0,-z,z)*s)
  stopifnot(m$converged, abs(value-unlist(crude[i,c("calc_or","calc_lower","calc_upper")]))<2e-5,
            abs(s-adj$min_se[i])<2e-7)
  for (tag in c("printed","wider")) {
    t <- target(i)
    fail <- c("or","lower","upper")[abs(value-as.numeric(t))>width(t,tag=="wider")+1e-10]
    stopifnot(crude[i,tag]==(if (length(fail)) paste(fail,collapse="+") else "pass"),
              adj[i,tag]==checkSE(target(i,TRUE),s,tag=="wider"))
  }
}
cat("Verified",nrow(a),"crude triples and adjusted interval conditions in both bands.\n")

# Table 1, Table 2, Table 3 and printed Table 4 row totals.
N <- 80L
cases <- 12+13+16
pop <- c(40,22,25+10,14+6+2+1,68,12,6+2)
ref <- c(40,34+12+12,15+30,57,12,68,72)
n4 <- c(40,22,35,23,12,12,8)
obs <- a$cases+a$controls
stopifnot(cases==41,N-cases==29+10,pop+ref==N,
          d$cases+d$controls==as.vector(rbind(obs,N-obs)),
          as.vector(tapply(d$cases,factor(d$variable,levels=vars),sum))==c(41,41,41,52,41,41,41))
print(data.frame(variable=vars,descriptive_n=pop,printed_n=n4,cell_n=obs))

# Enumerate every split within descriptive sizes in either orientation.
rows <- list()
for (i in seq_along(pop)) for (reverse in c(FALSE,TRUE)) {
  n <- if (reverse) ref[i] else pop[i]
  y <- seq(max(0,cases+n-N),min(cases,n))
  w <- cbind(event=y,other=n-y,ref_event=cases-y,ref_other=N-cases-n+y)
  ok <- apply(w>0,1,all)
  se <- sqrt(rowSums(1/w))
  val <- w[,1]*w[,4]/(w[,2]*w[,3])
  val <- cbind(val,val*exp(-z*se),val*exp(z*se))
  val[!ok,] <- NA_real_
  t <- target(i)
  delta <- abs(sweep(val,2,as.numeric(t),"-"))
  result <- data.frame(variable=vars[i],reversed=reverse,w,crude=val[,1],lower=val[,2],upper=val[,3])
  for (tag in c("printed","wider")) {
    good <- sweep(delta,2,width(t,tag=="wider"),"-")<1e-11
    result[[paste0(tag,"_point")]] <- ok & good[,1]
    result[[paste0(tag,"_triple")]] <- ok & apply(good,1,all)
    result[[paste0(tag,"_adjusted")]] <- ifelse(ok,
       vapply(se,function(v) checkSE(target(i,TRUE),v,tag=="wider"),""),"zero_cell")
  }
  rows[[length(rows)+1]] <- result
}
splits <- do.call(rbind,rows)
write.csv(splits,"splits.csv",row.names=FALSE,na="")
print(subset(splits,wider_point),digits=8)
# Confirm the exhaustive point and interval conclusions cited in the report.
stopifnot(nrow(splits)==316,
          !any(splits$wider_triple[splits$variable=="status"]),
          !any(splits$wider_point[!splits$reversed & splits$variable %in%
                           c("caste","status","morbidity")]))
hit <- subset(splits,wider_point & reversed & variable %in% c("caste","status","morbidity"))
stopifnot(nrow(hit)==3,hit$event==c(33,26,35),hit$wider_triple==c(TRUE,FALSE,TRUE))
