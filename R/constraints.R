# Counts describe mutually exclusive levels within each outcome group.
# The order of levels in the input sets the treatment references.
outcomes <- c("cases", "controls")

validate_margins <- function(m) {
  stopifnot(all(c("variable", "level", outcomes) %in% names(m)), nrow(m) > 0,
            !anyNA(m[c("variable", "level", outcomes)]),
            all(nzchar(m$variable)), all(nzchar(m$level)),
            !anyDuplicated(m[c("variable", "level")]))
  for (g in outcomes) {
    x <- m[[g]]
    if (!is.numeric(x) || any(!is.finite(x) | x < 0 | x != floor(x)))
      stop("Each outcome count must be a nonnegative integer")
    totals <- tapply(x, m$variable, sum)
    if (length(unique(totals)) != 1 || totals[1] == 0)
      stop("Check the denominators and missing counts for ", g)
  }
}

# Sharp bounds when only the one-way counts of missing values are known.
# Include exactly the variables required for the model under consideration.
complete_case_bounds <- function(m, missing = "missing") {
  validate_margins(m)
  do.call(rbind, lapply(outcomes, function(g) {
    n <- sum(m[[g]][m$variable == m$variable[1]])
    absent <- tapply(m[[g]] * (m$level %in% missing), m$variable, sum)
    data.frame(group = g, minimum = max(0, n - sum(absent)), maximum = n - max(absent))
  }))
}

# Each row is a possible covariate profile. Incomplete rows remain in the
# table even when the regression uses only complete observations.
profile_model <- function(m, formula = ~ ., exclude = character()) {
  validate_margins(m)
  variables <- unique(as.character(m$variable))
  levels_by_var <- setNames(lapply(variables, function(v) {
    as.character(m$level[m$variable == v])
  }), variables)
  grid <- expand.grid(levels_by_var, KEEP.OUT.ATTRS = FALSE, stringsAsFactors = FALSE)
  predictors <- all.vars(terms(formula, data = grid))
  stopifnot(all(predictors %in% variables))
  if (!is.list(exclude)) {
    exclude <- setNames(rep(list(exclude), length(predictors)), predictors)
  } else if (is.null(names(exclude)) || !all(names(exclude) %in% variables)) {
    stop("Name each variable with excluded levels")
  }
  include <- rep(TRUE, nrow(grid))
  for (v in variables) {
    include <- include & !(grid[[v]] %in% exclude[[v]])
    grid[[v]] <- factor(grid[[v]], levels = levels_by_var[[v]])
  }
  kept <- droplevels(grid[include, , drop = FALSE])
  if (!nrow(kept)) stop("No profiles for the regression")
  X <- model.matrix(formula, kept, contrasts.arg = lapply(kept[predictors], function(x) {
    contr.treatment(levels(x))
  }))
  if (nrow(X) != sum(include) || anyDuplicated(colnames(X))) stop("Check the model matrix")
  list(margins = m, grid = grid, include = include, X = X)
}

check_counts <- function(model, counts) {
  stopifnot(is.matrix(counts), nrow(counts) == nrow(model$grid),
            identical(colnames(counts), outcomes), is.numeric(counts),
            all(is.finite(counts)), all(counts >= 0), all(counts == floor(counts)))
  for (v in names(model$grid)) {
    tab <- rowsum(counts, model$grid[[v]], reorder = FALSE)
    m <- model$margins[model$margins$variable == v, ]
    if (!all(tab[as.character(m$level), ] == as.matrix(m[outcomes])))
      stop("Incorrect margins for ", v)
  }
  invisible(TRUE)
}

# Ordinary unweighted, unconditional logistic regression on grouped counts.
# A contrast matrix can request any linear combination of coefficients.
identity_contrasts <- function(model) {
  nm <- colnames(model$X)
  C <- diag(length(nm))
  dimnames(C) <- list(nm, nm)
  C
}

wald <- function(b, se) {
  q <- qnorm(.975)
  data.frame(estimate = exp(b), lower = exp(b - q * se), upper = exp(b + q * se))
}

refit <- function(model, counts, C = identity_contrasts(model)) {
  check_counts(model, counts)
  stopifnot(identical(colnames(C), colnames(model$X)))
  y <- counts[model$include, , drop = FALSE]
  used <- rowSums(y) > 0
  X <- model$X[used, , drop = FALSE]
  fit <- glm.fit(X, y[used, , drop = FALSE], family = binomial(),
                 control = glm.control(epsilon = 1e-12, maxit = 75))
  if (!fit$converged || fit$boundary || fit$rank != ncol(X) ||
      any(fit$weights < 1e-10)) stop("Unstable fit, check rank and separation")
  # Re-evaluate the information at the final estimate, even at tight CI cutoffs.
  p <- fit$fitted.values
  V <- solve(crossprod(X, X * (rowSums(y)[used] * p * (1 - p))))
  ans <- wald(drop(C %*% fit$coefficients), sqrt(diag(C %*% V %*% t(C))))
  rownames(ans) <- rownames(C)
  ans
}

# Direct comparison with every other level and, where distinct, their union.
crude_comparisons <- function(m, variable, level, exclude = character()) {
  d <- m[m$variable == variable & !(m$level %in% exclude), ]
  i <- match(level, d$level)
  stopifnot(!is.na(i), nrow(d) > 1)
  base <- as.matrix(d[-i, outcomes])
  rownames(base) <- d$level[-i]
  if (nrow(base) > 1) base <- rbind(base, pooled = colSums(base))
  a <- d$cases[i]
  b <- d$controls[i]
  c0 <- base[, "cases"]
  d0 <- base[, "controls"]
  ok <- pmin(a, b, c0, d0) > 0
  out <- data.frame(variable, level, reference = rownames(base),
                    estimate = NA_real_, lower = NA_real_, upper = NA_real_)
  if (any(ok)) out[ok, c("estimate", "lower", "upper")] <-
    wald(log((a / b) * (d0[ok] / c0[ok])), sqrt(1/a + 1/b + 1/c0[ok] + 1/d0[ok]))
  out
}

# Rows name contrasts. Use NA for unreported CI endpoints.
# A scalar tolerance applies on the reported scale. For varying precision
# supply a matrix in the same layout as the targets.
tolerances <- function(target, tol) {
  if (length(tol) == 1) tol <- matrix(tol, nrow(target), ncol(target))
  if (!is.matrix(tol) || !identical(dim(tol), dim(target)) ||
      any(!is.finite(tol) | tol < 0) ||
      (!is.null(rownames(tol)) && !identical(rownames(tol), rownames(target))) ||
      (!is.null(colnames(tol)) && !identical(colnames(tol), names(target))))
    stop("Check tolerance values and their alignment with the targets")
  dimnames(tol) <- dimnames(target)
  tol
}

matches <- function(fit, target, tol = .005) {
  stopifnot(nrow(target) > 0, any(!is.na(target)),
            all(rownames(target) %in% rownames(fit)), all(names(target) %in% names(fit)))
  actual <- as.matrix(fit[rownames(target), names(target), drop = FALSE])
  want <- as.matrix(target)
  gap <- abs(actual - want)
  eps <- 8 * .Machine$double.eps * pmax(1, abs(want))
  all(is.na(want) | (is.finite(actual) & gap <= tolerances(target, tol) + eps))
}
