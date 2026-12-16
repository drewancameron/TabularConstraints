# Hungary student anxiety · Tables 1, 2, 4 and S1

**All nine adjusted ORs and 18 confidence limits can hold together with the modeled counts under the wider criterion.** The closest saved fit misses no component by more than 0.004583. Matching the original three-decimal precision remains unresolved.

## Sample and model

[Article](https://www.mdpi.com/2072-6643/16/2/241) · [Table 4 PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC10820830.1/PMC10820830.1.pdf) · [Supplementary S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC10820830.1/nutrients-16-00241-s001.zip) · [Plan](analysis.md)

Of 419 respondents, 21 with incomplete questionnaires were excluded. [Table 4 cases](inputs.csv) subtracted from Table 1 totals reproduce the S1 anxiety columns for each of the seven Enter predictors. All [margins](margins.csv) give 193 cases and 205 noncases, consistent with Table 2. Use this recorded binary split throughout. No imputation or further fit exclusions are identified. The assignment excludes other outcomes and age, which does not enter this model.

The [linked counts and percentages](linked.csv) for these rows also satisfy the independent check. Exact halfway values are included at the boundaries.

## Joint fit

Ordinary unweighted logistic regression with main effects and model-based Wald limits is a working assumption. The [row bounds](adjusted.csv) are necessary only. The [integer reconstruction](closest.csv) and independent individual-level [R refits](refits.csv) demonstrate joint feasibility.

| Contrast | Published OR (95% CI) | Same reconstruction | Differences in OR, lower, upper |
| --- | --- | --- | --- |
| Food insecure vs secure | 2.047 (1.327–3.157) | 2.05076 (1.33156–3.15842) | +0.00376, +0.00456, +0.00142 |
| Female vs male | 1.674 (1.090–2.571) | 1.67610 (1.09378–2.56844) | +0.00210, +0.00378, −0.00256 |

The largest gap is the upper limit for religious status, 1.085417 versus 1.090. This reconstruction meets even a uniform ±0.005 for all 27 components, wider than the printed ±0.0005. No simultaneous printed match was found.

## What can vary?

Among the 193 anxiety cases there are 117 women and 98 food-insecure students. At least 117 + 98 − 193 = 22 and at most 98 can be both. [All 77 integers](reallocations.csv) from **22 through 98** are possible with the assigned counts, estimates and endpoints within the planned wider bands. Thus the adjusted results do not narrow this particular marginal range at that tolerance. A second [range](range.csv) covers all 0–6 women among the six cases with good Hungarian proficiency. The two ranges are separate projections. Extreme allocations are synthetic examples.

## Reproduction

From the project root run `python3 batch/check.py PMC10820830` and `Rscript --vanilla batch/verify.R`. The [batch protocol](../../batch/README.md#reproduction) gives the search and integer enumeration commands. Seeds 111–113 produced initial solutions, 201 and 221 targeted the two extreme overlaps, followed by refinement. R refits six saved tables and checks all 84 reassignment records.
