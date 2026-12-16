# PMC11499910 · Functional disability, Tables 1–2

**Finding — Incompatible with 95% log-Wald intervals at both tolerances.** The divorce estimate 1.32 cannot be the geometric centre of 0.66–3.08 even under the wider rule. Releasing only its upper limit permits a common integer fit to **all 59 remaining components** at the wider tolerance.

## Inputs and analysis population

[Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC11499910/#tab2) and the [publisher PDF p. 6](https://pmc-oa-opendata.s3.amazonaws.com/PMC11499910.1/PMC11499910.1.pdf#page=6) agree. [PMC versions](../../screening/round3/versions.csv) and [notices](../../screening/round3/notices.csv) list version 1 with no relevant notice. The [analysis plan](analysis.md) records the source totals before fitting. [Inputs](inputs.csv) use the assigned Table 2 where the abstract and narrative give other limits, including 4.88 for age ≥70 in the narrative and 4.96 in the table.

Methods pp. 2–3 and Results pp. 4–6 describe multistage household sampling of adults aged ≥60. Of 636 planned, 598 participated. Functional disability denotes at least one activity limitation, Barthel Index ≤95. Table 1 p. 5 uses No then Yes and Table 2 uses Yes then No. After reversing the order the modeled cells agree exactly. All [eight factors](margins.csv) cover 177 cases and 421 controls. There is no further missingness in these margins and no separate exclusion, imputation or regression denominator specified.

The SPSS 25 logistic analysis screened at p < 0.2. Results pp. 5–6 list the eight selected terms. Assume an intercept and categorical main effects for all eight together, with the references age 60–64, married, physically active (≥150 minutes/week), and absence of comorbidity, past-year hospitalisation, cognitive impairment, medication use and depression. The thresholds are MMSE ≤24 for cognitive impairment and GDS ≥5 for depression. The stated design effect of 1.5 was used to calculate sample size. No survey fitting, weighting or CI algorithm is described. The working fit uses ordinary independent unweighted maximum likelihood and model-based 95% log-Wald limits.

## Joint check

Printed half-width h is 0.005 for each displayed component. The wider half-width max(h, min(0.02, 0.05x)) is 0.02 for every target. Both endpoints and the estimate are checked separately for each row. All [crude calculations](crude.csv) pass the wider band. Eight endpoints across six rows miss printing. The decisive [adjusted test](adjusted.csv) is independent of these cells.

For a log-Wald interval, OR² = lower × upper. The smallest geometric centre allowed for divorce by the wider endpoints is √(0.64 × 3.06) = **1.39943**. The largest allowed point estimate is **1.34**. No change in the sample, adjustment set or SE can remove that gap while retaining log-Wald construction. Age ≥70 also fails printed symmetry, with √(1.025 × 4.955) = 2.25364 above 2.245. Its wider bands overlap.

| Contrast | Published OR (95% CI) | Calculated OR (95% CI) | Differences, OR / lower / upper | Result |
| --- | --- | --- | --- | --- |
| Divorce, crude from counts | 3.31 (2.11–5.20) | 3.31104 (2.10733–5.20231) | +0.00104 / −0.00267 / +0.00231 | Printed |
| Divorce, adjusted in fit_range | 1.32 (0.66–3.08) | 1.30036 (0.67898–2.49043) | −0.01964 / +0.01898 / −0.58957 | Only upper fails wider |
| Age ≥70, adjusted in fit_range | 2.24 (1.03–4.96) | 2.25475 (1.02347–4.96730) | +0.01475 / −0.00653 / +0.00730 | Wider |
| Divorce, adjusted in fit_upper | 1.32 (0.66–3.08) | 1.31112 (0.67982–2.52866) | −0.00888 / +0.01982 / −0.55134 | Only upper fails wider |

[Independent refits](refits.csv) cover both [fit_range](fit_range.csv) and [fit_upper](fit_upper.csv). In each allocation the sole wider failure across all crude and adjusted ORs and endpoints is the divorce upper limit. The two synthetic upper limits show why even this restricted calculation does not identify a unique replacement.

When only the divorce **point** is released, the [closest saved attempt](near_point.csv) still misses some other components, the largest remaining gap being 0.024402 at the depression lower limit. Releasing only the divorce **lower** limit leaves a [miss of 0.066594](near_lower.csv) at the divorce point in the best saved attempt. Both of those conditional questions remain unresolved. The exclusions above rely on arithmetic, independent of the search results.

## Non-uniqueness and evidence

| Conditional count with only the divorce upper limit released | Outer bounds | Attained integers | Evidence |
| --- | --- | --- | --- |
| Physically active with comorbidity among disabled participants | max(0, 16 + 48 − 177) to min(16, 48) | **0–16, every integer** | [Range](range.csv), [allocations](reallocations.csv) |

The integer programme reassigns case counts within fixed profile totals while preserving each predictor's case counts. These are sufficient for the ordinary logistic likelihood and model-based information. Read each case vector in the named profile file's row order and subtract from the pooled profile counts for controls. R independently checked all 17 allocations. No allocation satisfies the unreleased table at either tolerance.

## Reproduction and limitations

From here, with Python 3, NumPy, SciPy and base R, check the saved evidence.

```sh
python3 ../../batch/check.py PMC11499910
Rscript --vanilla verify.R
```

To regenerate the searches in a working copy, run the following commands. Numerical libraries can alter search paths.

```sh
python3 search_conditions.py
for component in upper point lower
do
  python3 refine.py "$component"
  python3 extend.py "$component"
done
python3 extend.py range
python3 reallocate.py
Rscript --vanilla verify.R
```

[Initial searches](search_conditions.py) used seeds 111–116 and up to 140 iterations per seed for each omitted component, steering it loosely toward the geometric-centre identity. [Refinement](refine.py) drops the component from the objective, using seed 821 and up to 1,800 steps. Within-outcome exchanges of one or two pairs preserve the tables. [Extension](extend.py) allows up to 700 steps per seed 822–830, restarting each time from the best previous table. Upper succeeded at 823. Range targeted a pooled count within one of 17, enough to seek 16 cases with both characteristics, and succeeded at 822. [Reassignment](reallocate.py) verified each intermediate integer. No unreported estimate is attributed to the paper. Clarification of the divorce row and interval method is the smallest missing information for the main conflict.
