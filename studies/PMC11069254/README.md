# Afghanistan antenatal depression · Tables 1–3

**The seven adjusted ORs and 14 confidence limits are jointly compatible with the modeled counts at the wider tolerance.** No simultaneous three-decimal match was found. Feasibility at printed precision remains unresolved.

## Population and constraints

[Article and methods](https://doi.org/10.1186/s12884-024-06548-2) · [Tables 1–3 PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC11069254.1/PMC11069254.1.pdf) · [Plan](analysis.md) · [Inputs](inputs.csv)

All three tables identify 460 women. Each of the seven [binary predictors](margins.csv) gives 361 cases with EPDS >9 and 99 noncases. Table 1 totals match each pair of Table 2 columns. No residual category, model-specific exclusions or imputation rule appear. The two education variables in Table 2 do not enter the Table 3 regression. Any saved table extends to them by assigning their printed numbers within outcome in order. For participant education, use 163, 81, 42, 39 and 36 cases and 26, 27, 17, 16 and 13 noncases. For spouse education use 159, 72, 43, 42 and 45 cases and 23, 21, 18, 22 and 15 noncases. Neither assignment affects the fit.

The [linked counts and percentages](linked.csv) for these rows also satisfy the independent check. Exact halfway values are included at the boundaries.

## Joint comparison

Assume ordinary unweighted logistic regression with an intercept, all seven main effects and model-based 95% log-Wald limits. The [necessary conditions](adjusted.csv) all pass. The [closest saved table](closest.csv) was independently refit in R, with [all residuals](refits.csv) preserved.

| Contrast | Published OR (CI) | Refit | Differences in OR, lower, upper |
| --- | --- | --- | --- |
| Age 30–45 vs 15–29 | 4.216 (1.868–9.515) | 4.21837 (1.87034–9.51416) | +0.00237, +0.00234, −0.00084 |
| Unemployed vs employed | 2.445 (1.189–5.025) | 2.45263 (1.19951–5.01489) | +0.00763, +0.01051, −0.01011 |

The unemployment lower limit is the largest absolute miss. All 21 components meet the wider rule. Several exceed ±0.0005.

## Non-uniqueness and reproduction

Of the 361 cases, 88 are aged 30–45 and 178 are rural. The counts alone allow an overlap of 0–88. Every integer from **23 through 63** is [attained](reallocations.csv) within the wider bands. Values outside that interval remain unresolved. A separate projection for the eight older noncases and 14 noncases with a recent traumatic event attains every integer **0–8**, proving the full [range](range.csv). These are possible allocations only.

Run `python3 batch/check.py PMC11069254` and `Rscript --vanilla batch/verify.R` from the project root. See [search reproduction](../../batch/README.md#reproduction). Of nine initial starts, seeds 111, 114 and 119 met the wider criterion. Fixed-overlap searches contributed seeds 269, 301, 329 and 341. The independent R checks cover eight saved tables including the refinement and 50 integer reassignments.
