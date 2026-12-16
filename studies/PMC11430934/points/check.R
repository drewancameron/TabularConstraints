# Source from the study directory, using joint() from verify.R.
ex <- readtext("points/example.csv")
res <- joint(ex,d)
stopifnot(all(abs(res$delta_or)<=.02), !all(res$wider))
write.csv(res,"points/refits.csv",row.names=FALSE)
poss <- read.csv("points/overlap.csv")
stopifnot(identical(poss[[1]],0:10),ncol(poss)==nrow(ex)+1L)
totals <- as.integer(ex$cases)+as.integer(ex$controls)
sel <- ex$position=="manager" & ex$workdays=="5"
for(i in seq_len(nrow(poss))) {
  ex$controls <- as.numeric(poss[i,-1])
  ex$cases <- totals-ex$controls
  stopifnot(sum(ex$controls[sel])==i-1)
  now <- joint(ex,d)
  stopifnot(all(abs(now$delta_or-res$delta_or)<1e-8),
            all(abs(now$delta_lower-res$delta_lower)<1e-8),
            all(abs(now$delta_upper-res$delta_upper)<1e-8))
}
cat("Verified 11 point-only overlap examples.\n")
