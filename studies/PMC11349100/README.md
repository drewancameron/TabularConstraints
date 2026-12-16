# PMC11349100 · Adequate dietary practice in Woreta

**Finding — Compatible within the wider tolerance.** Two integer tables reproduce all 12 crude and 12 adjusted ORs with both confidence limits on the same 422 people per table. Printed precision is impossible under log-Wald inference for one age comparison. Among the 230 people with adequate dietary practice, **every integer from 52 to 99** is possible for the number who both have credit access and are food secure at the wider tolerance.

## Inputs and analysis population

[Bayih et al. (2024)](https://doi.org/10.1371/journal.pone.0307748), PMC version 1. [Table 4, p. 10](https://pmc-oa-opendata.s3.amazonaws.com/PMC11349100.1/PMC11349100.1.pdf#page=10) and the archived XML agree. The [source checks](../../batch/round3/sources.csv) and [PMC notices](../../screening/round3/notices.csv) identified no linked correction. Data availability refers to the article. The attached correspondence concerns peer review. [inputs.csv](inputs.csv) transcribes every modeled cell, OR and limit. The age 65–74 crude upper endpoint reads 21.3 despite a missing parenthesis.

- Methods pp. 3–6 describe the systematically sampled quantitative component, binary logistic regression in SPSS 26 and entry at p < 0.20. Results pp. 6–8 report 422 participants aged ≥65, 100% response and ten modeled factors. The paper reports checking missing values without specifying a separate fitted N, exclusion or imputation rule. Each Table 4 block gives 230 adequate and 192 inadequate, leaving no unknown missing overlap. Assume all 422 enter each fit.
- Adequacy requires ≥3 meals daily and food consumption score >35. Table 3 p. 8 gives 231 eating ≥3 meals. Figure 2 p. 9 gives 85.1% with acceptable scores, uniquely 359 of 422 at printed rounding. Thus each witness can be extended with 230 meeting both criteria, one meeting the meal criterion only, 129 meeting the score criterion only and 62 meeting neither. These labels can be assigned within outcome without changing any fitted predictor.
- Tables 1–2 pp. 7–8 fix sex, age, credit, household food security and the five modeled abilities. All agree with the [Table 4 margins](margins.csv) and [recorded level totals](analysis.md). The references are female, ≥85 years, no credit access, No separately for walking outside, bathing alone, carrying, picking up and standing alone, always eating alone, and food insecure.
- Assume ordinary unweighted maximum likelihood with an intercept, separate level indicators and main effects for these ten factors. Independent observations, inverse-information covariance and two-sided 95% log-Wald intervals are working assumptions.

## Joint check

Counts are exact. For each OR or limit x the printed half-width h is half one unit of its last displayed place. The wider half-width is max(h, min(0.02, 0.05 × x)). Both boundaries are inclusive. All [crude calculations](crude.csv) pass printed rounding. [Adjusted interval checks](adjusted.csv) give a direct exclusion at that precision. Log-Wald limits must multiply to the squared OR. For age 65–74 vs ≥85 the lowest possible geometric mean is √(3.85 × 18.05) = 8.336216. The largest printed-band OR is 8.325. The wider rule admits ORs from 8.336216 to 8.34 for this row.

[All refits](refits.csv) include signed discrepancies and the largest absolute discrepancy divided by its own tolerance for each triple. Example A uses [seed 5](refined_5.csv) and B uses [seed 103](refined_52_103.csv). Each independently passes all 72 reported components at the wider tolerance.

| Scenario | Published OR (95% CI) | Calculated OR (95% CI) | Calculated minus printed, in order | Printed / wider half-widths | Result |
| --- | --- | --- | --- | --- | --- |
| Crude age 65–74, both | 10.60 (5.3, 21.3) | 10.59524 (5.27508, 21.28101) | −0.00476, −0.02492, −0.01899 | (0.005, 0.05, 0.05) / (0.02, 0.05, 0.05) | Both |
| Adjusted age 65–74, A | 8.32 (3.9, 18.1) | 8.33912 (3.85011, 18.06205) | +0.01912, −0.04989, −0.03795 | Same | Wider only |
| Adjusted age 65–74, B | 8.32 (3.9, 18.1) | 8.33823 (3.85022, 18.05773) | +0.01823, −0.04978, −0.04227 | Same | Wider only |
| Adjusted food secure, B | 3.13 (1.8, 5.4) | 3.11377 (1.80522, 5.37082) | −0.01623, +0.00522, −0.02918 | Same | Wider only |

## Non-uniqueness and evidence

Among the 230 adequate cases, 99 have credit access and 183 are food secure. The overlap must be at least 99 + 183 − 230 = 52 and at most 99. The two synthetic examples start at 84 and 52 respectively. For each pooled table, reassigning integer case counts while keeping each case margin and the pooled counts fixed preserves the logistic likelihood, information matrix and all crude results. [overlap.csv](overlap.csv) gives one verified assignment per integer, using example B for 52–71 and A for 72–99. Read case counts in the named CSV's row order. Subtract them from that row's original cases plus controls to obtain the new control counts. These examples establish the full one-dimensional range without gaps. They supply no probabilities or inference about the actual overlap.

## Reproduction and limitations

Run from the repository root to repeat the direct checks and independently refit both examples and all 48 case assignments using base R.

```sh
python3 batch/check.py PMC11349100
cd studies/PMC11349100
Rscript --vanilla verify.R
```

To regenerate the integer tables in the study directory, run the following in a working copy. Tested with Python 3.14.3, NumPy 2.4.1, SciPy 1.17.1 and R 4.5.2. Numerical libraries can change a search path.

```sh
python3 search.py
python3 overlap.py
Rscript --vanilla verify.R
```

[Search](search.py) exchanges factor levels within outcomes. Preliminary starts included one unstable highly correlated initialization. A [ten-start pilot](pilot.csv) missed the wider targets. Subsequent searches emphasized standard errors separately before refining actual ORs and limits. Of seeds 1–5, the promising starts 1 and 5 received further paired exchanges. For the lower overlap bound, starts 101–103 held that count fixed. The code replays successful seeds 5 and 103, each with up to four 180-step stages, two polishing stages of up to 100 steps each and up to 30 or 22 final paired-exchange iterations. [Integer reassignment](overlap.py) checks each overlap using SciPy MILP. [Independent verification](verify.R) checks exact counts, rank, convergence, score, information and all componentwise bands. The conclusions depend on the recorded model and CI conventions. Different exclusions or interval methods would require separate checks.
