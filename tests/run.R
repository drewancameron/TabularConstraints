# Small known-answer cases. Uses only base R and the standard stats package.
source("R/constraints.R")
source("R/search.R")
source("R/explore.R")
m <- data.frame(variable = rep(c("A", "B"), each = 2), level = rep(c("no", "yes"), 2),
                cases = c(5, 5, 3, 7), controls = c(6, 4, 3, 7))
model <- profile_model(m)
target <- data.frame(estimate = 1.50, lower = .25, upper = 8.87, row.names = "Ayes")
assess <- function(n) matches(refit(model, n), target)
# A and B can intersect in 2:5 cases and 1:4 controls. The reported fit
# picks out the four tables where the two intersection counts sum to six.
exact <- enumerate_counts(model, assess)
stopifnot(exact$complete, exact$visited == 16, length(exact$tables) == 4,
          all(vapply(exact$tables, function(n) sum(n[4, ]) == 6, logical(1))))
impossible <- transform(target, upper = 8.00)
none <- enumerate_counts(model, function(n) matches(refit(model, n), impossible, tol = .02))
stopifnot(none$complete, !length(none$tables))
stopifnot(!enumerate_counts(model, assess, limit = 4)$complete,
          !enumerate_counts(model, function(n) NA)$complete)
stopifnot(inherits(try(profile_model(transform(m, cases = c(4, 5, 3, 7))), silent = TRUE), "try-error"))
set.seed(39)
# Reversed variable order must still give the requested intersection.
pair <- pair_constraint(model, "controls", c(B = "yes", A = "yes"), 1)
n <- random_counts(model, pair)
check_counts(model, n)
stopifnot(n[4, "controls"] == 1)
fixed <- search_counts(model, target, counts = n, fixed = pair$mask)
stopifnot(fixed$matched, fixed$counts[4, "controls"] == 1)

# The strict set here is disconnected under single swaps.
frozen <- sample_counts(model, exact$tables[[1]], target, 25, "exchangeable")
stopifnot(!frozen$accepted)
# These widths admit both sums 6 and 7, a connected set of seven states.
tol <- matrix(c(.02, .02, .25), nrow = 1)
seven <- enumerate_counts(model, function(n) matches(refit(model, n), target, tol))
stopifnot(seven$complete, length(seven$tables) == 7)
for (prior in c("uniform_tables", "exchangeable")) {
  chain <- sample_counts(model, exact$tables[[2]], target, 1200, prior, tol)
  stopifnot(chain$accepted > 0, !chain$unstable,
            all(apply(chain$draws[4, , ], 2, sum) %in% c(6, 7)))
  key <- function(n) paste(n[4, ], collapse = "/")
  observed <- apply(chain$draws, 3, key)
  keys <- vapply(seven$tables, key, character(1))
  weights <- if (prior == "uniform_tables") rep(1, 7) else
    vapply(seven$tables, function(n) exp(-sum(lfactorial(n))), numeric(1))
  stopifnot(all(observed %in% keys),
            max(abs(table(factor(observed, levels = keys))/length(observed) -
                    weights/sum(weights))) < .10)
}
# A higher-dimensional example. Each group has one person per level of three binary variables.
m3 <- data.frame(variable = rep(c("A", "B", "C"), each = 2),
                 level = rep(c("no", "yes"), 3), cases = 1, controls = 1)
model3 <- profile_model(m3)
stopifnot(enumerate_counts(model3, function(n) TRUE)$visited == 16)
stopifnot(matches(data.frame(x = 3.42), data.frame(x = 3.44), .02),
          matches(data.frame(x = 3.46), data.frame(x = 3.44), .02),
          !matches(data.frame(x = 3.47), data.frame(x = 3.44), .02))

source("studies/akhtar_2025/setup.R")
stopifnot(all(complete_case_bounds(margins)$minimum == c(4215, 4452)),
          all(complete_case_bounds(margins)$maximum == c(4220, 4452)))
set.seed(1)
example <- search_counts(model, target)
stopifnot(example$matched)
# Model-specific denominators use only the required variables unless
# the user supplies an explicit common mask.
smoking <- profile_model(margins, ~ smoke, exclude = "missing")
common <- profile_model(margins, ~ smoke, exclude = list(smoke = "missing", income = "missing"))
stopifnot(sum(example$counts[smoking$include, ]) == 8899,
          identical(model$include, common$include),
          abs(refit(smoking, example$counts)["smokecurrent", "estimate"] -
                (308 * 2226) / (332 * 1801)) < 1e-8)
separated <- suppressWarnings(try(refit(profile_model(margins), example$counts), silent = TRUE))
stopifnot(inherits(separated, "try-error"))
# Compare grouped GLM to individual rows, with formula-based treatment coding.
d <- cbind(model$grid, example$counts)
individual <- rbind(d[rep(seq_len(nrow(d)), d$cases), ], d[rep(seq_len(nrow(d)), d$controls), ])
individual$y <- rep(c(1, 0), c(4452, 4452))
fit <- glm(y ~ vax + bmi + smoke + income, family = binomial(), data = individual,
           subset = smoke != "missing" & income != "missing", control = glm.control(epsilon = 1e-12))
stopifnot(max(abs(exp(coef(fit)) - refit(model, example$counts)$estimate)) < 1e-7)
message("All checks passed")
