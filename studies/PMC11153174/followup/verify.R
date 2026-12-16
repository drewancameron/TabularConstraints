# Base R. Verify the integer projections independently and attach all ten
# endpoint examples to each of the existing adjusted witnesses.
options(stringsAsFactors=FALSE)
bits <- as.matrix(expand.grid(C=0:1,B=0:1,A=0:1)[,3:1])
codes <- paste0("n", apply(bits,1,paste0,collapse=""))
scores <- rowSums(bits)
check_items <- function(n) {
  stopifnot(all(n>=0),all(n%%1==0),all(rowSums(n)==621),
            all(sweep(n %*% bits,2,c(389,262,216),"-")==0))
}
thresholds <- read.csv("thresholds.csv")
ranges <- list(389:621,123:433,0:216)
for (i in 1:3) {
  z <- thresholds[thresholds$threshold==i,]
  n <- as.matrix(z[codes])
  check_items(n)
  stopifnot(identical(z$n_high,ranges[[i]]),all(n %*% (scores>=i)==z$n_high))
}
cond <- read.csv("conditional_counts.csv")
pairs <- read.csv("pairs.csv")
examples <- read.csv("endpoints.csv")
for (h in c(361,260)) {
  z <- cond[cond$at_least_two==h,]
  n <- as.matrix(z[codes])
  check_items(n)
  k <- if (h==361) 103 else 36
  # A high member can contribute to at most three decisions.
  # All health decisions beyond h require at least one low-member yes each.
  cap <- min(216,867 - 2*h - max(0,389-h))
  stopifnot(identical(z$all_three,0:cap),all(n %*% (scores>=2)==h),
            all(n[,"n111"]==z$all_three))
  p <- pairs[pairs$at_least_two==h,]
  ab <- expand.grid(a=0:k,b=0:(h-k))
  ab <- ab[ab$a+ab$b<=cap,]
  a <- p$all_three_adequate
  b <- p$all_three_inadequate
  stopifnot(!anyDuplicated(p[,2:3]),setequal(paste(a,b),paste(ab$a,ab$b)))
  finite <- a*b>0
  stopifnot(all(p$exact_or[a+b==0]=="undefined"),all(p$exact_or[a==0 & b>0]=="zero"),
            all(p$exact_or[b==0 & a>0]=="infinite"))
  fraction <- p$exact_or[finite]
  fraction <- ifelse(grepl("/",fraction),fraction,paste0(fraction,"/1"))
  frac <- do.call(rbind,strsplit(fraction,"/",fixed=TRUE))
  stopifnot(all(as.numeric(frac[,1])*(139-a[finite])*b[finite]==
                as.numeric(frac[,2])*(482-b[finite])*a[finite]))
  extrema <- range(a[finite]*(482-b[finite])/((139-a[finite])*b[finite]))
  for (kind in unique(examples$example)) {
    e <- examples[examples$at_least_two==h & examples$example==kind,]
    selection <- a==e$n111[1] & b==e$n111[2]
    stopifnot(sum(selection)==1)
    if (startsWith(kind,"positive")) {
      f <- a[selection]*(482-b[selection])/((139-a[selection])*b[selection])
      stopifnot(f==extrema[if (kind=="positive_min") 1 else 2])
    } else stopifnot(p$exact_or[selection]==kind)
  }
  cat("H",h,"verified pairs",nrow(p),"finite positive OR range",
      range(a[finite]*(482-b[finite])/((139-a[finite])*b[finite])),"\n")
}

tab <- read.csv("../inputs.csv",colClasses="character")
vars <- unique(tab$variable)
ref <- tab$reference=="1"
targets <- tab[!ref,]
check_or <- function(calc,fields,fit) {
  reported <- as.matrix(targets[fields])
  half <- matrix(0.5*10^(-nchar(sub("^[^.]+\\.","",reported))), ncol=3)
  x <- reported
  storage.mode(x) <- "double"
  wider <- pmax(half,pmin(.02,.05*x))
  delta <- calc - x
  out <- data.frame(fit=fit,targets[c("variable","level")],reported,calc,
                    delta,half,wider,n_printed_miss=rowSums(abs(delta)>half),
                    n_wider_miss=rowSums(abs(delta)>wider),row.names=NULL)
  names(out)[4:18] <- unlist(lapply(c("reported","calculated","delta","printed","wider"),
                       function(z) paste(z,c("point","lower","upper"),sep="_")))
  out
}
# Crude independent arithmetic from the counts, preserving Table 3 order.
a <- as.numeric(tab$cases)
b <- as.numeric(tab$controls)
j <- match(tab$variable,tab$variable)
stopifnot(identical(which(ref),unique(j)),all(tapply(a,tab$variable,sum)==139),
          all(tapply(b,tab$variable,sum)==482))
