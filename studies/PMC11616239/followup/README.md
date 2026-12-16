# PMC11616239 · Can the crude results recover the duration counts?

**Yes, at printed precision under an ordinary 95% log-Wald model.** Starting with only the 169 Yes and 225 No outcomes, exactly one duration table reproduces both printed crude odds ratios and all four confidence limits. It recovers Table 3 independently and implies the same two hypothetical substitutions as the [earlier analysis](../README.md). At the wider tolerance, 543 tables qualify. Only the printed-precision solution preserves the No column or changes as few as two Table 4 cells.

| Duration since stroke | Printed Yes | Recovered Yes | Printed and recovered No | Recovered total | Table 3 total withheld from search |
| --- | ---: | ---: | ---: | ---: | ---: |
| <6 months | 26 | 26 | 56 | 82 | 82 |
| 6–12 months | 98 | **81** | 98 | 179 | 179 |
| >12 months | 71 | **62** | 71 | 133 | 133 |
| Total | 195 | 169 | 225 | 394 | 394 |

## Inputs and analysis population

Debebe et al. (2024), [PMC11616239.1, PDF pp. 3–5 and 7](https://pmc-oa-opendata.s3.amazonaws.com/PMC11616239.1/PMC11616239.1.pdf#page=3). The [Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC11616239/#Tab3) and [Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC11616239/#Tab4) duration entries agree across PDF and XML. See the [transcription](inputs.csv), [source locations and prespecified plan](analysis.md) and [numerical targets](targets.csv).

The authors report systematic random sampling, exclusion of incomplete charts, a completeness check and 394 respondents. Post-stroke depression is new onset after stroke, with depression defined by PHQ-9 ≥10. The prevalence section gives 169 cases, leaving 225 noncases. The [other eight Table 4 predictor blocks](../margins.csv) agree. Table 3 allocates all 394 patients to duration groups. The literal Table 4 duration cells describe 420 people. Missing records or exclusions cannot create this excess.

Table 4 gives N = 394 and >12 months as reference. The methods specify simple logistic regression in SPSS 25 and 95% intervals. There is no separate crude-model sample size or explicit rule for missing data, weights or interval construction. Assume a single observation per patient, one exhaustive duration factor, all 394 included in both comparisons, unweighted binary logistic regression with intercept and model-based log-Wald intervals. No missing count remains in either margin. The relaxed calculation drops the six duration cells and the Table 3 duration counts **and percentages**, retaining coverage of the same 394 people.

## Joint check

The first two lines are direct calculations from the inconsistent printed block. The next two share the one recovered table above. Each component uses ±0.0005 at printed precision. The wider band uses ±0.02 except ±0.01495 for 0.299, following the [original rule](../analysis.md). Boundaries are inclusive.

| Scenario vs >12 months | Published OR (95% CI) | Calculated OR (95% CI) | Calculated minus published, OR and limits | Result |
| --- | --- | --- | --- | --- |
| Literal <6 | 0.532 (0.299–0.946) | 0.464286 (0.262645–0.820733) | −0.067714, −0.036355, −0.125267 | Fails both bands |
| Literal 6–12 | 0.947 (0.603–1.485) | 1.000000 (0.649222–1.540305) | +0.053000, +0.046222, +0.055305 | Fails both bands |
| Recovered <6 | 0.532 (0.299–0.946) | 0.531682 (0.298717–0.946334) | −0.000318, −0.000283, +0.000334 | Passes both bands |
| Recovered 6–12 | 0.947 (0.603–1.485) | 0.946511 (0.603396–1.484735) | −0.000489, +0.000396, −0.000265 | Passes both bands |

[All 543 qualifying integer tables](checks.csv) include both triples and signed discrepancies, with the literal block first for comparison. The 6–12 OR of 0.9465108624 clears the printed lower boundary of 0.9465 by about 0.000011.

## What determines the two substitutions?

Each row below starts again with both outcome totals and adds only the indicated count constraint. The odds-only columns are diagnostics. The joint columns require all four confidence limits as well.

| Count constraint | Printed odds only | Printed joint | Wider odds only | Wider joint |
| --- | ---: | ---: | ---: | ---: |
| No duration counts | 31 | 1 | 36,418 | 543 |
| Table 3 total of 82 alone | 1 | 1 | 170 | 40 |
| Table 3 total of 179 alone | 1 | 1 | 121 | 9 |
| Table 3 total of 133 alone | 1 | 1 | 180 | 9 |
| All three Table 3 totals | 1 | 1 | 1 | 1 |
| Table 4 Yes column | 0 | 0 | 0 | 0 |
| Table 4 No column | 1 | 1 | 1 | 1 |
| At most two Table 4 cells changed | 1 | 1 | 1 | 1 |

- **Confidence limits.** Among the 31 printed OR matches, either <6 limit alone or the 6–12 upper limit alone selects the recovered table. The 6–12 lower limit alone leaves two. The [endpoint counts](endpoints.csv) cover every subset of limits with both ORs always required.
- **Fewest changes.** Even the 36,418 wider OR matches include no one-cell solution. The recovered table alone changes two cells and alone minimizes the sum of absolute changes at 26, the unavoidable excess. The only three-cell wider joint solution has Yes (26, 72, 71) and No (56, 87, 82). Its totals (82, 159, 153) differ from Table 3. See [counts by constraint and edit size](summary.csv) and [every wider OR match with pass flags](odds.csv).
- **Which cells must change?** Every wider joint solution changes the 6–12 Yes value of 98. Thirteen retain the >12 Yes value of 71. The exact values 81 and 62 therefore depend on precision or the additional constraints above.

### Attained counts across all 543 wider joint matches

| Quantity | Bounds from outcome totals and positive cells | <6 months | 6–12 months | >12 months |
| --- | ---: | ---: | ---: | ---: |
| Yes | 1–167 | 19–34 | 45–93 | 50–105 |
| No | 1–223 | 43, 45–68, 70 | 57–113 | 56–123, 125 |
| Total | 2–390 | 62, 65–93, 95–96, 98, 100–101, 104 | 102, 104, 106–204, 206 | 106, 108–223, 225, 227, 230 |

Every listed integer occurs. Different columns and rows cannot be combined freely. [Full attained sets](ranges.csv) also cover odds alone and printed precision.

## Reproduction and limits

Run from the project root using Python 3.14.3 and R 4.5.2 as tested. Only standard libraries are needed. The search is deterministic, with no random seed.

```sh
cd studies/PMC11616239/followup
python3 enumerate_duration.py > enumeration.txt
Rscript --vanilla verify.R > verification.txt
```

The [Python enumeration](enumerate_duration.py) covers all 372,837,285 nonnegative table pairs. Of these, 22,473,957 contain a zero, precluding a full-rank logistic model with finite estimates for both contrasts. For positive Yes counts (A,B,C) and No counts (D,E,F), set V = 169 − C and W = 225 − F. The ORs are AF/(CD) and BF/(CE). Their mean weighted by D and E is FV/(CW), which must lie between the smaller lower and larger upper OR bound. For each surviving C,F and every positive split D + E = W, intersect the integer bounds on A from both odds using B = V − A. Exact scaled cross-products include ties. Wald limits multiply and divide each OR by exp(z × SE), with z = Φ⁻¹(0.975) and SE the square root of the sum of the four reciprocal counts. [Enumeration log](enumeration.txt) records boundary distances. No joint decision is a boundary tie.

An [independent R scan](verify.R) compared 14,028 positive Yes splits against 24,976 positive No splits directly. It recovered the identical odds set, checked all endpoint and range results and fit individual-level logistic models for the 543 joint matches and the literal block. The [verification log](verification.txt) records maximum disagreement below 8 × 10⁻¹³.

These results identify a conditional count table. They cannot establish the intended entries, the authors’ individual data or whether an undocumented subset or different interval procedure was used. No adjusted fit is claimed for the other 542 wider tables. The [separate adjusted analysis](../README.md) and the [240 verified overlap combinations](../endpoints/README.md) use only the recovered split.
