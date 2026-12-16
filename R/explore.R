# source R/constraints.R and R/search.R first.

# Exhaustive enumeration for small problems. Walk unique count vectors,
# never permutations of exchangeable people. At each cell, all remaining
# counts for a level must be used if this is its last possible cell.
enumerate_counts <- function(model, assess, limit = 10000L) {
  grid <- model$grid
  m <- model$margins
  indices <- do.call(cbind, lapply(names(grid), function(v) {
    which(m$variable == v)[as.integer(grid[[v]])]
  }))
  last <- vapply(seq_len(nrow(m)), function(j) max(which(indices == j, arr.ind = TRUE)[, 1]),
                 integer(1))
  found <- list()
  visited <- unknown <- 0L
  truncated <- FALSE
  counts <- matrix(0L, nrow(grid), 2, dimnames = list(NULL, outcomes))
  visit <- function(i, g, remaining) {
    if (i > nrow(grid)) {
      if (any(remaining != 0)) return()
      if (g == 1) return(visit(1, 2, m$controls))
      if (visited >= limit) {
        truncated <<- TRUE
        return()
      }
      visited <<- visited + 1L
      ok <- assess(counts)
      stopifnot(is.logical(ok), length(ok) == 1)
      if (is.na(ok)) unknown <<- unknown + 1L
      else if (ok) found[[length(found) + 1L]] <<- counts
      return()
    }
    idx <- indices[i, ]
    cap <- remaining[idx]
    forced <- cap[last[idx] == i]
    lower <- max(0, forced)
    upper <- min(cap)
    if (lower > upper) return()
    for (k in lower:upper) {
      counts[i, g] <<- k
      residual <- remaining
      residual[idx] <- cap - k
      visit(i + 1, g, residual)
      if (truncated) break
    }
  }
  visit(1, 1, m$cases)
  list(tables = found, visited = visited, unknown = unknown, truncated = truncated,
       complete = !truncated && unknown == 0)
}

# Hard-band posterior. Propose uniformly from a fixed list of directed swaps
# with equally many reverse moves. Keep self-loops, including invalid moves.
# The likelihood is 1 for a joint match and 0 outside the tolerance bands.
sample_counts <- function(model, initial, target, steps, prior, tol = .005,
                          C = identity_contrasts(model), fixed = NULL) {
  stopifnot(prior %in% c("exchangeable", "uniform_tables"), steps >= 1,
            matches(refit(model, initial, C), target, tol))
  moves <- swap_moves(model, fixed)
  if (!nrow(moves)) stop("No swaps available")
  state <- initial
  draws <- array(0L, c(dim(state), steps), dimnames = list(NULL, outcomes, NULL))
  accepted <- proposed <- unstable <- 0L
  for (i in seq_len(steps)) {
    idx <- moves[sample.int(nrow(moves), 1), ]
    n <- as.numeric(state[idx])
    if (n[1] > 0 && n[2] > 0) {
      proposed <- proposed + 1L
      # Uniform labelled assignments induce mass proportional to 1/prod(n!).
      ratio <- if (prior == "uniform_tables") 1 else
        (n[1] * n[2]) / ((n[3] + 1) * (n[4] + 1))
      if (runif(1) < ratio) {
        trial <- state
        trial[idx] <- n + c(-1, -1, 1, 1)
        fit <- tryCatch(refit(model, trial, C), error = function(e) NULL)
        if (is.null(fit)) {
          unstable <- unstable + 1L
        } else if (matches(fit, target, tol)) {
          state <- trial
          accepted <- accepted + 1L
        }
      }
    }
    draws[, , i] <- state
  }
  list(draws = draws, accepted = accepted, proposed = proposed, steps = steps,
       acceptance = accepted / steps, unstable = unstable, prior = prior, tol = tol)
}