odds <- a*b[j]/(b*a[j])
width <- qnorm(.975)*sqrt(1/a+1/b+1/a[j]+1/b[j])
crude <- cbind(odds,odds*exp(-width),odds*exp(width))[!ref,]
cr <- check_or(crude,c("cor","cl","cu"),"direct")
stopifnot(all(which(cr$n_wider_miss>0)==6:8), sum(cr$n_wider_miss)==3,
          sum(cr$n_printed_miss)==6)

extensions <- function(g) {
  out <- list()
  for (h in c(361,260)) for (s in unique(examples$example)) {
    z <- examples[examples$at_least_two==h & examples$example==s,]
    m <- as.matrix(z[codes])
    check_items(rbind(colSums(m)))
    stopifnot(identical(z$outcome,c("adequate","inadequate")))
    # Match repeated profile indices to repeated item patterns in each stratum.
    parts <- list()
    for (y in 1:2) for (high in c(FALSE,TRUE)) {
      ids <- which((g$autonomy=="High")==high)
      ix <- rep(ids,g[[c("cases","controls")[y]]][ids])
      use <- (scores>=2)==(high==(h==361))
      patterns <- rep(which(use),m[y,use])
      stopifnot(length(ix)==length(patterns))
      parts[[length(parts)+1]] <- data.frame(profile=ix,pattern=patterns,event=2-y)
    }
    dat <- do.call(rbind,parts)
    d <- cbind(g[dat$profile,vars],bits[dat$pattern,],event=dat$event)
    stopifnot(all(colSums(d[c("A","B","C")])==c(389,262,216)),
              all((rowSums(d[c("A","B","C")])>=2)==((d$autonomy=="High")==(h==361))),
              all(tabulate(dat$profile[d$event==1],nrow(g))==g$cases),
              all(tabulate(dat$profile[d$event==0],nrow(g))==g$controls),
              all(table(factor(1-d$event,0:1),factor(dat$pattern,1:8))==m))
    out[[paste(h,s,sep="_")]] <- d
  }
  out
}
refit <- function(file) {
  g <- read.csv(file)
  stopifnot(identical(names(g),c(vars,"cases","controls")),!anyDuplicated(g[vars]),
            all(g$cases>=0),all(g$controls>=0),all(g$cases%%1==0),all(g$controls%%1==0))
  for (v in vars) {
    mask <- tab$variable==v
    g[[v]] <- factor(g[[v]],levels=tab$level[mask])
    stopifnot(!anyNA(g[[v]]),all(tapply(g$cases,g[[v]],sum)==a[mask]),
              all(tapply(g$controls,g[[v]],sum)==b[mask]))
  }
  extended <- extensions(g)
  # Projection onto original inputs was checked above for every extension.
  # Refit once, using grouped profiles with the exposure reconstructed from items.
  d <- extended[["361_positive_min"]]
  d$autonomy <- factor(ifelse(d$A+d$B+d$C>=2,"High","Low"),levels=c("Low","High"))
  z <- aggregate(cbind(cases=d$event,controls=1-d$event),by=d[c(vars,"A","B","C")],sum)
  if (basename(file)=="match_1.csv")
    write.csv(z,"extended_match_1.csv",row.names=FALSE)
  model <- glm(reformulate(vars,"cbind(cases,controls)"),family=binomial(),data=z,
               control=glm.control(epsilon=1e-13,maxit=100))
  stopifnot(model$converged,!model$boundary,model$rank==15,all(is.finite(coef(model))))
  beta <- coef(model)[-1]
  se <- sqrt(diag(vcov(model)))[-1]
  half <- qnorm(.975)*se
  vals <- exp(cbind(beta,beta-half,beta+half))
  adj <- check_or(vals,c("aor","al","au"),basename(file))
  stopifnot(sum(adj$n_wider_miss)==0,abs(max(se)-.65)<=.005)
  cat(basename(file),"verified extensions",length(extended),"adjusted misses at printed",
      sum(adj$n_printed_miss),"at wider",sum(adj$n_wider_miss),"largest SE",max(se),"\n")
  adj
}
files <- list.files("../joint",pattern="^match_[12456][.]csv$",full.names=TRUE)
stopifnot(length(files)==5)
write.csv(do.call(rbind,c(list(cr),lapply(files,refit))),"regression.csv",row.names=FALSE)
