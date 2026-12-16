# PMC10801196 · Acute malnutrition relapse after discharge

**Finding — Incompatible as printed at either tolerance.** Table 4 counts 206 relapses in wealth rows and 112 in each of eight other factors. With the wealth outcome columns interchanged, the table admits a joint reconstruction of every crude and adjusted OR and both limits at the wider tolerance. This conditional change is the unique split of the wealth totals that fits all four crude triples at either tolerance. It is an inference about possible numbers, separate from the published cells.

## Inputs and analysis population

[Yitayew et al. (2024)](https://doi.org/10.3389/fpubh.2023.1273594), PMC version 1. [Table 4, p. 9](https://pmc-oa-opendata.s3.amazonaws.com/PMC10801196.1/PMC10801196.1.pdf#page=9) and the archived XML show the same wealth entries. The [source checks](../../batch/round3/sources.csv) and [PMC notices](../../screening/round3/notices.csv) identified no linked correction. The data-availability statement refers to author provision. [inputs.csv](inputs.csv) preserves all four printed wealth contrasts, the richest reference, and all other Table 4 cells and targets. [analysis.md](analysis.md) gives level totals and the numerical rules.

- Methods §§2.3–2.7 and Figure 1, pp. 3–4, concern children aged 6–59 months surveyed 4–54 weeks after discharge. The three towns contributed 187 + 112 + 57 = 356 children before exclusions. Nine relocated, 28 were unavailable and one died, leaving 318. Tables 1–3 pp. 5–7 fix each modeled category total and agree with Table 4's sums within rows. Each factor accounts for all 318. The two father variables with seven missing observations each are outside these models. Their missingness overlap is unknown and immaterial. Assume all 318 enter every fit. No further exclusion or imputation rule is reported.
- Figure 3 p. 8 gives 35.2% relapse at follow-up, uniquely 112 of 318. Current MUAC <12.5 cm or WHZ <−2 defines the event there. Methods also allow bilateral edema. The outcome label is fixed in the check. Figure 2's percentages allow an extension with no edema-only cases. In severe, moderate, other order for current MUAC rows and WHZ columns, one possible count matrix has rows (4, 0, 8), (0, 43, 27), (9, 21, 206). This gives 21 severe and 91 moderate cases as in the abstract. Those labels can be added within outcome groups. The predictors use **discharge** measures.
- Analysis §2.10 and Results §3.4 report SPSS 25, logistic regression, entry at p ≤ 0.2 and nine adjusted factors. Use the ≥24-month reference confirmed by §3.4 despite the blank age AOR reference cell. The other references are maternal college/university, no diarrhea, immunization up to date, birth interval ≥2 years, discharge MUAC ≥13 cm, discharge WHZ ≥−2, 27–54 weeks and richest. The two time labels both include week 27. Their counts 204 and 114 are treated as disjoint coded groups. The boundary rule is unknown.
- Assume ordinary unweighted maximum likelihood, an intercept, indicator main effects, independent observations, inverse-information covariance and two-sided 95% log-Wald limits. The interval construction is unstated.

## Joint check

Counts are fixed. For each estimate or endpoint x use half one last displayed unit h, then separately max(h, min(0.02, 0.05 × x)), with inclusive boundaries. Repeated percentages are checked separately. Even in the conditional branch, the no-diarrhea row prints 36.8% and 63.2% for 78 and 164. The counts imply 32.2% and 67.8% of 242. Requiring those duplicate percentages too would still exclude a common table.

[Literal margins](margins.csv), [crude comparisons](crude.csv) and [adjusted interval checks](adjusted.csv) retain the original orientation. Six crude triples fail printed rounding, including all four wealth contrasts, which also fail the wider limits. Adjusted no immunization vs up to date fails the printed log-Wald identity. The smallest possible geometric mean of the limits is √(1.135 × 8.225) = 3.055385, just above the maximum OR 3.055. All 17 adjusted rows pass the wider necessary conditions individually. A wealth outcome reversal leaves the reciprocal-cell standard error bounds unchanged.

| Scenario | Published OR (95% CI) | Calculated OR (95% CI) | Calculated minus printed, in order | Printed / wider half-widths | Result |
| --- | --- | --- | --- | --- | --- |
| Crude poorest, literal | 2.13 (1.02, 4.48) | 0.46897 (0.22331, 0.98485) | −1.66103, −0.79669, −3.49515 | 0.005 / 0.02 each | Neither |
| Crude poorest, reversed cells | 2.13 (1.02, 4.48) | 2.13235 (1.01538, 4.47804) | +0.00235, −0.00462, −0.00196 | Same | Both |
| Crude unable to read/write | 2.551 (0.83, 7.88) | 2.55000 (0.82563, 7.87576) | −0.00100, −0.00437, −0.00424 | (0.0005, 0.005, 0.005) / 0.02 each | Wider only |
| Crude partial immunization | 0.97 (0.44, 2.17) | 0.97253 (0.43695, 2.16458) | +0.00253, −0.00305, −0.00542 | 0.005 / 0.02 each | Wider only |
| Adjusted no immunization, example A | 3.05 (1.14, 8.23) | 3.04027 (1.12049, 8.24928) | −0.00973, −0.01951, +0.01928 | Same | Wider only |
| Adjusted no immunization, example B | 3.05 (1.14, 8.23) | 3.04096 (1.12091, 8.24995) | −0.00904, −0.01909, +0.01995 | Same | Wider only |

For each possible positive number of cases and noncases among the 62 richest, enumerate the positive splits in each other wealth group. Keep only splits satisfying that comparison's estimate and both limits, then combine the survivors and require 112 cases. Zero cells preclude the reported finite ordinary contrasts. At each precision the only case counts from poorest through richest are **29, 25, 19, 22, 17**. These are exactly the printed No column. Their complements are 36, 41, 41, 43 and 45. The reference and all target values stay fixed.

## Non-uniqueness and evidence

Under this conditional count scenario, [example A](conditional_fit.csv) and [example B](conditional_zero.csv) each pass all 102 components at the wider tolerance. [The refits](refits.csv) give signed discrepancies and maximum fractions of the permitted widths. They are synthetic allocations.

Among 112 relapses, 75 are aged <24 months and 34 had diarrhea. The overlap has marginal bounds max(0, 75 + 34 − 112) = 0 and min(75, 34) = 34. **Every integer 0–34 is attained.** Example B supplies zero. Reassignments in A supply 1–34. The [case vectors](overlap.csv) are in the named pool's row order. Subtract each from the original row totals for control counts. Fixed pooled predictor profiles and fixed case totals for each design column preserve the entire logistic likelihood and information. This range is conditional on the wealth reversal and the count-based model. The printed counts have no joint allocation.

## Reproduction and limitations

Run from the repository root. [Base R verification](verify.R) repeats the wealth enumeration, checks all crude and adjusted row conditions, expands every integer allocation, and verifies margins, fit convergence, rank, score, information and all OR and CI targets.

```sh
python3 batch/check.py PMC10801196
cd studies/PMC10801196
Rscript --vanilla verify.R
```

Optional regeneration from this study directory uses Python 3.14.3, NumPy 2.4.1 and SciPy 1.17.1. Verification used R 4.5.2. Use a working copy as numerical search paths can vary.

```sh
python3 search.py
python3 overlap.py
python3 endpoint.py
python3 overlap.py
Rscript --vanilla verify.R
```

[Search](search.py) uses single and paired within-outcome swaps with up to 120, 80, 60 and 100 iterations across four stages. [Starts 1–53](search.csv) reached the first wider fit at seed 53 within a budget of 70. [Integer reassignment](overlap.py) uses SciPy MILP. [Endpoint search](endpoint.py) perturbs a reassignment and refines the fit for up to 80, 60 and 100 iterations. Seeds 101–117 were tried within a budget through 190. The scripts replay the successful seeds 53 and 117. Confirmation of wealth column order, the no-diarrhea percentages and the model and interval conventions would distinguish the intended analysis from this conditional example.
