# PMC10912183 · Double burden of malnutrition in mother–child pairs

**Finding.** The child dietary-diversity totals are reversed between Tables 2 and 4. Under the log-Wald assumption, eight adjusted contrasts in Table 4 also have no simultaneous match for their estimates and both confidence limits, even at the wider tolerance.

## Population and constraints

One child was selected per participating mother. There were 661 participating pairs out of 702. [Table 4 on page 8](https://pmc-oa-opendata.s3.amazonaws.com/PMC10912183.1/PMC10912183.1.pdf#page=8) gives [96 events and 565 non-events](margins.csv) in each of six [predictor blocks](inputs.csv), consistent with the overall Table 3 endpoint. The event combines the two specified maternal and child malnutrition patterns. The components can overlap. No model-specific exclusions or imputation are specified. The [analysis record](analysis.md) sets out the two-stage sampling design and working assumption of ordinary unweighted logistic regression.

## Linked counts

| Child dietary diversity | [Table 2, page 6](https://pmc-oa-opendata.s3.amazonaws.com/PMC10912183.1/PMC10912183.1.pdf#page=6) | Table 4 cases | Table 4 noncases | Table 4 total |
| --- | ---: | ---: | ---: | ---: |
| Low, fewer than four groups | 456 | 45 | 160 | 205 |
| High, at least four groups | 205 | 51 | 405 | 456 |

Both tables use the same cut point and cover all 661 pairs. The high-versus-low crude estimate using the Table 4 labels is 0.4477 (0.2882–0.6957), matching 0.45 (0.29–0.70) at ±0.005. Reversing only the Table 4 category names to match Table 2 would give 2.2335 (1.4375–3.4702) for high versus low. Keeping the printed effect under those new labels would also require reversing the contrast. Swapping the Table 2 labels would be a different interpretation. Neither alternative was imposed.

## Regression constraints

Four of 13 [crude comparisons](crude.csv) miss at printed precision and all match at the wider tolerance. For a log-Wald interval, the estimate equals the geometric mean of the endpoints. For richest versus poorest the reported adjusted estimate is 2.72 (2.01–5.63). Even allowing ±0.02 throughout, the lowest possible midpoint is √(1.99 × 5.61) = 3.341, above the highest permitted estimate, 2.74. For this contrast the fixed counts impose an additional minimum standard error. The [adjusted checks](adjusted.csv) record the combined bounds. Eight of the 13 adjusted rows fail the midpoint condition at both tolerances.

There is no common allocation under the literal constraints. The Results also mention maternal dietary diversity as a covariate, where Table 4 displays child sex and omits maternal diversity. Changing the adjustment set cannot restore log-Wald centering. A different CI method would require confirmation, and the label conflict is independent of CI construction. The actual child categories, model terms and interval method are needed for a revised check.

## Reproduction

Key entries were checked in PDF and XML. Run the following from the project root using Python 3 and base R. [The R verifier](verify.R) independently refits the crude contrasts and tests the endpoint-product condition.

```sh
python3 batch/check.py PMC10912183
(cd studies/PMC10912183 && Rscript --vanilla verify.R)
```
