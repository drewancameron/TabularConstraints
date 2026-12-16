# PMC11054689 · Social media advertising and unhealthy eating

**Further investigation.** The [follow-up analysis](followup/README.md) verifies that the point estimates fit the counts, then tests the reported limits under both Wald and profile-likelihood procedures.

**Finding.** Under ordinary unweighted logistic regression with model-based 95% log-Wald intervals, the reported adjusted results cannot arise from the linked counts. Six intervals are too narrow even under an optimistic information bound that permits further exclusions.

## Population and constraints

[Tables 1, 2 and 4 on pages 5–7](https://pmc-oa-opendata.s3.amazonaws.com/PMC11054689.1/PMC11054689.1.pdf#page=5) give the outcome margins for all seven [Table 5 predictors](inputs.csv). Every [block](margins.csv) includes 375 respondents with unhealthy eating and 96 with healthy eating. Sections 2.1–2.4 describe the online sample of 471, exclusion of pretest responses, and a screened SPSS binary model. A separate fit N, imputation rule and CI algorithm are unspecified. The [analysis record](analysis.md) defines the assumptions, including the village count of 15 from 16 total less one healthy respondent. There is no crude regression column.

## What the confidence limits require

Consider viewing ads one to three times weekly versus no ads in the previous month. [Table 4 on page 7](https://pmc-oa-opendata.s3.amazonaws.com/PMC11054689.1/PMC11054689.1.pdf#page=7) gives 98 unhealthy and 21 healthy respondents versus 20 and 24 respectively. [Table 5 on page 8](https://pmc-oa-opendata.s3.amazonaws.com/PMC11054689.1/PMC11054689.1.pdf#page=8) reports an adjusted OR of 2.58 (2.19–4.73).

- A Wald interval on the log scale must have the point estimate as its geometric midpoint. Even at ±0.02 the lowest possible midpoint is √(2.17 × 4.71) = 3.197, above the highest permitted point, 2.60.
- Even disregarding the point, the widest permitted interval implies a log OR standard error at most log(4.75 / 2.17) / (2 × 1.959964) = 0.1999.
- An observation contributes at most 1/4 unit of Bernoulli information for its category intercept. With a separate intercept for each exposure level, the group information matrix is diagonal before adjusting for other terms. Estimating other terms can only decrease information. The standard error of the difference must therefore be at least 2√(1/119 + 1/44) = 0.3529. Dropping records only raises this minimum. Using both event margins on the full sample tightens it to 0.3866.

All 18 adjusted triples were checked. [The simultaneous bounds](adjusted.csv) exclude 11 at printed precision and 10 at the wider tolerance. [The independent width check](widths.csv) excludes all three viewing frequencies and three appetite contrasts even using the wider endpoint bands and just the group sizes. These overlap with the midpoint failures.

No redistribution of respondents over the remaining predictors can overcome these bounds. No search was needed. The conclusion concerns a conventional model-based Wald analysis. Clarification of weighting, category definitions, alternative variance or interval methods and the actual regression output would be needed to assess another scenario.

## Reproduction

The decisive cells were confirmed against the article PDF and XML. Use Python 3 and base R from the project root. [The R check](verify.R) verifies all group totals, independently checks the midpoint condition and computes the weaker bound allowing sample exclusions.

```sh
python3 batch/check.py PMC11054689
(cd studies/PMC11054689 && Rscript --vanilla verify.R)
```
