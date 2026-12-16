# Independent check of the entire deletion search, using fixed c,d and a/b.
d <- read.csv("inputs.csv")
p <- subset(d,variable=="Support from partner")
p <- p[order(p$reference),]
age <- subset(d,variable=="Age group (years)" & reference==0)
z <- qnorm(.975)
saved <- read.csv("possible_subsets.csv")
for (h in c(.005,.02)) {
  res <- list()
  for (b in seq_len(p$controls[1])) {
    parts <- expand.grid(c=seq_len(p$cases[2]),d=seq_len(p$controls[2]))
    ratio <- (p$cor[1]-h)*b*parts$c/parts$d
    last <- pmin(p$cases[1],floor((p$cor[1]+h)*b*parts$c/parts$d+1e-10))
    first <- pmax(1,ceiling(ratio-1e-10))
    k <- which(last>=first)
    cells <- parts[rep(k,last[k]-first[k]+1),]
    a <- unlist(Map(seq.int, first[k],last[k]))
    odds <- a*cells$d/(b*cells$c)
    sd <- sqrt(1/a+1/b+1/cells$c+1/cells$d)
    ok <- abs(odds*exp(-z*sd)-p$cl[1])<=h+1e-10 & abs(odds*exp(z*sd)-p$cu[1])<=h+1e-10
    if(any(ok)) res[[as.character(b)]] <- data.frame(a=a[ok],b=b,c=cells$c[ok],d=cells$d[ok])
  }
  rows <- do.call(rbind,res)
  hit <- subset(saved,tolerance==h)
  stopifnot(nrow(rows)==nrow(hit),setequal(do.call(paste,rows),do.call(paste,hit[3:6])))
  minse <- with(rows,min(sqrt(4/(a+c)+4/(b+d))))
  maxse <- log((age$cu+h)/(age$cl-h))/(2*z)
  stopifnot(minse>maxse)
  print(c(band=h,count=nrow(rows),max_n=max(rowSums(rows)),min_se=minse,max_se=maxse))
}

# Check the follow-up by varying the cells in the opposite group.
fixed <- read.csv("fixed_margins.csv")
for (type in c("support","outcome")) {
  if(type=="support") {
    g <- expand.grid(b=1:150,d=1:400)
    g$a <- 151-g$b
    g$c <- 401-g$d
  } else {
    g <- expand.grid(c=1:175,d=1:375)
    g$a <- 176-g$c
    g$b <- 376-g$d
  }
  beta <- with(g,log(a/b)-log(c/d))
  radius <- with(g,z*sqrt(1/a+1/b+1/c+1/d))
  err <- pmax(abs(exp(beta)-p$cor[1]),abs(exp(beta-radius)-p$cl[1]),abs(exp(beta+radius)-p$cu[1]))
  ans <- fixed[fixed$fixed==type,]
  stopifnot(nrow(g)==ans$positive_splits,
            sum(err<=.005)==ans$printed_hits,sum(err<=.02)==ans$wider_hits,
            abs(min(err)-ans$best_max_gap)<1.e-10,
            all(g[which.min(err),c("a","b","c","d")]==unlist(ans[8:11])))
  if(type=="support") {
    stopifnot(sum(err<=.02)==1, all(g[err<=.02,c("a","b","c","d")]==c(46,105,17,384)))
  } else stopifnot(min(err)>.02)
  print(ans)
}
