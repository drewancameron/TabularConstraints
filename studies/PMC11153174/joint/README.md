# Dietary diversity · Can all the Table 3 adjusted results coexist?

**Yes, conditional on the binary autonomy groups as tabulated, within the wider tolerances.** Five distinct integer allocations preserve every Table 3 count, reproduce all 14 adjusted odds ratios and their 28 confidence limits simultaneously, and have a maximum non-intercept standard error rounding to 0.65. At printed precision the adjusted column alone remains unresolved. The [original assignment](../README.md) fails because of the crude results and the published all-three autonomy definition.

## Inputs and population

See [the plan](analysis.md), [Table 3 transcription](../inputs.csv) and [article pp. 1, 4–6](https://pmc-oa-opendata.s3.amazonaws.com/PMC11153174.1/PMC11153174.1.pdf#page=6). There are 621 participants of 645 eligible, with 139 adequate dietary diversity outcomes and 482 other outcomes. All eight predictors have these totals by outcome, with no unassigned observations. Neither different model denominators nor an imputation rule are supplied. Assume ordinary unweighted logistic main effects with intercept and model-based log-Wald 95% limits. A cluster-specific variance calculation would require additional information. Each target x is checked at half its last printed unit and at max(half-unit, min(0.02, 0.05x)) on the OR scale. The Table 3 largest SE is checked at printed precision in both scenarios.

Match counts over duplicate percentages. Table 1 food-secure count 354 agrees with 104 + 250 in Table 3, although the table prints 47.00% for 354/621, which is 57.0%. The pooled respondent education category can always be split into 63 primary and 8 secondary or higher. The 325 receiving nutritional information can be split into 308 and 17 by source. Neither split determines the allocation by outcome. The [separate item analysis](../followup/README.md) shows that the binary groups admit an extension to the three decision counts if, hypothetically, at least two positive responses suffice. Any of the five allocations accepts such an extension by pairing on outcome and high/low group. Requiring all three as in the article is impossible.

## Joint fits

For example, [seed 1](match_1.csv) gives the following results. See the [R comparison](table_refit.csv) for every component and every seed.

| Adjusted contrast | Table 3 OR (95% CI) | Refit | Calculated minus reported, point / lower / upper |
| --- | --- | --- | --- |
| High vs low autonomy | 2.82 (1.73–4.59) | 2.81402 (1.72069–4.60207) | −0.00598 / −0.00931 / +0.01207 |
| Primary or higher vs unable to read and write | 4.0 (2.10–7.67) | 4.02330 (2.10994–7.67177) | +0.02330 / +0.00994 / +0.00177 |
| Income >2,000 vs <1,000 ETB | 6.05 (3.16–11.6) | 6.03708 (3.14007–11.60686) | −0.01292 / −0.01993 / +0.00686 |

Four more allocations pass the same checks for [seed 2](match_2.csv), [seed 4](match_4.csv), [seed 5](match_5.csv) and [seed 6](match_6.csv). These are individual examples. Their results do not give probability distributions or bounds on the actual joint data. [Seed 3](candidate_3.csv) missed the husband's secondary education estimate at 2.28036 against 2.26, outside ±0.02.

## What still fails?

- The [abstract and Results](repeats.csv) repeat nine adjusted triples each. One component cannot fit jointly with Table 3 even at the wider tolerance. The Results give 4.10 for respondent primary education and above, permitting 4.08–4.12. Table 3 and the abstract give 4.0, permitting 3.95–4.05. Even the Results' own limits 2.10–7.67 imply a maximum possible log-Wald center of √(2.12 × 7.69) ≈ 4.038. [All other repeated components](repeats_refit.csv) pass the wider bands on each of the five allocations.
- The original crude column still fails on three components. The [independent crude fits](crude.csv) give 4.61198 and 7.55818 for income, printed as 1.61 and 2.56. The lower limit for one antenatal visit is 1.18574, printed as 1.16. If these three components alone were replaced by 4.61, 7.56 and 1.19, every crude and adjusted component in Table 3 would fit these five allocations at the wider tolerance. These are diagnostic substitutions. The authors' intended entries and autonomy scoring rule remain unknown.

## Reproduction

In this folder run `Rscript --vanilla verify.R` for [independent verification](verify.R) of the saved allocations. The script expands the counts into individual rows, checks all margins, refits each GLM, and recomputes standard errors from the information matrix. To repeat the [search](search.py) in a working copy, run `OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 python3 search.py` before verifying. The [shared solver](../../../batch/swapfit.py) tries up to 340 steps in four phases for each of seeds 1–6. It uses derivatives to prioritize single and paired within-outcome category swaps and refits to confirm gains. The [log](conditional_log.csv) gives final errors and counts outside the bands. Numerical libraries can change the search path.
