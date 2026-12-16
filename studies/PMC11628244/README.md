# PMC11628244 · Dietary non-adherence

**Further investigation.** The [follow-up enumeration](followup/README.md) releases all BMI counts and examines how many published components can hold together, including possible exclusions.

**Finding.** The stated BMI categories cannot describe a common sample across Tables 2 and 4. Even using only Table 4, the BMI counts cannot give the reported crude results under ordinary logistic regression at either tolerance.

## Population and constraints

[Table 4 on page 7](https://pmc-oa-opendata.s3.amazonaws.com/PMC11628244.1/PMC11628244.1.pdf#page=7) reports 405 respondents out of 421 eligible. Each of the eleven [predictor blocks](inputs.csv) gives [260 non-adherent and 145 adherent participants](margins.csv). The Results interpret non-adherence as the event. No further fit exclusion or overlap of missing categories is identifiable. The [analysis record](analysis.md) fixes the Table 4 references, ordinary unweighted logistic model and 95% log-Wald interval assumption.

| BMI category | [Table 2 total, p. 5](https://pmc-oa-opendata.s3.amazonaws.com/PMC11628244.1/PMC11628244.1.pdf#page=5) | Table 4 non-adherent | Table 4 adherent | Table 4 total |
| --- | ---: | ---: | ---: | ---: |
| Underweight | 21 | 92 | 16 | 108 |
| Normal | 208 | 89 | 44 | 133 |
| Overweight | 153 | 56 | 46 | 102 |
| Obesity | 23 | 23 | 39 | 62 |

Both sets of totals exhaust all 405 respondents. No permutation of levels or reversal of the binary event can reconcile them. Distinctions between > and ≥ for family size and glycemia do not affect BMI.

## Direct and adjusted checks

Obesity is the reference. Differences below are calculated minus printed, in point, lower and upper order.

| BMI level | Printed crude OR (95% CI) | Calculated OR (95% CI) | Differences |
| --- | --- | --- | --- |
| Underweight | 1.09 (0.29–4.40) | 9.750 (4.653–20.432) | +8.660, +4.363, +16.032 |
| Normal | 1.05 (0.41–2.69) | 3.430 (1.828–6.435) | +2.380, +1.418, +3.745 |
| Overweight | 0.50 (0.19–1.29) | 2.064 (1.082–3.939) | +1.564, +0.892, +2.649 |

All three estimates miss even at ±0.02. Reversing the event gives 0.103 for underweight, also incompatible. Across 16 [crude contrasts](crude.csv) 15 have some component outside printed precision and five remain outside the wider bands. Among 16 [adjusted contrasts](adjusted.csv) five fail a necessary Wald condition at printed precision and one persists. Medium income versus high is printed as 2.75 (1.49–5.55). Even the smallest wider-band geometric midpoint is 2.851, above the largest permitted point estimate of 2.77. The Results text on page 5 gives 2.7 (1.47–5.13) instead. Using that alternative would leave the BMI contradiction unchanged.

## Conditional recovery

As a separate sensitivity question, remove only the disputed BMI cells and preserve Table 2 BMI totals, the 260-event total and the three Table 4 crude BMI targets with both limits. [Exhaustive integer recovery](recover.py) found **zero of 53,680** positive splits at either tolerance, both for non-adherence and for the reversed event. A zero cell would prevent a finite unpenalized fit. Even the smallest possible maximum absolute discrepancy over all nine components is 0.3191 for non-adherence and 0.3241 for adherence. The [closest allocations](recovery.csv) are misses. This conditional result rules out a fix consisting solely of replacing the BMI cross-tab under these assumptions.

No adjusted search is needed to exclude the combined constraints. Clarification of the actual BMI categories, event cells, sample and output would be needed to check a revised specification. The evidence does not establish the cause.

## Reproduction

The limiting entries were verified in XML and PDF. Run from the project root using Python 3 and base R. [The R check](verify.R) refits crude results and independently enumerates the BMI splits in a different order.

```sh
python3 batch/check.py PMC11628244
(cd studies/PMC11628244 && python3 recover.py && Rscript --vanilla verify.R)
```
