# Run from the followup directory. Uses only base R and stats.
# Exhaust all positive Yes by No compositions, with no pruning by reference group.
options(warn = 2)
rows <- read.csv("inputs.csv", check.names = FALSE)
stopifnot(identical(rows$level, c("lt6", "mo6_12", "gt12")),
          identical(rows$reference, c(0L, 0L, 1L)))
wanted <- as.vector(t(as.matrix(rows[1:2, c("or", "lower", "upper")])))
stopifnot(all(wanted == c(.532, .299, .946, .947, .603, 1.485)))
printed <- rep(.0005, 6)
wider <- pmax(printed, pmin(.02, .05 * wanted))
bands <- list(printed = printed, wider = wider)
positive <- function(n) {
  tab <- expand.grid(i = seq_len(n - 2L), j = seq_len(n - 2L))
  tab$k <- n - tab$i - tab$j
  as.matrix(tab[tab$k > 0L, , drop = FALSE])
}
yes <- positive(169L)
no <- positive(225L)
# All cross-products in this filter are below 2^31. Scaled OR limits are
# 512/1000 to 552/1000 and 927/1000 to 967/1000, endpoints included.
d <- no[, 1]
e <- no[, 2]
f <- no[, 3]
matches <- lapply(seq_len(nrow(yes)), function(i) {
  a <- yes[i, 1]
  b <- yes[i, 2]
  c0 <- yes[i, 3]
  z1 <- (1000L * a) * f
  w1 <- c0 * d
  possible <- which(512L * w1 <= z1 & z1 <= 552L * w1)
  z2 <- (1000L * b) * f[possible]
  w2 <- c0 * e[possible]
  idx <- possible[927L * w2 <= z2 & z2 <= 967L * w2]
  if (length(idx)) cbind(yes[rep(i, length(idx)), , drop = FALSE], no[idx, , drop = FALSE])
})
all_odds <- do.call(rbind, matches)
key <- function(m) apply(m, 1, paste, collapse = ",")
odds <- read.csv("odds.csv", check.names = FALSE)
cells <- as.matrix(odds[, 1:6])
stopifnot(!anyDuplicated(key(cells)), identical(sort(unname(key(cells))),
                                               sort(unname(key(all_odds)))))
cat("R ", as.character(getRversion()), "\n", sep = "")
cat(nrow(yes), "x", nrow(no), "=", nrow(yes)*nrow(no), "positive tables scanned\n")
cat(nrow(odds), "wider OR pairs equal the exhaustive set, including exact boundary ties\n")

# Recalculate all endpoints and test the joint membership flags independently.
crude <- function(y, n, yref, nref) {
  log_or <- log(y/n) - log(yref/nref)
  delta <- qnorm(.975) * sqrt((1/y + 1/n) + (1/yref + 1/nref))
  exp(cbind(log_or, log_or - delta, log_or + delta))
}
est <- cbind(crude(cells[, 1], cells[, 4], cells[, 3], cells[, 6]),
             crude(cells[, 2], cells[, 5], cells[, 3], cells[, 6]))
dif <- abs(sweep(est, 2, wanted))
endpoint_counts <- read.csv("endpoints.csv")
summary_csv <- read.csv("summary.csv")
ranges <- read.csv("ranges.csv")
literal <- c(rows$table4_yes, rows$table4_no)
edits <- abs(sweep(cells, 2, literal))
stopifnot(all(rowSums(edits > 0) == odds$changed_cells),
          all(rowSums(edits) == odds$absolute_change))
