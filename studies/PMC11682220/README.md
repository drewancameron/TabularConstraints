# PMC11682220 · Nurse burnout, Table 6

**The 16-factor model and integer margins admit a simultaneous match under an exploratory ±0.02 band.** All 16 crude and 16 adjusted ORs and all 64 confidence limits fit at that tolerance. The two planned bands fail on fixed crude results, with a particularly small miss under the wider rule.

## Inputs and population

[Article and Table 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC11682220/#Tab6) · [Analysis plan](analysis.md) · [Inputs](inputs.csv) · [Linked rows](linked.csv)

Each [margin](margins.csv) gives 177 cases of burnout and 183 noncases. All 360 respondents remain eligible under the common-sample assumption. The 14 nonrespondents are outside the tables. All modeled category counts agree with Tables 2–5. One repeated percentage requires a qualification. Table 3 gives 146 people reporting low difficulty as 40.8% of 360. That count gives 40.56%, rounding to 40.6%. Requiring this percentage as well would exclude every allocation. The witnesses below retain the exact counts and target the Table 6 regression results.

Use the displayed references with ordinary unweighted main-effects logistic regression and model-based 95% Wald limits. The interval method and the exact fit-specific N were not reported separately.

## Joint check

| Comparison | Printed OR (CI) | Calculated OR (CI) | Calculated minus printed |
| --- | --- | --- | --- |
| Prospect of promotion yes vs no, crude | 0.29 (0.17–0.48) | 0.29475 (0.17902–0.48530) | +0.00475, +0.00902, +0.00530 |
| Same, adjusted, seed 85 | 0.53 (0.26–1.07) | 0.51386 (0.25113–1.05145) | −0.01614, −0.00887, −0.01855 |
| Primary vs tertiary hospital, adjusted, seed 85 | 2.56 (1.38–4.77) | 2.57594 (1.38695–4.78422) | +0.01594, +0.00695, +0.01422 |

[Crude results](crude.csv) · [Independent R fits](verify_crude.csv) · [Adjusted necessary conditions](adjusted.csv) · [All adjusted refits](candidate_refits.csv)

Only two crude triples round as printed. Fifteen pass the wider rule. The remaining miss is the promotion lower limit of 0.17901579. The 5% cap on the target of 0.17 sets an upper edge of 0.1785. The excess is 0.000516. No reallocation can change that limit if the stated cells and interval assumptions apply.

**Display precision matters here.** Rounding first to three decimal places and then dropping the third digit reproduces [all 48 crude components](display.csv). This exploratory observation gives a possible explanation without establishing how the table was produced. No saved candidate matches the adjusted column under mixed two-place rounding or truncation. That question remains open.

The uniform ±0.02 sensitivity relaxes the cap on small components. [Seed 85](candidate_85.csv), [seed 86](candidate_86.csv) and [seed 87](candidate_87.csv) all satisfy the 96 components with the same counts within each candidate. They also match the 48 adjusted components under the planned wider rule. The largest adjusted error for seed 85 is 0.0199272 or less. The search used up to 2,000 iterations per seed, with successes after 316, 235 and 237 iterations. The other attempts stalled after 436, 346 and 384 iterations respectively. Their nearest tables are retained for [83](candidate_83.csv), [84](candidate_84.csv) and [88](candidate_88.csv).

## What remains undetermined

Among 183 noncases, 87 are female and seven report alcohol use. The marginal overlap can run from zero through seven. **Every integer from 0 to 7 is attained** even at fixed seed 85 predictor profile totals under the uniform ±0.02 rule. Each [split](splits.csv) column gives case counts in the order of the seed 85 profiles. Subtract from each original profile total to obtain noncases. [Verification](range.csv) checks every margin and independently refits each solution. Holding the profile totals and the cases per predictor level fixes the likelihood up to constants for this main-effects model. These synthetic allocations do not identify any actual individual's responses.

## Reproduction

From the repository root, use Python 3 and base R. The linked-row check uses XML from `python3 screening/calibrate.py`. The two optional search steps require NumPy and SciPy. The swap search ranks margin-preserving exchanges using derivatives of coefficients and standard errors. It refits trial changes and then minimizes excess errors in the ORs and both limits. An integer solver finds the saved splits. The R verifier checks the decisions without rerunning the search.

```sh
python3 batch/check.py PMC11682220
python3 studies/PMC11220119/linked.py PMC11682220
python3 studies/PMC11682220/display.py
# Optional regeneration
for seed in 83 84 85 86 87 88; do python3 studies/PMC11220119/search.py PMC11682220 "$seed"; done
python3 studies/PMC11220119/range.py PMC11682220
Rscript --vanilla studies/PMC11220119/verify.R PMC11682220
```
