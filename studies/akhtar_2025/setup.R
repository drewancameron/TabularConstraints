# Run from the project root with Rscript --vanilla.
source("R/constraints.R")
source("R/search.R")
study <- "studies/akhtar_2025"
margins <- read.csv(file.path(study, "margins.csv"))
reported <- read.csv(file.path(study, "figure2.csv"))
model <- profile_model(margins, exclude = "missing")
terms_reported <- paste0(reported$variable, reported$level)
target <- data.frame(estimate = reported$adjusted, lower = reported$adjusted_lower,
                     upper = reported$adjusted_upper, row.names = terms_reported)
# The first level of each variable must be the intended reference.
stopifnot(all(margins$level[match(reported$variable, margins$variable)] == reported$reference))

# Include unpublished contrasts in the output only. They never enter the loss.
C <- identity_contrasts(model)
C <- rbind(C, above30_vs_mid = C["bmiabove30", ] - C["bmimid", ],
           never_vs_current = C["smokenever", ] - C["smokecurrent", ])
