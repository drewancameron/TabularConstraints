# Using the R tools

The implementation covers categorical predictors, a binary outcome, an ordinary unweighted logistic model and model-based 95% Wald limits. It stores a table with one row per possible profile and two columns of integers, `cases` and `controls`. Run from the project root.

## Start with a verified example

```r
source("studies/akhtar_2025/setup.R")  # sources constraints.R and search.R
source("R/explore.R")
set.seed(1)
result <- search_counts(model, target)
stopifnot(result$matched)
head(cbind(model$grid, result$counts))
refit(model, result$counts, C)
```

To adapt [setup.R](../studies/akhtar_2025/setup.R), provide one row per level in [this layout](../studies/akhtar_2025/margins.csv). Use explicit labels for unknowns. The first included level of each variable is its reference. Inspect `colnames(model$X)`. The target data frame has contrast names as row names and columns `estimate`, `lower`, `upper` on the OR scale. Record the source precision separately since CSV parsing drops trailing zeroes. Use NA only where no limit was reported. A contrast matrix has one column per model coefficient in model order. Subtract two rows of `identity_contrasts(model)` to compare two non-reference levels.

```r
complete_case_bounds(margins)
crude_comparisons(margins, "smoke", "current", exclude = "missing")
# The same allocation supports different analysis masks.
smoking <- profile_model(margins, ~ smoke, exclude = "missing")
refit(smoking, result$counts)
sum(result$counts[smoking$include, ])  # 8,899
sum(result$counts[model$include, ])    # depends on missingness overlap
```

A character vector in `exclude` applies to the predictors in the formula. A named list such as `list(smoke = "missing", income = "missing")` specifies the exact exclusions, even if the formula omits one of these variables. The default includes every level. Never treat a failed or separated fit as evidence of incompatibility.

## Set tolerances and seek a specified allocation

`matches(fit, target, tol)` checks every available target component simultaneously. The default ±0.005 models two-decimal reporting. A sensitivity analysis can use a scalar or a matrix aligned to the target rows and columns. Keep the decision and the numerical loss distinct.

```r
tol <- matrix(.005, nrow(target), ncol(target), dimnames = dimnames(target))
tol["bmiabove30", ] <- c(.02, .01, .02)  # illustrative sensitivity only
matches(result$fit, target, tol)

# Fix an intersection and search over the remaining degrees of freedom.
pair <- pair_constraint(model, "cases", c(vax = "yes", smoke = "current"), 0)
set.seed(1)
initial <- random_counts(model, pair)
hit <- search_counts(model, target, counts = initial, fixed = pair$mask, steps = 900)
stopifnot(hit$matched, sum(hit$counts[pair$mask]) == 0)
```

`fixed` preserves the initial sum of counts under one mask. Supply a valid initial table. For extra fixed cross-tabs or forbidden cells, restrict the moves and recheck the constraints in the final verifier. The built-in margin checker only enforces the supplied one-way counts. [generate.R](../studies/akhtar_2025/generate.R) repeats the calculation at every possible intersection size. [contrasts.R](../studies/akhtar_2025/contrasts.R) adds a temporary search objective for an unreported contrast.

The search swaps labels within outcome groups using integer profile counts. A Newton fit and derivatives of the fitted log ORs and SEs rank candidate swaps, including swaps of several people at once. The objective aims at a central log OR and a SE derived from the CI width. SE discrepancies receive a factor of 10 before squaring to help steer the search. A move is accepted only after refitting improves that loss. The final check uses `glm.fit` and the actual OR and CI endpoint bands. A failed search may reflect the objective, local minima or numerical issues. Try dispersed starts and retain near misses. The profile grid grows multiplicatively and the move list quadratically in the number of profiles.

## Exhaustive check on a small example

```r
source("R/constraints.R")
source("R/search.R")
source("R/explore.R")
m <- data.frame(variable = rep(c("A", "B"), each = 2), level = rep(c("no", "yes"), 2),
                cases = c(5, 5, 3, 7), controls = c(6, 4, 3, 7))
toy <- profile_model(m)
goal <- data.frame(estimate = 1.50, lower = .25, upper = 8.87, row.names = "Ayes")
assess <- function(n) {
  fit <- tryCatch(refit(toy, n), error = function(e) NULL)
  if (is.null(fit)) return(NA)  # investigate before claiming exclusion
  matches(fit, goal)
}
ok <- enumerate_counts(toy, assess)
stopifnot(ok$complete, ok$visited == 16, length(ok$tables) == 4)
goal$upper <- 8.00
none <- enumerate_counts(toy, assess)
stopifnot(none$complete, length(none$tables) == 0)
```

The two binary classes can intersect in 2–5 cases and 1–4 controls. All 16 tables can be checked. The original fit matches four, while the changed upper endpoint rules out all 16 at the stated precision. An assessment returns TRUE, FALSE or NA for unresolved. `complete` requires no unknown assessments and no truncation. The default limit is 10,000 tables. Enumeration stores all accepted tables in memory.

## Discrete MCMC

`sample_counts(model, initial, target, steps, prior, tol, C, fixed)` starts at a verified match. Each proposal is uniformly chosen from the fixed list of directed within-outcome swaps. Every reverse move occurs with equal multiplicity. Infeasible or rejected moves retain the current state. The observation model assigns mass one inside all tolerance bands and zero outside. It conditions on stable, estimable fits. Numerical failures are counted in `unstable` and need investigation.

- `prior = "exchangeable"` gives equal prior weight to labelled assignments within each outcome under fixed margins. Count-table mass is proportional to 1/∏ nᵢ!. For a swap from i,j to k,l the acceptance ratio inside the bands is nᵢ nⱼ / ((nₖ + 1)(nₗ + 1)), capped at one.
- `prior = "uniform_tables"` weights distinct integer tables equally. All feasible matching proposals are accepted.

These priors answer different questions. State the choice and test prior sensitivity before drawing conclusions. The sampled posterior is conditional on all modelling and tolerance choices. The array `draws[profile, outcome, iteration]` includes repeated states. Do not discard repetitions. The [test script](../tests/run.R) compares both chains with exact probabilities on a connected seven-state example. It also shows a four-state example in which a single-swap chain cannot move. The [study demonstration](../studies/akhtar_2025/sampler.R) shows how to check multiple starts. Optional package `posterior` supplies R-hat and effective sample sizes.
