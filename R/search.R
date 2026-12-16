# Specify the size of one intersection, e.g. vaccinated AND current smokers.
pair_constraint <- function(model, group, levels, k) {
  grid <- model$grid
  stopifnot(group %in% outcomes, length(levels) == 2, length(names(levels)) == 2,
            !anyDuplicated(names(levels)),
            all(names(levels) %in% names(grid)), k == floor(k))
  levels <- levels[names(grid)[names(grid) %in% names(levels)]]
  m <- model$margins
  totals <- vapply(names(levels), function(v) {
    m[[group]][m$variable == v & m$level == levels[[v]]]
  }, numeric(1))
  n <- sum(m[[group]][m$variable == names(levels)[1]])
  if (k < max(0, sum(totals) - n) || k > min(totals)) stop("Impossible intersection")
  mask <- matrix(FALSE, nrow(grid), 2, dimnames = list(NULL, outcomes))
  mask[, group] <- grid[[names(levels)[1]]] == levels[1] &
                    grid[[names(levels)[2]]] == levels[2]
  list(group = group, levels = levels, k = k, mask = mask)
}

# Generate counts by permuting labels separately within each outcome.
random_counts <- function(model, pair = NULL) {
  m <- model$margins
  grid <- model$grid
  counts <- matrix(0, nrow(grid), 2, dimnames = list(NULL, outcomes))
  for (g in outcomes) {
    index <- 1
    stride <- 1
    for (v in names(grid)) {
      n <- m[[g]][m$variable == v]
      labels <- rep(seq_along(n) - 1L, n)[sample.int(sum(n))]
      if (!is.null(pair) && g == pair$group && v %in% names(pair$levels)) {
        flag <- labels == match(pair$levels[[v]], levels(grid[[v]])) - 1L
        if (v == names(pair$levels)[1]) {
          labels <- labels[order(!flag)]
          n_first <- sum(flag)
        } else {
          dest <- seq_along(flag) <= pair$k |
            (seq_along(flag) > n_first & seq_along(flag) <= n_first + sum(flag) - pair$k)
          labels[order(!dest)] <- labels[order(!flag)]
        }
      }
      index <- index + stride * labels
      stride <- stride * length(n)
    }
    counts[, g] <- tabulate(index, nrow(grid))
  }
  if (!is.null(pair)) stopifnot(sum(counts[pair$mask]) == pair$k)
  counts
}

# A move takes one subject each from cells i and j of one outcome,
# exchanges a single label, and puts them into k and l.
swap_moves <- function(model, fixed = NULL) {
  grid <- model$grid
  p <- nrow(grid)
  ij <- combn(seq_len(p), 2)
  i <- ij[1, ]
  j <- ij[2, ]
  stride <- 1
  moves <- list()
  for (v in names(grid)) {
    x <- as.integer(grid[[v]])
    delta <- stride * (x[j] - x[i])
    k <- i + delta
    l <- j - delta
    moves[[v]] <- cbind(i, j, k, l)[delta != 0 & k != j, , drop = FALSE]
    stride <- stride * nlevels(grid[[v]])
  }
  M <- do.call(rbind, moves)
  M <- rbind(M, M + p)
  if (!is.null(fixed)) {
    stopifnot(is.matrix(fixed), nrow(fixed) == p, ncol(fixed) == 2, !anyNA(fixed))
    f <- matrix(fixed[M], ncol = 4)
    M <- M[f[, 1] + f[, 2] == f[, 3] + f[, 4], , drop = FALSE]
  }
  M
}

# Newton iterations on the small grouped table. Warm-start from the last fit.
# refit() independently verifies results using glm.fit before reporting.
local_fit <- function(model, counts, b, C) {
  X <- model$X
  y <- counts[model$include, 1]
  n <- rowSums(counts)[model$include]
  for (i in 1:30) {
    p <- plogis(drop(X %*% b))
    w <- p * (1 - p)
    V <- tryCatch(chol2inv(chol(crossprod(X, X * (n*w)))), error = function(e) NULL)
    if (is.null(V)) return(NULL)
    step <- V %*% crossprod(X, y - n*p)
    if (any(!is.finite(step))) return(NULL)
    if (max(abs(step)) < 1e-9) break
    if (i == 30) return(NULL)
    b <- b + drop(step) / max(1, max(abs(step)) / 3)
  }
  se <- sqrt(diag(C %*% V %*% t(C)))
  list(b = b, theta = c(drop(C %*% b), se), V = V, p = p, w = w, n = n)
}

