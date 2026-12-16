# Construct independent examples for every candidate count on each axis.
# This is a feasibility search, not a sample from a probability distribution.
source("studies/akhtar_2025/setup.R")
output <- file.path(study, "results")
dir.create(output, showWarnings = FALSE)
find_table <- function(group, levels, k) {
  pair <- pair_constraint(model, group, levels, k)
  for (seed in 1:12) {
    set.seed(seed)
    result <- search_counts(model, target, counts = random_counts(model, pair),
                            fixed = pair$mask, steps = 900)
    # Leave a small buffer for differences in when GLM implementations
    # evaluate the information matrix during the final iteration.
    if (result$matched && max(abs(result$fit - target)) < .00498) {
      stopifnot(sum(result$counts[pair$mask]) == k)
      return(data.frame(seed, model$grid, result$counts))
    }
  }
  message("Unresolved for ", k)
  NULL
}

scan_counts <- function(levels, values, name) {
  examples <- lapply(values, function(k) {
    if (k %% 25 == 0) message(name, " ", k)
    x <- find_table("cases", levels, k)
    if (!is.null(x)) data.frame(k, x)
  })
  if (any(vapply(examples, is.null, logical(1)))) stop("Incomplete search for ", name)
  out <- gzfile(file.path(output, paste0(name, ".csv.gz")), "wt")
  on.exit(close(out))
  write.csv(do.call(rbind, examples), out, row.names = FALSE, quote = FALSE)
}
scan_counts(c(smoke = "missing", income = "missing"), 0:5, "overlap")
scan_counts(c(vax = "yes", smoke = "current"), 0:308, "vaccinated_current")
