# PMC11220119 · Current syphilis, Tables 1 and 2

**The two tables disagree on exact counts. Table 2 alone admits an integer allocation at the planned wider tolerance.** Three witnesses reproduce all 15 crude and 15 adjusted ORs and all 60 confidence limits in the overall model. The full set of linked counts cannot hold simultaneously.

## Inputs and population

[Tables 1 and 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC11220119/#T2) · [Analysis plan](analysis.md) · [Table 2 inputs](inputs.csv) · [Linked cells and rates](linked.csv)

Each of the seven [Table 2 predictor margins](margins.csv) includes 1,717 positives and 29,027 negatives among 30,744 participants. Treat unknown STI history as a modeled level. Include both nonlocal residence categories separately. No model-specific exclusions are specified. The seven displayed predictors define the conditional fit. Additional terms, particularly treatment duration mentioned in Results, would change the question. Keep the separate route-specific models in Table 3 outside this check.

| Constraint | Table 1 | Table 2 |
| --- | --- | --- |
| Homosexual route, positives | 1,154 | 1,151 |
| CDC treatment institution, negatives | 3,915 | 4,147 − 230 = 3,917 |

In Table 1 the route cells also give 1,154 + 12,590 = 13,744 against a row N of 13,741. The CDC cells give 230 + 3,915 = 4,145 against a row N of 4,147. Two absent observations could account for the latter gap alone. Missing observations cannot make the first pair exceed its denominator. The Results text mentions 16,331 heterosexual participants in the subgroup discussion. Both overall tables show 16,631, and using 16,331 would remove 300 people from the overall partition. These discrepancies need clarification before interpreting both tables together.

## Table 2 as a separate scenario

Assume ordinary main-effects logistic fits with model-based 95% log-Wald intervals and the Table 2 denominators. All printed Table 2 level percentages round from its counts. Exactly 12 of 15 [crude triples](crude.csv) pass printed precision and all 15 pass the wider tolerance. The three misses are the divorced/separated and prior STI odds ratios and municipal hospital lower limit, differing by 0.00519 to 0.00547. These are small discrepancies at a ±0.005 cutoff. [R fits](verify_crude.csv) agree with the direct calculation.

| Comparison | Reported OR (CI) | Calculated OR (CI) | Calculated minus reported |
| --- | --- | --- | --- |
| Divorced/separated vs single, crude | 0.75 (0.65–0.85) | 0.74467 (0.65407–0.84783) | −0.00533, +0.00407, −0.00217 |
| Male vs female, adjusted, seed 83 | 2.12 (1.69–2.66) | 2.13823 (1.70705–2.67832) | +0.01823, +0.01705, +0.01832 |

All [adjusted necessary conditions](adjusted.csv) are open. At the wider tolerance the [seed 83](candidate_83.csv), [seed 84](candidate_84.csv) and [seed 85](candidate_85.csv) searches produced independently verified witnesses after 213, 226 and 225 iterations. Each started from shuffled levels within outcome groups and could run for up to 3,000 iterations. [Complete adjusted refits](candidate_refits.csv) give every residual. The largest adjusted error for seed 83 is below 0.019952. These constructions cannot reconcile Table 1.

## Non-uniqueness

Of 1,717 positive cases, nine are in the “Others” route category and 159 have unknown prior history. **Every overlap from 0 through 9 remains possible** under the wider Table 2 scenario. Those endpoints exhaust the marginal bounds. Each [split](splits.csv) gives a column of case counts for the seed 83 profiles, in file order. Subtract each from its fixed profile total to recover the noncases. Preserving the cases per predictor level and the profile totals preserves the main-effects logistic likelihood up to constants. The [verification](range.csv) checks every integer solution and refits the model independently. These are synthetic examples. Other joint quantities can remain undetermined.

## Reproduction

From the project root, run with Python 3 and base R. The linked-row check uses cached XML from `python3 screening/calibrate.py`. The optional [swap search](search.py) and [integer split search](range.py) require NumPy and SciPy. The swap search ranks exchanges by the derivatives of the log ORs and standard errors, refits trial changes and then targets violations of the componentwise bands. The [R verifier](verify.R) checks all margins and model fits directly from the saved tables.

```sh
python3 batch/check.py PMC11220119
python3 studies/PMC11220119/linked.py PMC11220119
# Optional regeneration
for seed in 83 84 85; do python3 studies/PMC11220119/search.py PMC11220119 "$seed"; done
python3 studies/PMC11220119/range.py PMC11220119
Rscript --vanilla studies/PMC11220119/verify.R PMC11220119
```