for (name in names(bands)) {
  # Allow a tiny floating-point cushion only to include exact OR ties.
  pass <- sweep(dif, 2, bands[[name]]) <= 1e-13
  pair <- pass[, 1] & pass[, 4]
  joint <- rowSums(pass) == 6
  stopifnot(all(pair == odds[[paste0(name, "_odds")]]),
            all(joint == odds[[paste0(name, "_joint")]]))
  cat(name, "both odds", sum(pair), "joint", paste0(sum(joint), "\n"))
  for (i in which(endpoint_counts$band == name)) {
    idx <- c(1, 4, c(2, 3, 5, 6)[as.logical(unlist(endpoint_counts[i, 2:5]))])
    stopifnot(sum(rowSums(pass[, idx]) == length(idx)) == endpoint_counts[i, 6])
  }
  for (rule in c("odds", "joint")) {
    keep <- if (rule == "odds") pair else joint
    selected <- cells[keep, , drop = FALSE]
    totals <- selected[, 1:3, drop = FALSE] + selected[, 4:6, drop = FALSE]
    keep_total <- sweep(totals, 2, rows$table3_total) == 0
    keep_cell <- edits[keep, , drop = FALSE] == 0
    fixed <- c(sum(keep), sum(rowSums(keep_total) == 3),
               sum(rowSums(keep_cell[, 1:3, drop = FALSE]) == 3),
               sum(rowSums(keep_cell[, 4:6, drop = FALSE]) == 3),
               colSums(keep_total), colSums(keep_cell))
    distance <- rowSums(edits[keep, , drop = FALSE])
    counts <- c(fixed, tabulate(1 + rowSums(!keep_cell), nbins = 7),
                min(distance), sum(distance == min(distance)))
    s <- summary_csv[summary_csv$band == name & summary_csv$rule == rule, ]
    stopifnot(nrow(s) == 1, all(counts == unlist(s[-(1:2)])))
    rng <- ranges[ranges$band == name & ranges$rule == rule, ]
    for (j in 1:9) {
      groups <- strsplit(rng$attained[j], " ", fixed = TRUE)[[1]]
      listed <- unlist(lapply(strsplit(groups, "-", fixed = TRUE), function(v) {
        x <- as.integer(v)
        min(x):max(x)
      }))
      actual <- sort(unique(cbind(selected, totals)[, j]))
      stopifnot(identical(as.integer(listed), as.integer(actual)),
                min(actual) == rng$min[j], max(actual) == rng$max[j],
                length(actual) == rng$n_values[j])
    }
  }
}
cat("Endpoint subsets, edit counts, fixed-margin counts and attained values verified\n")

# Refit each joint match and the printed block as individual observations.
matches <- read.csv("checks.csv")
saved <- as.matrix(matches[, 2:7])
stopifnot(all(saved[1, ] == literal), matches[1, 1] == "literal",
          identical(unname(key(saved[-1, ])), unname(key(cells[odds$wider_joint == 1, ]))),
          all((matches[-1, 1] == "printed") == odds$printed_joint[odds$wider_joint == 1]))
refit <- function(x) {
  response <- rep(c(1L, 0L), c(sum(x[1:3]), sum(x[4:6])))
  duration <- factor(rep(c(1L, 2L, 0L, 1L, 2L, 0L), x), levels = 0:2)
  model <- glm(response ~ duration, family = binomial(),
               control = glm.control(epsilon = 1e-13, maxit = 100L))
  stopifnot(model$converged, model$rank == 3L, nobs(model) == sum(x))
  coef <- unname(coef(model)[2:3])
  # Information at convergence avoids the previous IRLS step's weights.
  X <- model.matrix(model)
  p <- fitted(model)
  info <- crossprod(X, X * (p * (1-p)))
  se <- sqrt(diag(solve(info)))[2:3]
  delta <- qnorm(.975) * se
  exp(as.vector(rbind(coef, coef - delta, coef + delta)))
}
refits <- t(apply(saved, 1, refit))
err <- max(abs(refits - as.matrix(matches[, 8:13])))
diferr <- max(abs(sweep(refits, 2, wanted) - as.matrix(matches[, 14:19])))
stopifnot(err < 1e-10, diferr < 1e-10)
cat(nrow(saved), "individual-level logistic fits including literal block,",
    "maximum component discrepancy from saved values", paste0(format(err, digits = 6), "\n"))
cat("All checks passed\n")
