# PMC11665452 · Street vendor hygiene practices

**Finding.** The linked tables cannot describe the same hygiene and knowledge indicators for the same 210 vendors. Considered separately, **Table 5 is compatible at the wider tolerance**. A verified integer allocation reproduces all 13 crude ORs and their 26 limits at printed precision, and all 13 adjusted ORs and their 26 limits within the wider bands. Whether all adjusted results can match at printed precision remains unresolved.

## Population and constraints

[Methods on page 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC11665452.1/PMC11665452.1.pdf#page=3) describe good hygiene as the event. Knowledge and hygiene each use a score dichotomized at its mean. The study planned for 219 vendors and reports 210 respondents. Completeness was checked. [Table 5](https://pmc-oa-opendata.s3.amazonaws.com/PMC11665452.1/PMC11665452.1.pdf#page=6) has eight complete [predictor blocks](inputs.csv), each covering all 210. There is no documented second denominator, score threshold or missingness rule to distinguish this regression sample. The [analysis record](analysis.md) details the working assumptions.

| Indicator | Descriptive table | Implied by Table 5 |
| --- | ---: | ---: |
| Good hygiene practice | [Table 2, p. 5](https://pmc-oa-opendata.s3.amazonaws.com/PMC11665452.1/PMC11665452.1.pdf#page=5) gives 136 | 102 in [every block](margins.csv) |
| Poor hygiene practice | 74 | 108 |
| Good knowledge | [Table 4, p. 6](https://pmc-oa-opendata.s3.amazonaws.com/PMC11665452.1/PMC11665452.1.pdf#page=6) gives 42 | 78 + 52 = 130 |
| Poor knowledge | 168 | 24 + 56 = 80 |

No rearrangement of associations, reversal of the binary labels or exclusion of a subset while retaining 210 respondents reconciles these totals. For example, the Table 5 sex rows give 9 men and 93 women with good practice. The linked assignment has no solution under shared coding. Separate definitions or tabulations would need to be confirmed.

## Conditional reconstruction of Table 5 alone

The secondary question keeps all Table 5 counts and targets, allowing the descriptive indicators to be distinct. Assume ordinary unweighted main-effects logistic regression and model-based 95% log-Wald intervals. For each OR or limit x the printed tolerance is ±0.0005 and the wider tolerance is ±max(0.0005, min(0.02, 0.05 x)). [All crude comparisons](crude.csv) pass printed precision. [Necessary adjusted checks](adjusted.csv) alone establish no fit. A separate integer search yielded a [candidate allocation](refined.csv) with 210 respondents grouped into 86 occupied profiles. Base R independently verified all margins and fitted targets. The largest absolute difference among the 39 adjusted components was 0.0188342.

| Adjusted contrast | Table 5 OR (95% CI) | Verified OR (95% CI) | Differences for OR, lower, upper |
| --- | --- | --- | --- |
| Female versus male | 0.191 (0.043–0.840) | 0.18857 (0.04239–0.83879) | −0.00243, −0.00061, −0.00121 |
| >5 versus ≤2 years of experience | 5.793 (1.419–23.649) | 5.79503 (1.41958–23.65655) | +0.00203, +0.00058, +0.00755 |
| Good versus poor knowledge | 2.726 (1.317–5.643) | 2.73908 (1.32511–5.66183) | +0.01308, +0.00811, +0.01883 |

[All adjusted refits, differences and tolerances](verified.csv) are from this one allocation. This example does not establish how the authors’ data were distributed.

### Non-uniqueness

Among the 108 vendors with poor hygiene practice, five are male and 52 have good knowledge in Table 5. The count having both characteristics lies between max(0, 5 + 52 − 108) and min(5, 52). **Every integer from 0 through 5 is attained** by a [verified allocation](splits.csv) satisfying all Table 5 targets at the wider tolerance.

For the six allocations we fixed the total number of vendors per joint predictor profile and varied the assignment of outcomes. The predictor-by-outcome counts keep the logistic sufficient statistics fixed, and the profile totals keep the remaining likelihood and information terms fixed. The six fits therefore agree. This proves the full range for one illustrative count chosen after finding a fit. It provides no probability distribution over the allocations.

## Reproduction

The limiting entries were checked in the article PDF and XML. From the project root, verify the saved allocations with Python 3 and base R.

```sh
python3 batch/check.py PMC11665452
(cd studies/PMC11665452 && Rscript --vanilla verify.R)
```

To rerun the numerical search from this paper directory use the commands below. Tested with NumPy 2.4.1, SciPy 1.17.1 and R 4.5.2. Numerical ordering can change the search path.

```sh
python3 -B search.py
python3 -B refine.py
python3 -B range.py
Rscript --vanilla verify.R
```

- [Search](search.py) used six within-outcome randomized starts, seeds 9041–9046, with 600 iterations each. Swaps were ranked by the derivative of a weighted log OR and SE loss. [Run history](starts.csv), [initial trial](trial.csv) and [its fitted values](trial_fit.csv) record this stage. It did not yet produce a simultaneous match.
- [Refinement](refine.py) used paired swaps and normalized log interval discrepancies. Seeds 9101–9103 each had a 220-step budget. Seed 9103 reached the wider band at step 79. See [run history](refinement.csv) and [Python fit](refined_fit.csv).
- [Range recovery](range.py) used integer feasibility with SciPy to redistribute outcomes. [Verification](verify.R) checked the synthetic tables against the exact margins, recomputed all crude and adjusted fits with grouped binomial models and compared them to the targets. It also checked the cross-table conflicts separately.
