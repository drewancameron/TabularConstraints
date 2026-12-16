# PMC11628244 · Can different BMI counts reproduce the reported regressions?

**Incompatible under ordinary unweighted logistic regression with model-based log-Wald limits.** Even after releasing every BMI count in both tables, no four-category integer table with 260 non-adherent and 145 adherent participants gives all three crude odds ratios and six confidence limits. This holds with either event direction and even with ±0.02 on every number. A separate discrepancy between the two sets of BMI totals requires no regression or confidence interval assumption.

## Inputs and missingness

The [publisher’s article](https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2024.1484071/full), [PMC XML v1](https://pmc-oa-opendata.s3.amazonaws.com/PMC11628244.1/PMC11628244.1.xml) and [PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC11628244.1/PMC11628244.1.pdf) agree on the limiting entries. See the [analysis plan](analysis.md), [transcribed Table 4](../inputs.csv) and [original checks](../README.md).

- There were 405 respondents among 421 eligible people. Table 4 specifies 405. Its eleven predictor blocks each sum to 260 non-adherent and 145 adherent respondents. The non-adherence outcome follows the Results. Obesity is marked as the reference for both regressions.
- [Table 2, p. 5](https://pmc-oa-opendata.s3.amazonaws.com/PMC11628244.1/PMC11628244.1.pdf#page=5) gives 21 underweight, 208 normal, 153 overweight and 23 obese. Page 4 repeats the last two counts. [Table 4, p. 7](https://pmc-oa-opendata.s3.amazonaws.com/PMC11628244.1/PMC11628244.1.pdf#page=7) gives 92/16, 89/44, 56/46 and 23/39 non-adherent/adherent, hence 108, 133, 102 and 62 in the same categories. Neither set has space for an extra missing group. No ordering reconciles the totals. Different BMI definitions would require clarification.
- The analysis description does not identify a smaller model sample, imputation, weighting or CI construction. The data statement mentions online repositories. I found no usable accession or dataset in the article, its XML or the [PMC file listing](https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix=PMC11628244.). No linked supplement or correction resolving the counts was identified.

## Joint crude check

The [direct calculation](../README.md) gives ORs of 9.750, 3.430 and 2.064 from the Table 4 counts. These point discrepancies alone exclude the ordinary crude model on those cells regardless of interval method. The following checks allow the cells to change. For each component x on the OR scale use ±0.005 at printed precision, ±max(0.005, min(0.02, 0.05x)) for the wider band and ±0.02 for the additional sensitivity check. Boundaries are included.

For event/non-event counts a/b versus c/d, let θ = ad/(bc), s² = 1/a + 1/b + 1/c + 1/d. Compare θ and θ exp(±1.959964 s) to all three targets. A zero cell prevents finite ordinary logistic estimates. [Python enumeration](explore.py) considers every positive reference c/d with room for a/b. The limits bound s² and the point bounds k = a/b = θc/d. These restrict b = (1 + 1/k)/(s² − 1/c − 1/d). The code checks all remaining integer a/b exactly against the numerical criteria and joins the three rows on identical c/d. The [independent R enumeration](verify.R) instead loops over a, b and c and bounds d by the point alone.

| Constraints retained, with non-adherence as event | Printed | Wider | Uniform ±0.02 |
|---|---:|---:|---:|
| Any BMI counts, any outcome totals, N ≤ 405 | 0 | 590 | 3,318 |
| Any BMI counts, any outcome totals, N = 405 | 0 | 4 | 20 |
| Any BMI counts, exact 260/145 | 0 | 0 | 0 |
| Any BMI counts, at most 260/145 | 0 | 18 | 1,295 |
| Subset of Table 2 sizes, at most 260/145 | 0 | 0 | 0 |
| Subset of Table 4 cells | 0 | 1 | 183 |

These are counts of distinct integer tables satisfying the nine crude components. [All witnesses](joint.csv) give event/non-event pairs in category order, with c/d for obesity. See [pair counts](pairs.csv), [shared references](shared.csv) and [subset summaries](subsets.csv) for both event directions and alternative row assignments.

- At printed precision the smallest possible geometric center for underweight is √(0.285 × 4.395) > 1.095. No log-Wald triple fits. At the wider tolerance, the only four N = 405 tables have 32, 32, 62 and 371 events. Neither 260 nor 145 is possible.
- With both BMI tables released and only outcome ceilings retained, the wider-band survivors have attained minimum and maximum sizes of 133 and 279, requiring at least 126 exclusions. Reversing the event permits at most 308. Under uniform ±0.02 the maxima are 361 and 350. These scenarios do not establish exclusions in the study.
- Even if each contrast uses its [own subsample](separate.csv), the underweight/obesity comparison alone needs at least 55 people at the wider band and 46 at uniform ±0.02. Table 2 has only 21 + 23 = 44. Conversely, using Table 4 alone, the unique wider-band common subset is 4/7, 12/22, 9/35 and 15/29. It uses 133 people, requiring 272 omissions. Its obesity count alone exceeds Table 2's total for that category.

## Which number matters most under Table 2?

With Table 4 BMI cells released, [all 53,680 positive splits](fixed.csv) of the Table 2 totals at 260/145 were checked for each of 24 permutations of the four levels and both event directions. Row mapping 1234 is the published order. Two splits match all three points at wider tolerance in that order. **Exactly one** matches any eight of the nine numbers across all permutations and directions at the wider tolerance, also at uniform ±0.02. None matches eight at printed precision. The [conditional split](one_released.csv) uses 15/6, 147/61, 82/71 and 16/7. All three rows below use this same split.

| Versus obesity | Printed crude OR (95% CI) | Synthetic crude OR (95% CI) | Calculated minus printed, point / lower / upper | Wider |
|---|---|---|---|---|
| Underweight | 1.09 (0.29–4.40) | 1.09375 (0.29863–4.00590) | +0.00375 / +0.00863 / −0.39410 | Upper fails |
| Normal | 1.05 (0.41–2.69) | 1.05430 (0.41308–2.69093) | +0.00430 / +0.00308 / +0.00093 | Pass |
| Overweight | 0.50 (0.19–1.29) | 0.50528 (0.19673–1.29779) | +0.00528 / +0.00673 / +0.00779 | Pass |

The specific items to verify are the BMI cross-tabulation used for regression and the underweight upper limit. The synthetic split only identifies a possible reporting discrepancy. It neither recovers participants nor establishes a corrected value.

## Adjusted estimates and limits

For ordinary logistic main effects, fitted event counts in each BMI group equal observed counts by the score equations. Concavity of p(1 − p) bounds the group's information by ab/(a + b). Estimating other covariate effects can only reduce the information about these group intercepts. Thus the adjusted contrast SE must be at least s above. For each adjusted triple we intersect the point and both endpoint bands on the log scale at a common center and require some SE at least this large. See [the computed bounds](information.csv).

| Adjusted BMI contrast | Printed OR (95% CI) | Permitted SE at wider tolerance | SE floor with Table 4 |
|---|---|---:|---:|
| Underweight | 0.77 (0.13–4.32) | 0.8801–0.8957 | 0.3775 |
| Normal | 1.18 (0.36–3.84) | 0.5908–0.6134 | 0.3211 |
| Overweight | 0.62 (0.19–2.03) | 0.5893–0.6199 | 0.3297 |

At printed precision the adjusted underweight triple fails log symmetry under either table. At wider tolerance the three adjusted BMI bounds leave the Table 4 cells open, and leave 30,588 of 53,680 Table 2 splits open, including the eight-component example. These necessary conditions cannot establish a joint adjusted fit. The [original all-factor check](../adjusted.csv) independently excludes the literal medium-income adjusted triple even at wider tolerance. The Results text gives a different triple for that contrast, which leaves the BMI discrepancy unchanged.

## Reproduction and scope

Run from the project root. Tested with Python 3.14.3, NumPy 2.4.1 and R 4.5.2. Enumeration is deterministic. R confirmed every integer cell of all 590 and 3,318 surviving tables, the pair minima, and the eight-component diagnostic via a grouped binomial GLM.

```sh
cd studies/PMC11628244/followup
python3 explore.py
python3 analyze.py
Rscript --vanilla verify.R
```

The conclusions about unknown BMI cells assume ordinary model-based log-Wald limits. Other methods would need the actual estimation specification. To check a revision, obtain the regression sample's BMI definitions, counts by outcome, denominator, original estimates and interval method.
