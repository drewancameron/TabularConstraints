# Recheck the saved integer tables with ordinary grouped binomial GLMs.
source("studies/akhtar_2025/setup.R")
output <- file.path(study, "results")
stopifnot(all(tapply(margins$cases, margins$variable, sum) == 4452),
          all(tapply(margins$controls, margins$variable, sum) == 4452))
print(complete_case_bounds(margins))

crude <- do.call(rbind, lapply(seq_len(nrow(reported)), function(i) {
  x <- reported[i, ]
  tab <- crude_comparisons(margins, x$variable, x$level, exclude = "missing")
  expected <- data.frame(estimate = x$crude, lower = x$crude_lower, upper = x$crude_upper)
  tab$matched <- vapply(seq_len(nrow(tab)), function(j) {
    observed <- tab[j, names(expected), drop = FALSE]
    rownames(observed) <- rownames(expected)
    matches(observed, expected)
  }, logical(1))
  stopifnot(identical(tab$reference[tab$matched], x$reference))
  tab
}))
print(crude, row.names = FALSE)
write.csv(crude, file.path(output, "crude.csv"), row.names = FALSE)

# Use the formula interface and individual rows as an independent check
# on grouped fits, treatment coding, denominators and CI calculations.
individual_fit <- function(d) {
  for (v in names(model$grid)) d[[v]] <- factor(d[[v]], levels = levels(model$grid[[v]]))
  cases <- d[rep(seq_len(nrow(d)), d$cases), ]
  controls <- d[rep(seq_len(nrow(d)), d$controls), ]
  people <- rbind(cases, controls)
  people$y <- rep(1:0, c(nrow(cases), nrow(controls)))
  fit <- glm(y ~ vax + bmi + smoke + income, family = binomial(), data = people,
             subset = smoke != "missing" & income != "missing",
             control = glm.control(epsilon = 1e-12))
  stopifnot(fit$converged, !fit$boundary)
  terms <- coef(summary(fit))[terms_reported, , drop = FALSE]
  b <- terms[, "Estimate"]
  radius <- qnorm(.975) * terms[, "Std. Error"]
  data.frame(estimate = exp(b), lower = exp(b - radius), upper = exp(b + radius))
}

check_example <- function(d) {
  for (v in names(model$grid)) {
    stopifnot(identical(d[[v]], as.character(model$grid[[v]])))
  }
  counts <- as.matrix(d[outcomes])
  fit <- refit(model, counts, C)
  individual <- individual_fit(d)
  stopifnot(matches(fit, target, tol = .005), matches(individual, target, tol = .005))
  overlap <- sum(d$cases[d$income == "missing" & d$smoke == "missing"])
  vaccinated <- sum(d$cases[d$vax == "yes" & d$smoke == "current"])
  n <- sum(counts[model$include, ])
  stopifnot(n == 8667 + overlap)
  discrepancy <- max(abs(fit[terms_reported, ] - target), abs(individual - target))
  list(n = n, overlap = overlap, vaccinated = vaccinated, fit = fit, discrepancy = discrepancy)
}

for (name in c("overlap", "vaccinated_current")) {
  tables <- read.csv(file.path(output, paste0(name, ".csv.gz")))
  possible <- if (name == "overlap") 0:5 else 0:308
  stopifnot(identical(sort(unique(tables$k)), possible))
  errors <- vapply(split(tables, tables$k), function(d) {
    result <- check_example(d)
    observed <- if (name == "overlap") result$overlap else result$vaccinated
    stopifnot(all(d$k == observed))
    result$discrepancy
  }, numeric(1))
  cat(sprintf("%s verified at %d distinct values, max discrepancy %.9f\n",
              name, length(errors), max(errors)))
}

probes <- read.csv(file.path(output, "contrasts.csv"))
stopifnot(identical(unique(probes$probe), c(.5, 1, 2.16, 6)))
fits <- do.call(rbind, lapply(split(probes, probes$probe), function(d) {
  result <- check_example(d)
  fit <- result$fit
  stopifnot(result$overlap == 0, abs(fit["never_vs_current", "estimate"] - d$probe[1]) <= .005)
  data.frame(probe = d$probe[1], n = result$n, contrast = rownames(fit),
             constrained = rownames(fit) %in% terms_reported, fit)
}))
write.csv(fits, file.path(output, "contrast_fits.csv"), row.names = FALSE)
print(fits[fits$contrast == "never_vs_current", ], row.names = FALSE)
