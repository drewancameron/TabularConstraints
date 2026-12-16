# PMC11074469 · Work-related burnout in police officers

**The work–family conflict labels disagree across two tables.** Even allowing for reversed labels, the female adjusted estimate and limits cannot be one log-Wald result. Every crude triple reproduces at printed precision from Table 5.

## Inputs and population

See [Tables 1–3 and 5, PDF pages 5–7 and 9](https://pmc-oa-opendata.s3.amazonaws.com/PMC11074469.1/PMC11074469.1.pdf#page=9), [the updated article](https://pmc.ncbi.nlm.nih.gov/articles/PMC11074469/) and the [correction to operational stress thresholds](https://pmc.ncbi.nlm.nih.gov/articles/PMC12199277/). The [plan](analysis.md) retains the corrected categories and distinguishes the displayed terms from additional candidate variables mentioned in Results. The correction concerns category boundaries. It gives no replacements for the cells at issue.

[All 15 predictor blocks](inputs.csv) in Table 5 give [278 burnout cases and 330 noncases](margins.csv), consistent with 45.7% among 608 respondents. The shared count totals leave no residual missing category. A separate fit denominator or imputation rule is not given.

## Count and regression constraints

The [cross-table counts](linked.csv) for work–family conflicts are as follows.

| Response | Table 3 | Table 5 cases + noncases |
| --- | ---: | ---: |
| No | 225 | 161 + 222 = 383 |
| Yes | 383 | 117 + 108 = 225 |

Interchanging the labels in one table makes the counts agree. The direction of the substantive contrast would then depend on which table's labels apply. This potential relabeling is separate from the literal check.

All 22 [crude results](crude.csv) agree at ±0.0005 using the Table 5 categories and log-Wald limits. For females versus males the reported 4.973 (3.317–7.456) gives 4.973066 (3.317196–7.455510) from the counts. The three differences are +0.000066, +0.000196 and −0.000490.

The Table 5 female adjusted OR is 4.298 (3.274–8.573), also given in Results. For a log-Wald interval the OR must equal √(lower × upper). With ±0.02 permitted separately for each number, the largest admissible estimate is 4.318. The smallest center allowed by those endpoints is √(3.254 × 8.553) = **5.2756**. The ranges are disjoint. This requirement applies regardless of covariate allocations, model denominator, added terms or use of a robust SE for a log-Wald interval. The other 21 triples pass the [necessary adjusted checks](adjusted.csv) at printed precision. Their joint feasibility has not been established.

No allocation satisfies all stated constraints under either the literal or label-transposed log-Wald scenario. A search cannot overcome either contradiction. Confirm which table has the intended labels, the unrounded sex coefficient and interval construction, and whether children, salary and work experience were retained. The estimates alone cannot establish what produced these differences.

## Reproduction

Run `python3 batch/check.py PMC11074469` from the project root. The direct crude calculations were also verified with binomial GLMs in R. The table comparison uses the original count sums above and has no random steps.
