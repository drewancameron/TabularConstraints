# Run after or instead of enumerate.R from this directory.
# Exploratory subset sensitivity. No assumption that this rule was actually used.
source("enumerate.R")

# If one and two flags on OTHER variables account for shared exclusions,
# their union is two or three children. Vary every possible distribution of
# omitted cases and predictor categories, retaining the published full margins.
subset_hits <- function(i, removed, cases_out) {
  hits <- list()
  for (level_out in 0:removed) {
    x <- inputs[i, ]
    x$n_level <- x$n_level - level_out
    x$n_reference <- x$n_reference - (removed - level_out)
    x$n_stunted <- x$n_stunted - cases_out
    # Keep the reference coding as printed in Table 3 for this sensitivity.
    d <- enumerate(x, FALSE)
    if (any(d$sensitivity)) {
      hits[[length(hits) + 1L]] <- data.frame(removed, cases_out, level_out, d[d$sensitivity, ])
    }
  }
  do.call(rbind, hits)
}

# Counts of the two binary predictors can be coupled arbitrarily within
# each (included, stunted) stratum because no joint margins are supplied.
couple <- function(total, first, second, included, stunted) {
  both <- min(first, second)
  data.frame(included, stunted, small_family = c(1, 1, 0, 0), poor_diet = c(1, 0, 1, 0),
             n = c(both, first - both, second - both, total - max(first, second)))
}

witness <- function(f, d) {
  n_out <- f$removed
  y_out <- f$cases_out
  y <- inputs$n_stunted[1] - y_out
  n <- sum(inputs[1, c("n_level", "n_reference")])
  out_f <- min(f$level_out, y_out)
  out_d <- min(d$level_out, y_out)
  w <- rbind(
    couple(y, f$table3_level_stunted, d$table3_level_stunted, 1, 1),
    couple(n - n_out - y, f$table3_level_not_stunted, d$table3_level_not_stunted, 1, 0),
    couple(y_out, out_f, out_d, 0, 1),
    couple(n_out - y_out, f$level_out - out_f, d$level_out - out_d, 0, 0)
  )
  stopifnot(all(w$n >= 0), sum(w$n) == n, sum(w$n * w$stunted) == inputs$n_stunted[1],
            sum(w$n * w$small_family) == inputs$n_level[1],
            sum(w$n * w$poor_diet) == inputs$n_level[2])
  for (i in 1:2) {
    x <- w[[i + 2]]
    fit <- glm(stunted ~ x, family = binomial(), data = w, weights = n,
               subset = included == 1 & n > 0, control = glm.control(epsilon = 1e-12))
    triplet <- exp(coef(fit)[2] + c(0, -z, z) * sqrt(vcov(fit)[2, 2]))
    stopifnot(all(abs(triplet - unlist(inputs[i, c("published_OR", "published_lower", "published_upper")])) <= sensitivity_tolerance))
  }
  w
}

pairs <- examples <- list()
for (removed in 2:3) {
  for (cases_out in 0:removed) {
    family_hits <- subset_hits(1, removed, cases_out)
    diet_hits <- subset_hits(2, removed, cases_out)
    if (is.null(family_hits) || is.null(diet_hits)) next
    for (i in seq_len(nrow(family_hits))) for (j in seq_len(nrow(diet_hits))) {
      f <- family_hits[i, ]
      d <- diet_hits[j, ]
      id <- length(pairs) + 1L
      pairs[[id]] <- data.frame(id, rbind(f, d))
      examples[[id]] <- data.frame(id, witness(f, d))
    }
  }
}
stopifnot(length(pairs) > 0)
paired <- do.call(rbind, pairs)
write.csv(paired, "subset_fits.csv", row.names = FALSE)
write.csv(do.call(rbind, examples), "subset_witnesses.csv", row.names = FALSE)
print(paired[, c("id", "removed", "cases_out", "predictor", "OR", "lower", "upper", "printed")])
