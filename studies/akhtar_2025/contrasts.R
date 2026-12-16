# Probe both directions for the same unpublished contrast at the same N.
# The extra target is a search aid, never attributed to the paper.
source("studies/akhtar_2025/setup.R")
pair <- pair_constraint(model, "cases", c(smoke = "missing", income = "missing"), 0)
examples <- lapply(c(.5, 1, 2.16, 6), function(probe) {
  objective <- rbind(target, never_vs_current = c(probe, NA, NA))
  for (seed in 1:12) {
    set.seed(seed)
    found <- search_counts(model, objective, C, random_counts(model, pair),
                           fixed = pair$mask, steps = 900)
    if (found$matched) return(data.frame(probe, seed, model$grid, found$counts))
  }
  message("Unresolved for ", probe)
  NULL
})
dir.create(file.path(study, "results"), showWarnings = FALSE)
write.csv(do.call(rbind, examples), file.path(study, "results", "contrasts.csv"),
          quote = FALSE, row.names = FALSE)
