# Myanmar postpartum depression · Tables 1–4

**Further investigation.** The [expanded enumeration](followup/README.md) releases every predictor count and considers every common sample size up to 552. It also checks a possible change of outcome threshold. The [adjusted-only search](joint/README.md) remains inconclusive.

**The published partner-support counts imply a crude OR of 21.146, against 9.90 reported.** No common subset of those counts can reproduce the partner-support and age ORs with both pairs of 95% limits under ordinary unweighted logistic regression with model-based Wald intervals.

## Inputs and population

[Article PDF, Tables 1–4](https://pmc-oa-opendata.s3.amazonaws.com/PMC11261082.1/PMC11261082.1.pdf#page=7) · [Analysis plan](analysis.md) · [Inputs](inputs.csv) · [Margins](margins.csv)

The 21 modeled factors each cover the same 176 participants with EPDS ≥10 and 376 with EPDS <10 after the reported 28 exclusions. Table 4 footnote a includes all displayed variables in adjustment. No separate fit denominator or additional deletion rule is given. Use exact counts. Separate from the fit, Table 2 assigns 23.9% and 76.1% to 134 and 42 of 176 for antenatal visits. These percentages are interchanged relative to the counts.

## Direct and joint checks

[Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC11261082/#tbl3) has 118 cases and 33 noncases without partner support, versus 58 and 343 with support. [Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC11261082/#tbl4) uses support as reference. Both the PDF and the XML give these numbers. The odds ratio is 118 × 343 / (33 × 58). Reversing direction gives 0.0473.

| Crude comparison | Published OR (95% CI) | Fixed by the counts | Differences in OR, lower, upper |
| --- | --- | --- | --- |
| No partner support vs support | 9.90 (5.45–17.97) | 21.1463 (13.1399–34.0311) | +11.2463, +7.6899, +16.0611 |
| Nuclear vs extended family | 1.45 (1.00–2.09) | 0.6911 (0.4795–0.9960) | −0.7589, −0.5205, −1.0940 |

The reverse family contrast gives 1.4470 (1.0040–2.0855), which rounds to the printed numbers. Four of 21 [crude comparisons](crude.csv) miss a target under the wider rule, eight at printed precision. All 21 [adjusted checks](adjusted.csv) remain individually open. Failure of the fixed crude comparisons already excludes a common allocation, leaving the adjusted column in isolation unresolved.

## Could unreported exclusions explain this?

[Enumeration](subsets.py) allows any subset of the four partner-support cells, beyond the reported exclusions. It ranges over positive cells a, b, c and uses the permitted crude OR interval to bound every possible d in ad/(bc). A zero would preclude these finite ordinary estimates. All [surviving tables](possible_subsets.csv) are saved.

| Component tolerance | Splits matching OR and both limits | Largest possible N | Fewest deletions |
| --- | ---: | ---: | ---: |
| ±0.005 | 21 | 440 | 112 |
| ±0.02 | 438 | 458 | 94 |

For a common subset with Y cases and M noncases, the log OR standard error of any ordinary crude binary contrast is at least √(4/Y + 4/M). Each pair of reciprocal counts is minimized by an equal split. Across all 438 wider-band candidates this lower bound never falls below 0.23044. Yet the age limits 1.12–2.31 allow at most log(2.33/1.10)/(2 × 1.959964) = 0.19147. Thus no missingness overlap or common exclusion pattern can work under those assumptions. Separate samples by predictor, alternative coding, weights or other variance methods would require their own evidence.

## Follow-up allowing the printed cross-tabulation to change

These two [additional enumerations](fixed_margins.py) use all 552 participants, the original no-support versus support direction and the same crude OR and 95% log-Wald limits. They release different constraints. Only strictly positive cells can give the reported finite ordinary logistic estimate and interval.

| Totals retained | Positive integer tables | All three match at ±0.005 | All three match at ±0.02 |
| --- | ---: | ---: | ---: |
| 176 cases and 376 noncases, support status free | 65,625 | 0 | 0 |
| 151 without support and 401 with support, outcome totals free | 60,000 | 1 | 1 |

Keeping the outcome totals alone, the [closest table](fixed_margins.csv) gives 9.9590 (5.4960–18.0463). Its largest absolute discrepancy is 0.0763. Thus correcting only the support cells while retaining the study outcome totals cannot recover all three numbers within the wider tolerance.

Keeping the support totals alone yields 46 cases and 105 noncases without support, and 17 and 384 with support. This gives 9.8958 (5.4488–17.9722), which rounds exactly as reported. The implied 63 cases would also be incompatible with the age interval under a common outcome definition. The same SE bound used above gives a minimum of 0.2677 with 63 cases and 489 noncases. This is a mathematical alternative, with no evidence that the authors used these cells.

## Reproduction

From the project root run `python3 batch/check.py PMC11261082`, then `(cd studies/PMC11261082 && python3 subsets.py && python3 fixed_margins.py && Rscript --vanilla verify.R)`. The [independent R enumeration](verify.R) instead fixes b, c and d, and verifies the exact same sets of integer tables. The [batch refits](../../batch/verify.R) check every crude calculation.
