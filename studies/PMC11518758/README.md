# PMC11518758 · Social isolation in rural older adults

**Finding — compatible at the wider tolerance.** Exactly 158 integer tables reproduce the assigned isolation counts, three crude ORs, three adjusted ORs and all 12 confidence limits within the wider bands. They have the same pooled profile counts. No allocation meets printed precision under ordinary logistic regression. A separate loneliness model has an incompatible boredom interval under log-Wald inference.

## Inputs and analysis population

[PMC11518758.1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11518758/) and its [PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC11518758.1/PMC11518758.1.pdf#page=5) give the definitions and analysis on pp. 3–4, Table 1 counts on pp. 5–6 and Table 2 ORs, limits and contrasts on p. 7. The [version](../../screening/round3/versions.csv) and [notice](../../screening/round3/notices.csv) checks found no later version or linked correction. See the [analysis plan](analysis.md), [input transcription](inputs.csv) and [totals](margins.csv).

The survey enrolled 82 older adults from three Tennessee apartment complexes. The primary outcome was LSNS-6 <12, with 34 isolated and 48 other respondents. Table 1 reports complete counts for residence in the county <5 versus ≥5 years, resource barriers (all three items positive) versus none as coded, and interest in intergenerational activities versus no interest. Their respective event/nonevent counts in the first category are 11/9, 15/8 and 6/17. These are the three terms named in the final isolation model. The separate loneliness outcome was UCLA ≥6 with 30 events and 52 nonevents. Its four final terms were frailty, boredom, low livability and low service knowledge.

The paper describes simple logistic screening at p ≤ .20 and backward selection at .10 in SAS 9.4. Condition on each reported final model. Each relevant predictor accounts for every respondent. No separate model N or missing-data rule is given. Assume all 82 enter each relevant fit once with independent observations, no weights, an intercept, main effects, ordinary maximum likelihood and model-based 95% log-Wald limits. The interval method is inferred.

## Joint check

For each OR and limit use inclusive half-last-place rounding (±.005) and, separately, the greater of that and min(.02, .05 × target). Count constraints are exact. Differences are calculated minus printed on the OR scale.

| Isolation contrast | Published OR (95% CI) | Calculated OR (95% CI) | Differences, OR / lower / upper | Result |
|---|---|---|---|---|
| Crude residence | 2.07 (0.74–5.75) | 2.07246 (0.74689–5.75065) | +.00246 / +.00689 / +.00065 | Wider only |
| Crude barriers | 3.95 (1.43–10.91) | 3.94737 (1.42753–10.91515) | −.00263 / −.00247 / +.00515 | Wider only |
| Crude interest | 0.39 (0.14–1.13) | 0.39076 (0.13514–1.12985) | +.00076 / −.00486 / −.00015 | Printed |
| Adjusted residence | 3.35 (1.04–10.81) | 3.35190 (1.03874–10.81625) | +.00190 / −.00126 / +.00625 | Wider only |
| Adjusted barriers | 6.56 (2.00–21.57) | 6.56453 (1.99673–21.58184) | +.00453 / −.00327 / +.01184 | Wider only |
| Adjusted interest | 0.19 (0.05–0.69) | 0.18799 (0.05112–0.69128) | −.00201 / +.00112 / +.00128 | Printed |

The [crude arithmetic](crude.csv) follows from the four cells for each indicator. In particular the residence lower limit alone exceeds the printed band. The three [adjusted refits](refits.csv) are common to all 158 allocations. Even omitting crude targets does not produce a printed fit.

### Why the enumeration is exhaustive

Code the three first categories as 1 in the order residence, barriers, interest. A three-binary table with fixed total and one-way margins is determined by cells 111, 110, 101 and 011. Enumerating nonnegative solutions gives 752 case tables, 990 control tables and 19,954 pooled tables. The log likelihood up to constants depends only on the pooled counts and the fixed case vector of total and exposed counts (34, 11, 15, 6).

The intercept and category score equations require fitted sums to match the observed cases overall and within both levels of each predictor. At fixed intercept odds the fitted probability increases in each exposed OR. Bound each probability by substituting all lower or all upper wider OR bounds. On an intercept-odds grid of step 0.00001, find the first grid point where all upper sums reach their respective case counts. The previous point is a strict lower bound on any feasible intercept odds. If any lower fitted sum there already exceeds its target, discard the pool. The grid only brackets the continuous parameter. Integer arithmetic rounds lower probabilities down and upper probabilities up at 1 part in a billion. No fitted sum can overflow the 64-bit integer calculations.

Only [three pools](candidates.csv) survive. Ordinary finite full-rank logistic fits converge in all three, each also checked in R. The largest component discrepancies in wider-band units are 32.31, 0.592 and 21.45. Only the middle pool passes. It has counts **35, 9, 12, 6, 10, 5, 2, 3** in profile order 000 through 111. Enumerating every case table bounded by this pool determines the control table by subtraction.

## Non-uniqueness and evidence

| Quantity | Bounds from margins | Attained at wider tolerance | Evidence |
|---|---|---|---|
| Residence <5 years and barriers among 34 isolated respondents | 0–11 | Every integer 0–5 | [158 complete allocations](allocations.csv) |
| Same overlap among all 82 | 0–20 | Exactly 5 | Cells 110 and 111 of the only compatible pool |

The respective numbers of distinct count tables for overlaps 0 through 5 are 6, 25, 46, 46, 25 and 10. These counts carry no probability interpretation.

The other outcome columns of Table 1 do not preclude any of these tables. One possible extension fixes 15 people with both outcomes and assigns the 30 lonely participants across the eight pooled profiles as 5, 5, 10, 4, 4, 2, 0, 0. The resulting residence, barriers and interest counts among the lonely are 6, 14 and 11. For each saved split, the sum of minimum isolated counts among those 30 is at most 15 and the sum of maxima is at least 15. The verifier also checks that each of the four loneliness predictors can be assigned within the resulting outcome groups to match both sets of Table 1 margins. The extension is synthetic and imposes no additional regression outputs.

### Separate loneliness check

All four linked crude triples meet printed precision. In [Table 2's adjusted block](adjusted.csv), boredom is 4.06 (1.63–12.11). A log-Wald estimate must be the geometric mean of its endpoints. Even at the wider bands that mean is at least √(1.61 × 12.09) = 4.41190, exceeding the largest allowed estimate of 4.08. This rules out the joint loneliness targets at both tolerances for that interval convention regardless of the allocation. No loneliness overlap is estimable under those constraints.

## Reproduction and limitations

From the repository root, using Python 3 with NumPy and SciPy and base R 4.5.2, run

```sh
python3 batch/check.py PMC11518758
cd studies/PMC11518758
python3 enumerate_fits.py
Rscript --vanilla verify.R
```

The enumeration is deterministic. The R verifier checks crude fits, necessary adjusted interval conditions, all three pooled fits and all 158 splits on expanded records. The conclusions concern the specified Table 2 rows conditional on the model terms, sample and interval construction. A different model N or interval method would require a separate check.
