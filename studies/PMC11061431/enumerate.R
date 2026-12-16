inputs <- read.csv("inputs.csv", fileEncoding = "UTF-8")
printed_tolerance <- 0.005
sensitivity_tolerance <- 0.02
z <- qnorm(0.975)

enumerate <- function(input, reversed) {
  a <- seq.int(max(0, input$n_stunted - input$n_reference),
               min(input$n_level, input$n_stunted))
  b <- input$n_level - a
  c <- input$n_stunted - a
  d <- input$n_reference - c
  cells <- cbind(a, b, c, d)
  estimable <- rowSums(cells == 0) == 0
  result <- data.frame(
    predictor = input$predictor,
    fitted_level = if (reversed) input$reference else input$level,
    fitted_reference = if (reversed) input$level else input$reference,
    table3_level_stunted = a, table3_level_not_stunted = b,
    table3_reference_stunted = c, table3_reference_not_stunted = d, estimable
  )
  result$OR <- result$lower <- result$upper <- NA_real_
  log_or <- log(a[estimable] * d[estimable] / (b[estimable] * c[estimable]))
  if (reversed) log_or <- -log_or
  se <- sqrt(rowSums(1 / cells[estimable, , drop = FALSE]))
  result[estimable, c("OR", "lower", "upper")] <-
    exp(cbind(log_or, log_or - z * se, log_or + z * se))
  targets <- unlist(input[c("published_OR", "published_lower", "published_upper")])
  differences <- sweep(result[c("OR", "lower", "upper")], 2, targets, "-")
  names(differences) <- c("difference_OR", "difference_lower", "difference_upper")
  result <- cbind(result, differences)
  result$max_error <- apply(abs(differences), 1, max)
  result$printed <- estimable & result$max_error <= printed_tolerance
  result$sensitivity <- estimable & result$max_error <= sensitivity_tolerance

  for (i in which(result$sensitivity)) {
    exposure <- if (reversed) c(0, 1) else c(1, 0)
    fit <- glm(cbind(cells[i, c(1, 3)], cells[i, c(2, 4)]) ~ exposure,
               family = binomial(), control = glm.control(epsilon = 1e-12))
    estimate <- coef(fit)[[2]]
    fit_se <- sqrt(vcov(fit)[2, 2])
    fitted <- exp(estimate + c(0, -z, z) * fit_se)
    stopifnot(isTRUE(all.equal(fitted,
      unlist(result[i, c("OR", "lower", "upper")], use.names = FALSE),
      tolerance = 1e-7)))
  }
  result
}

runs <- lapply(seq_len(nrow(inputs)), function(i) {
  lapply(c(FALSE, TRUE), function(reversed) enumerate(inputs[i, ], reversed))
})
runs <- do.call(c, runs)
results <- do.call(rbind, runs)
write.csv(results, "allocations.csv", row.names = FALSE)
for (run in runs) {
  cat(run$predictor[1], run$fitted_level[1], "vs", run$fitted_reference[1],
      "| tables:", nrow(run), "| finite:", sum(run$estimable),
      "| printed:", sum(run$printed), "| sensitivity:", sum(run$sensitivity), "\n")
  print(run[which.min(run$max_error), ], row.names = FALSE)
}