# First derivatives of log ORs and SEs with respect to each cell count.
# Differentiate the score X'(y - np) = 0 and V = (X' diag(nw) X)^-1.
cell_influence <- function(model, fit, C) {
  X <- model$X
  S <- X %*% fit$V
  A <- S %*% t(C)
  B <- sweep(A^2, 2, -2 * tail(fit$theta, nrow(C)), "/")
  indirect <- S %*% crossprod(X, B * (fit$n * fit$w * (1 - 2 * fit$p)))
  D <- matrix(0, 2 * nrow(model$grid), 2 * nrow(C))
  for (g in 1:2) {
    r <- (g == 1) - fit$p
    rows <- which(model$include) + (g - 1) * nrow(model$grid)
    D[rows, ] <- cbind(A * r, B * fit$w + indirect * r)
  }
  D
}

search_counts <- function(model, target, C = identity_contrasts(model),
                          counts = random_counts(model), steps = 500, tol = .005, fixed = NULL) {
  check_counts(model, counts)
  stopifnot(identical(colnames(C), colnames(model$X)),
            identical(names(target), c("estimate", "lower", "upper")),
            all(is.finite(target$estimate)), all(as.matrix(target) > 0, na.rm = TRUE),
            steps > 0)
  C <- C[rownames(target), , drop = FALSE]
  # Aim inside the intersection of the rounding intervals on the log scale.
  h <- tolerances(target, tol)
  h <- pmin(h, as.matrix(target) / 2)
  width <- log(target$upper / target$lower) / 2
  lo <- pmax(log(target$estimate - h[, "estimate"]), log(target$lower - h[, "lower"]) + width,
             log(target$upper - h[, "upper"]) - width, na.rm = TRUE)
  hi <- pmin(log(target$estimate + h[, "estimate"]), log(target$lower + h[, "lower"]) + width,
             log(target$upper + h[, "upper"]) - width, na.rm = TRUE)
  goal <- c((lo + hi)/2, width/qnorm(.975))
  weight <- c(rep(1, nrow(C)), rep(10, nrow(C)))
  weight[is.na(goal)] <- 0
  goal[is.na(goal)] <- 0
  all_moves <- swap_moves(model, fixed)
  fit <- local_fit(model, counts, rep(0, ncol(C)), C)
  if (is.null(fit)) stop("Try a different initial table")
  for (it in seq_len(steps)) {
    r <- (goal - fit$theta) * weight
    actual <- wald(head(fit$theta, nrow(C)), tail(fit$theta, nrow(C)))
    rownames(actual) <- rownames(target)
    if (matches(actual, target, tol)) break
    M <- all_moves[counts[all_moves[, 1]] > 0 & counts[all_moves[, 2]] > 0, , drop = FALSE]
    if (!nrow(M)) break
    D <- sweep(cell_influence(model, fit, C), 2, weight, "*")
    J <- D[M[, 3], , drop = FALSE] + D[M[, 4], , drop = FALSE] -
         D[M[, 1], , drop = FALSE] - D[M[, 2], , drop = FALSE]
    norm <- rowSums(J^2)
    gain <- drop(J %*% r)
    size <- pmin(counts[M[, 1]], counts[M[, 2]], pmax(1, round(gain / pmax(1e-30, norm))))
    best <- which.max(size * (2*gain - size*norm))
    idx <- M[best, ]
    s <- size[best]
    improved <- FALSE
    repeat {
      trial <- counts
      trial[idx] <- trial[idx] + c(-s, -s, s, s)
      f <- local_fit(model, trial, fit$b, C)
      if (!is.null(f) && sum(((goal - f$theta)*weight)^2) < sum(r^2)) {
        improved <- TRUE
        counts <- trial
        fit <- f
        break
      }
      if (s == 1) break
      s <- floor(s/2)
    }
    if (!improved) break
  }
  result <- refit(model, counts, C)
  list(counts = counts, fit = result, matched = matches(result, target, tol), steps = it)
}
