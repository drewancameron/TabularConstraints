# Run from this directory with Rscript check.R.
inputs <- read.csv("inputs.csv")
printed_tolerance <- 0.005
sensitivity_tolerance <- 0.02

calculate <- function(orientation) {
  log_or <- with(inputs, log(level_yes) + log(reference_no) -
                         log(level_no) - log(reference_yes))
  log_se <- with(inputs, sqrt(1 / level_yes + 1 / level_no +
                              1 / reference_yes + 1 / reference_no))
  yes <- with(inputs, level_yes + reference_yes)
  no <- with(inputs, level_no + reference_no)
  if (orientation == "reversed") {
    log_or <- -log_or
    events <- no
  } else {
    events <- yes
  }
  z <- qnorm(0.975)
  estimates <- exp(cbind(or = log_or, lower = log_or - z * log_se,
                        upper = log_or + z * log_se))
  targets <- as.matrix(inputs[c("cor", "cor_lower", "cor_upper")])
  difference <- estimates - targets
  colnames(difference) <- paste0("delta_", colnames(estimates))
  discrepancy <- apply(abs(difference), 1, max)
  data.frame(
    variable = inputs$variable, orientation = orientation,
    n = yes + no, events = events, non_events = yes + no - events,
    estimates, difference,
    printed = discrepancy <= printed_tolerance,
    sensitivity = discrepancy <= sensitivity_tolerance
  )
}

results <- rbind(calculate("printed"), calculate("reversed"))
write.csv(results, "output.csv", row.names = FALSE)
for (orientation in unique(results$orientation)) {
  selected <- results[results$orientation == orientation, ]
  cat(sprintf(
    "%s: distinct event totals %s; printed matches %d/%d; sensitivity matches %d/%d\n",
    orientation, paste(sort(unique(selected$events)), collapse = ", "),
    sum(selected$printed), nrow(selected), sum(selected$sensitivity), nrow(selected)
  ))
}
