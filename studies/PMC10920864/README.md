# Initial TB treatment · Tables 1 and 3

**Incompatible under both investigated logistic models, even with ±0.02 on every OR and limit.** With ordinary logistic regression, no allocation of the three comorbidities gives the three reported adjusted ORs together. With pair-conditioned logistic regression the liver interval requires more information than any of the allowed pairings can supply. These two exclusions use different arguments. Neither depends on interpreting the discrepancy between 26 and 53% as a reporting error.

## What was compared

The [published PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC10920864.1/PMC10920864.1.pdf) reports 50 non-standard treatment cases and 50 standard controls matched individually on sex, age within five years and treatment year. [Table 1, p. 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC10920864.1/PMC10920864.1.pdf#page=4) gives comorbidity counts. [Table 3, p. 5](https://pmc-oa-opendata.s3.amazonaws.com/PMC10920864.1/PMC10920864.1.pdf#page=5) has an HR heading, but the caption, methods on p. 2, results on p. 3 and abstract describe logistic regression and odds ratios. Table 2 lists reasons for treatment choices. Those entries are a different measure. See [plan](analysis.md), [input cells](inputs.csv) and [source hashes](../../batch/round3/sources.csv).

| Presence versus absence | Cases | Controls | Adjusted OR (95% CI) |
| --- | ---: | ---: | --- |
| Eye disease | 19 | 5 | 8.869 (2.542–30.949) |
| Liver disease | 26 | 6 | 12.790 (3.981–41.089) |
| Gout or hyperuricemia | 18 | 7 | 4.012 (1.196–13.425) |

The fitted sample size and use of pair strata are unspecified. The paper describes SPSS forward conditional stepwise selection. Selection terminology alone leaves the likelihood ambiguous. Both analyses condition on the final three binary predictors, no additional covariates or weights, and model-based 95% log-Wald intervals. No crude ORs are displayed in these tables.

With 50 cases, 26 is 52%. Among denominators up to 50, only 49 gives 53% by conventional rounding. The full-count branch sets that percentage aside. The missing-value branch takes 26 observed positive, 23 observed negative and one unknown liver status, retaining that person's other two indicators in the full table. Vary both indicators and, for whole-pair deletion, the removed control's three indicators. Unknown pairings are unrestricted, so any restriction implied by age, sex or year can only narrow the possibilities.

## Three independent checks

**Printed precision.** Under log-Wald symmetry the fitted OR must be the geometric mean of the endpoints. Even moving both gout endpoints up by 0.0005 gives at most 4.007944, short of the printed OR's minimum 4.0115. This small discrepancy alone disappears at the wider tolerance. The [single-row checks](adjusted.csv) use the ordinary model variance floor only for the ordinary branch.

**Ordinary regression.** The intercept and three indicator scores fix the fitted number of cases overall and among those with each condition. For a fixed eight-cell pooled table, these totals determine the logistic likelihood up to a constant. Enumerate 111, 110, 101 and 011 in each outcome group. The margins force the remaining cells. Combine the groups, keeping the multiplicity of each distinct pooled table.

| Analysis sample | Missingness scenarios | Integer allocations across scenarios | Distinct pooled tables summed across scenarios | All three ORs within ±0.02 |
| --- | ---: | ---: | ---: | ---: |
| 50 cases and 50 controls | 1 | 2,966,964 | 37,008 | 0 |
| 49 cases and 50 controls | 4 | 10,737,432 | 137,935 | 0 |
| 49 cases and 49 controls | 32 | 64,565,874 | 1,018,215 | 0 |

For each pool, monotonicity bounds the intercept using the two extreme slope vectors and the total case count. Combining these intercept bounds with the slope bounds gives lower and upper expected counts at every level. [Only two pools](survivors.csv) survive that conservative score filter across [all scenarios](ordinary.csv). Refitting them yields largest OR discrepancies of 0.06510 and 0.06468. Neither meets the OR constraints, so no CI convention can make the ordinary three-term specification fit. An independent R calculation relaxes the group splits, bounds the intercept separately from each score equation and refits the remaining two pools.

**Conditional likelihood for pairs.** Write d for the three case-minus-control indicator differences, t = d′β and p = logistic(t). Each pair contributes pp̄ dd′ to the information I, where p̄ = 1 − p. The score equations imply Σ d tanh(t/2) = Σ d. Let v = (0.52, 1, 0.41) and q = (−0.023, 0.053, −0.0085). The [27-row certificate](paired.csv) checks the following inequality at every possible d throughout the OR bands by bounding t between its extreme values.

    pp̄ (d′v)² ≤ 0.023 + 0.021 d_eye² + 0.010 d_gout² + (q′d) tanh(t/2)

Every slack exceeds 0.0009. Summing gives v′Iv ≤ 0.023×50 + 0.021×24 + 0.010×25 − 0.023×13 + 0.053×21 − 0.0085×10 = **2.633**. There are at most 24 eye and 25 gout discordances. The net differences are at least 13 for eye and 10 for gout and at most 21 for liver, including deletion of the possible incomplete pair.

Since the liver coordinate of v is 1, Cauchy–Schwarz gives v′Iv ≥ 1/Var(β_liver) for inverse-information covariance. Even the widest allowed liver interval demands at least [2 Φ⁻¹(0.975) / log(41.109 / 3.961)]² = **2.80688**. That contradicts 2.633 for every pairing. A singular model cannot supply the three identifiable Wald contrasts.

## Reproduce

Run in this folder with Python, NumPy, SciPy and base R.

```sh
python3 enumerate.py
Rscript --vanilla verify.R
```

The calculations are deterministic. There is no compatible allocation to range under these assumptions. The final model command, number of observations actually fitted, exclusions during variable selection, pair handling and variance method would distinguish other scenarios. Further exclusions, different coding, extra terms and alternative uncertainty methods for the matched analysis remain open.
