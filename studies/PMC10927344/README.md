# Uganda iron deficiency anaemia · Tables 1 and 3

**The linked counts and crude results cannot all hold.** In a separate analysis restricted to the adjusted Table 3 predictors, verified integer allocations match all nine adjusted ORs and all 18 confidence limits within the wider bands.

## Inputs and denominators

[PDF, Tables 1 and 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC10927344.1/PMC10927344.1.pdf#page=4) · [Analysis plan](analysis.md) · [Transcribed cells](inputs.csv) · [Totals](margins.csv)

Table 1 has 196 boys and 168 girls. Table 3 gives 93 + 105 = 198 boys and 58 + 108 = 166 girls. Both cover 364 participants. Missing rows alone cannot increase the number of boys. Table 3 gives 151 cases and 213 noncases. Deworming covers only 121 cases and 169 noncases. The added residual level of 30 and 44 keeps the full sample intact without treating unlisted participants as observed in that crude comparison. Its eligibility rule needs confirmation. The five adjusted predictor blocks cover the full sample. Table 2 concerns the anaemic subset.

## Direct comparisons

| Table 3 crude contrast | Published OR (CI) | From cells | Differences in OR, lower, upper |
| --- | --- | --- | --- |
| Unacceptable vs acceptable meal frequency | 1.38 (1.08–1.77) | 1.7468 (1.1466–2.6611) | +0.3668, +0.0666, +0.8911 |
| Stunted vs not | 1.09 (0.82–1.44) | 0.8678 (0.5461–1.3788) | −0.2222, −0.2739, −0.0612 |

The meal cells force (84 × 124)/(89 × 67). Even reversing the event gives 0.5725. Neither direction fits the point, irrespective of interval convention. Among 41 [crude comparisons](crude.csv), 14 miss at printed precision and seven at the wider band. Two HIV-category rows are each close to the other's printed output. The deworming and exclusive breastfeeding rows are close to reciprocal contrasts. None of these alternative readings resolves meal frequency or the sex totals. Both PDF and XML contain these entries.

## Conditional adjusted fit and non-uniqueness

For this branch alone retain Table 3 margins for sex, current diarrhoea, meal frequency, vegetables and fruits, keeping their exact counts and references. Omit contradictory Table 1 totals and crude targets explicitly. All [adjusted necessary checks](adjusted.csv) pass. No evidence identifies the individual observations.

The [closest saved table](closest.csv) gives 1.77647 (1.13889–2.77099) for meal frequency versus 1.78 (1.14–2.77), differences −0.00353, −0.00111 and +0.00099. Its largest absolute discrepancy across all 27 adjusted components is 0.01073. All [five refits](refits.csv) match the wider tolerance. The adjusted-only question at printed precision remains unresolved.

Among 151 cases, the male count is 93 and the count with current diarrhoea is 46. Every possible overlap from **0 through 46** is [attained](range.csv) with all adjusted targets inside the wider bands. The [47 assignments](reallocations.csv) establish the full one-dimensional range for this narrower branch.

## Reproduction

Run `python3 batch/check.py PMC10927344` and `Rscript --vanilla batch/verify.R` from the root. See [search and range reproduction](../../batch/README.md#reproduction). The main search found fits from seeds 111–113. Seed 243 targeted zero overlap. The independent R verifier checks exact margins, expanded individual fits and every saved reassignment.
