# Post-stroke depression · Full conditional ranges of the unreported overlap

**[All 240 combinations](pairs/attained.csv) are attainable.** The number of patients who were both unemployed and had prior depression can be any integer from 0 to 23 among the 169 cases and from 0 to 9 among the 225 noncases. No allocation can exceed the group's number with prior depression. The data do not identify this overlap even after imposing the entire set of fitted estimates and limits within the wider tolerance.

## Conditional population and model

Use [the original source, exact margins, assumed model and missingness](../README.md) and the [follow-up plan](analysis.md). The [published duration counts](../inputs.csv) remain contradictory. These results require the specific [alternative split](../duration.csv) with cases 26, 81, 62, leaving noncases at 56, 98, 71. The 394 patients remain after the reported exclusions. No additional omissions or missing categories are assumed. Linked integer counts take precedence over inconsistent duplicate percentages.

For each allocation, check all nine predictor margins separately within each outcome. Refit all 20 crude and 20 mutually adjusted odds ratios with both endpoints of every 95% model-based log-Wald interval. Use ordinary unweighted main-effects logistic regression. Every [crude result](conditional_crude.csv) agrees at ±0.0005. Every [adjusted result](refits.csv) agrees within max(0.0005, min(0.02, 0.05x)) of each displayed component x. None of the saved adjusted fits passes ±0.0005 throughout. Attainment at that precision remains unresolved.

## Proof of coverage

Fix the total overlap across both outcome groups, then vary its split. Each saved allocation gives counts for every occupied predictor profile. Holding those profile totals and the total cases for each predictor level fixed preserves the likelihood for the regression coefficients, hence its maximum and model-based information. The score depends on the case assignment only through the design matrix transposed times the outcome vector. Integer reassignment therefore supplies additional witnesses at exactly the same fitted estimates.

| Total overlap | Cases verified | Noncases verified | Evidence |
| ---: | ---: | ---: | --- |
| 9 | 0–9 | 0–9 | [New allocation](conditional_9.csv) |
| 15 | 6–15 | 0–9 | [Original seed 3](../conditional_3.csv) |
| 22 | 13–22 | 0–9 | [Original seed 6](../conditional_6.csv) |
| 23 | 14–23 | 0–9 | [New allocation](conditional_23.csv) |

Each row attains every integer shown. The two columns must sum to the first column for each witness. These four pooled totals prove both one-dimensional ranges. The [20 new](intersections.csv) and [20 original](../intersections.csv) assignments encode case counts in each allocation's row order. Subtract these from each profile total to obtain noncases. Numeric suffixes of the two new filenames denote the pooled overlap. Both new searches succeeded at seed 3.

## Verifying all 240 pairs

To test joint attainment, the [additional search](all_pairs.py) fixed each of the other 29 pooled counts between 0 and 32 in turn. It started at a previously verified pooled count and exchanged prior-depression labels between an unemployed participant and someone in another employment category within an outcome group. Subsequent swaps preserved the new pooled intersection while refitting the 20 adjusted estimates and their 40 limits. Six sequences started from 9, 15, 22 or 23. Each tried up to 12 starts for each new total, using seed 1,000 times the target plus the attempt number. The [search log](pairs/search_log.csv) gives starting totals, seeds and failures. Each successful table is saved as `pairs/conditional_K.csv`, where K is its pooled count, for example [0](pairs/conditional_0.csv) and [32](pairs/conditional_32.csv).

For total K the number of cases is between max(0, K − 9) and min(23, K). The [200 new assignments](pairs/intersections.csv) cover every such integer for all 29 totals. See the [refits](pairs/refits.csv) for estimates, limits and errors. With the first 40 assignments, every pair in the 24 × 10 rectangle has now been checked individually. This establishes full coverage for those two counts only. No distribution over reconstructions is assumed.

## Reproduction

Run from `studies/PMC11616239`. The first three commands check saved allocations independently in R including all 240 reassignments. To repeat the numerical search and integer assignment in a working copy, run the remaining commands. The [search](search.py) holds the pooled overlap fixed by constraining within-outcome label exchanges. It used up to 340 iterations per start in four stages and stopped at the first qualifying fit for each target. The [log](search_log.csv) includes earlier unsuccessful starts. The [integer solver](reassign.py) uses SciPy and checks its rounded solutions against every constraint.

```sh
Rscript --vanilla verify.R
Rscript --vanilla verify.R endpoints
Rscript --vanilla verify.R pairs
VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 endpoints/search.py
python3 endpoints/reassign.py
Rscript --vanilla verify.R endpoints
VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 endpoints/all_pairs.py
Rscript --vanilla verify.R pairs
```
