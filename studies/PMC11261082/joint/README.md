# Myanmar · Table 4 adjusted column in isolation

**Unresolved.** Two sets of six searches preserved every Table 1–3 predictor count by outcome. None reproduced the 21 adjusted odds ratios and 42 limits simultaneously at either tolerance. The [separate exclusion for the crude column](../followup/README.md) depends on exhaustive enumeration. These searches cannot establish any additional incompatibility.

## Inputs and tests

Use [the recorded model](analysis.md), [all levels and targets](../inputs.csv), [Tables 1–4 and footnote a](https://pmc.ncbi.nlm.nih.gov/articles/PMC11261082/#tbl4). The 552 observations after 28 reported exclusions have 176 cases at EPDS ≥10 and 376 noncases. Every modeled factor has these totals. Assume one unweighted logistic model with intercept and all 21 binary main effects, model-based 95% log-Wald limits, no further deletion or imputation. Preserve the printed integer counts where duplicate percentages conflict. Use ±0.005 at printed precision and ±max(0.005, min(0.02, 0.05x)) per reported component x in the sensitivity analysis.

Check both family-type codings since reversing just that comparison recovers the printed crude row. Under the second coding only, compare the published adjusted family-type numbers to extended versus nuclear. Do not require any crude targets in this exploratory branch.

## Closest candidates

These are misses. In each coding choose the run with the smallest maximum absolute discrepancy divided by its allowed wider tolerance, out of six final candidates. See [all runs](search_log.csv) and the [independent refits with differences for every target](refits.csv).

| Family contrast | Seed | Components outside printed / wider bands | Largest scaled discrepancy in the wider check |
| --- | ---: | ---: | --- |
| [Nuclear vs extended](literal_best.csv) | 5 | 58 / 33 | 2.74 times the tolerance, family-type lower limit 1.04523 vs 1.10 |
| [Extended vs nuclear](reversed_family_best.csv) | 5 | 57 / 34 | 2.86 times the tolerance, parents-in-law support upper limit 3.81725 vs 3.76 |

For the first candidate the adjusted partner-support result was 11.29792 (5.64370–22.61689), compared with 11.28 (5.62–22.63). Its differences were +0.01792, +0.02370 and −0.01311. The lower limit alone fails this row at the wider tolerance. Neither run identifies a necessary error in any specific adjusted result.

## Reproduction and limitations

In this folder run `Rscript --vanilla verify.R` to independently expand and refit both saved candidates. To repeat the [search](search.py), run `OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 python3 search.py` in a working copy before verifying. The [solver](../../../batch/swapfit.py) ranks outcome-preserving label swaps using derivatives of coefficients and limits. It checks proposed gains by refitting, using seeds 1–6 in each coding and at most 480 iterations per start. A stalled search can miss solutions. Different linear algebra libraries can change the search path. The exact fitted model, coding and covariance procedure would help resolve the adjusted-only question.
