# Resident physician burnout · Table 1 and S1 Model 4

**Compatible within ±0.02.** Exhaustive numerical enumeration found **2,003 joint count tables** across 1,158 distinct pooled profile tables with the usual Stata maximum-likelihood sandwich correction. None satisfies all 12 components within printed rounding (±0.005). The smallest maximum absolute error is 0.0073421. Each saved allocation has an independent R refit.

## Sample and model

The [article](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0312839) reports 137 respondents with burnout and 159 without. [Table 1](https://doi.org/10.1371/journal.pone.0312839.t001) gives four error indicators for 132 and 156 of them, respectively. [Figure 1](https://doi.org/10.1371/journal.pone.0312839.g001) shows 288 medical error respondents. [S1 Table](https://doi.org/10.1371/journal.pone.0312839.s001) gives 288 complete cases for Model 4. Since the intersection has the size of every observed set, those sets coincide. Add the same five burnout and three non-burnout respondents missing all four items to every saved allocation to recover 296.

Use the four first-stage indicators of one or more errors in the previous three months, with none of that type as reference, a common intercept and binary logistic regression. They can overlap. No crude ORs are reported for this assignment. The multiple-imputation analysis and final summary-score model have different inputs. The paper specifies Stata 16 and Huber–White variance. Assume independent individual scores and normal 95% log-Wald limits. Use the [Stata maximum-likelihood correction](https://www.stata.com/manuals/u20.pdf#page=51) of 288/287 on the covariance. See [plan](analysis.md), [inputs](inputs.csv) and [source hashes](../../batch/round3/sources.csv).

| Error | Yes with / without burnout | Reported adjusted OR (95% CI) | One common refit | Differences for OR, lower, upper |
| --- | ---: | --- | --- | --- |
| Severe | 10 / 4 | 1.70 (0.40–7.15) | 1.69617 (0.40277–7.14291) | −0.00383, +0.00277, −0.00709 |
| Non-severe | 21 / 12 | 1.58 (0.63–3.95) | 1.57970 (0.63059–3.95734) | −0.00030, +0.00059, +0.00734 |
| Prescription | 35 / 22 | 1.86 (0.91–3.80) | 1.86478 (0.91585–3.79688) | +0.00478, +0.00585, −0.00312 |
| Laboratory | 22 / 14 | 1.14 (0.47–2.75) | 1.13966 (0.47198–2.75183) | −0.00034, +0.00198, +0.00183 |

These rows all use data row 1604 of [allocations.csv](allocations.csv), counting from one after the header. The bits in each column name are severe, non-severe, prescription and laboratory in order. Columns prefixed n give profile totals, y give burnout counts. Subtract y from n for respondents without burnout.

## How much overlap is identifiable?

With margins alone, 0–10 burnout respondents and 0–4 respondents without burnout could have reported both severe and non-severe errors. Requiring the adjusted ORs and both limits narrows this to **7–10 and 2–4**, with just eight feasible pairs at the wider tolerance. Both groups together yield 11–13 of the 14 severe respondents. Counts in the matrix are numbers of distinct compatible integer tables. They carry no probability interpretation.

| Both errors among respondents with burnout | 2 without burnout | 3 without burnout | 4 without burnout |
| --- | ---: | ---: | ---: |
| 7 | 0 | 0 | 5 |
| 8 | 0 | 4 | 756 |
| 9 | 6 | 582 | 385 |
| 10 | 45 | 220 | 0 |

[Overlap counts](overlap.csv) link to [refits](refits.csv) for one representative per combination. An additional uncorrected sandwich sensitivity (HC0) found 2,006 tables across 1,142 pools, the same eight overlap pairs and no printed-precision match. The two covariance analyses overlap and should be counted separately.

## Why enumeration works

1. In ordinary Bernoulli logit, the margins fix X′y. Each of 16 pooled profile counts affects the point estimates through X′p. The script first bounds the intercept to (−0.385, −0.378) at printed precision and (−0.390, −0.374) at wider precision. It checks explicit inequalities on all 16 profiles. At the low intercept and maximal slopes, even an upper affine bound on the fitted count weighted by Xc falls below the known c′X′y. At the high intercept and minimal slopes a lower bound exceeds that count. All weights are positive.
2. [Pooled enumeration](pools.cpp) partitions all 14 severe responses across eight profiles, then the remaining non-severe responses across four profiles. The residual prescription and laboratory margins leave just one free count. The score bounds remove impossible branches. Newton refits of the surviving tables retain 162 pooled tables at printed and 40,661 at wider precision on the ORs alone.
3. The bread B is inverse logistic information. In each profile the individual squared residuals sum to n p² + y(1−2p). The diagonal of the sandwich covariance is therefore affine in the unknown event counts y for a fixed pool. Both confidence limits constrain each variance. Subtracting known linear combinations of event margins yields safe bounds before [enumerating event splits](splits.cpp). Each split preserves the exact event and non-event counts. No ordinary model-based SE floor is applied.
4. [Enumeration totals](enumeration.csv) describe the pruning. R expands every surviving table to individuals, verifies all margins, constructs the sandwich independently and checks each estimate and endpoint. These are numerical enumeration results under the named conventions. Other regression terms or covariance conventions could change the feasible set.

## Reproduce

From this directory, run the following with Python, NumPy, SciPy, a C++17 compiler and base R. Compilation uses a temporary directory. No random seeds are involved.

```sh
python3 enumerate.py
Rscript --vanilla verify.R
```
