# A mixing diagnostic, not an estimate of posterior probabilities.
source("studies/akhtar_2025/setup.R")
source("R/explore.R")
output <- file.path(study, "results")
data <- read.csv(file.path(output, "vaccinated_current.csv.gz"))
starts <- c(0, 100, 200, 308)
index <- with(model$grid, vax == "yes" & smoke == "current")
for (tol in c(.005, .02)) {
  traces <- sapply(starts, function(k) {
    set.seed(700 + k)
    initial <- as.matrix(data[data$k == k, outcomes])
    # The intersection is free to change here.
    chain <- sample_counts(model, initial, target, steps = 4000,
                           prior = "exchangeable", tol = tol)
    trace <- colSums(chain$draws[index, "cases", ])
    cat(sprintf("tol %.3f, start %3d, moved %d/%d, unstable %d, visited %d to %d\n",
                tol, k, chain$accepted, chain$steps, chain$unstable, min(trace), max(trace)))
    trace
  })
  kept <- traces[1001:4000, ]
  if (requireNamespace("posterior", quietly = TRUE)) {
    print(c(rhat = posterior::rhat(kept), ess_bulk = posterior::ess_bulk(kept),
            ess_tail = posterior::ess_tail(kept)))
  }
}
