# PMC11430934 · Work-related burnout in community pharmacists

**Finding — incompatible at printed precision, unresolved at the wider tolerance.** Five of eleven linked crude comparisons miss ordinary two-decimal rounding by less than 0.0005 beyond the boundary. All crude triples meet the wider bands. All eleven adjusted triples pass the individual necessary conditions, but the integer searches did not reproduce them together.

## Inputs and analysis population

See [PMC11430934.1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11430934/), [PDF §§2.3–2.5 and Tables 1–4](https://pmc-oa-opendata.s3.amazonaws.com/PMC11430934.1/PMC11430934.1.pdf#page=8) and [supplement Table S2, pp. 2–3](https://pmc-oa-opendata.s3.amazonaws.com/PMC11430934.1/healthcare-12-01834-s001.zip). The [version](../../screening/round3/versions.csv) and [notice](../../screening/round3/notices.csv) checks found no later version or linked correction. See the [analysis plan](analysis.md), [transcription](inputs.csv) and [totals](margins.csv).

Each of 226 community pharmacists submitted a survey requiring all fields. An event was an average work-related Copenhagen Burnout Inventory score ≥50. Table 2 on p. 6 records 188 events and 38 nonevents. Each of the five assigned Table 3 blocks (pp. 8–9) sums to those totals and reproduces its Table 1 category sizes (pp. 5–6). The three singleton categories excluded in Table 3 and S2 belong to marital status, outside the assigned regression. All 226 are therefore assumed to enter each linked fit, with no missingness overlap to specify.

Use the five factors in Table 4's work-related block on p. 11 and their corresponding S2 crude rows. Reference levels are age ≥36, experience >10 years as a community pharmacist in Saudi Arabia, pharmacy manager, 5 workdays and >6 pharmacists. Table 1 includes mixed 6/7 schedules with 7 days. Methods describe SPSS 20 and univariable p < .1 screening. All five Table 3 factor tests meet that threshold, including staffing (p = .008), whose individual S2 comparisons are above .1. Condition on the displayed five factors without reconstructing the screening process. Assume independent observations, unweighted ordinary logistic maximum likelihood, intercept, categorical main effects and model-based log-Wald 95% limits. The paper does not specify the interval algorithm.

## Joint check

Require all 11 crude and all 11 adjusted ORs and their 44 confidence limits on one integer table. Test inclusive half-last-place bands (±.005, except ±.0005 for the staffing AOR 0.741), separately from max(half-unit, min(.02, .05 × target)). All differences are calculated minus printed.

### Direct crude arithmetic

The [full calculations](crude.csv) use the work-related Yes/No counts. For each comparison the cross-product ratio and the square root of the sum of reciprocal cells determine the OR and log-Wald SE. These are the five misses. The other six triples meet printed precision.

| S2 contrast | Printed OR (95% CI) | Refit OR (95% CI) | Differences, OR / lower / upper | Result |
|---|---|---|---|---|
| Age 31–35 | 2.29 (0.80–6.61) | 2.29167 (0.79453–6.60988) | +.00167 / −.00547 / −.00012 | Wider only |
| Experience 6–10 | 1.11 (0.31–4.05) | 1.11111 (0.30453–4.05397) | +.00111 / −.00547 / +.00397 | Wider only |
| 6 workdays | 4.39 (1.72–11.23) | 4.39286 (1.71758–11.23511) | +.00286 / −.00242 / +.00511 | Wider only |
| 7 workdays | 4.55 (1.51–13.71) | 4.55357 (1.51297–13.70481) | +.00357 / +.00297 / −.00519 | Wider only |
| Staffing 5–6 | 0.40 (0.11–1.46) | 0.39474 (0.10689–1.45775) | −.00526 / −.00311 / −.00225 | Wider only |

For staffing 5–6 versus >6 the OR is 10 × 6 / (8 × 19) = 0.39473684, below the printed band's lower boundary of 0.395. This excludes a printed joint fit independently of the CI convention, assuming ordinary direct rounding and the table's counts.

### Adjusted results and search limits

The [necessary interval checks](adjusted.csv) allow all eleven triples at both tolerances. These tests require log symmetry and a standard error at least as large as the crude SE for the same two levels. Category scores fix the fitted event totals. By concavity of p(1−p), information within each level cannot exceed the intercept-only information there, and estimating other terms cannot increase information for the contrast.

The [best saved miss](restarted.csv) is a synthetic table on the exact margins. It misses **21 of 33 adjusted components** at wider tolerance. Three examples follow. All eleven rows and differences are in the [independent R refit](refits.csv).

| Table 4 contrast | Published AOR (95% CI) | Refit on the same miss | Differences, AOR / lower / upper |
|---|---|---|---|
| Experience 6–10 | 1.12 (0.21–5.99) | 1.10203 (0.20634–5.88586) | −.01797 / −.00366 / −.10414 |
| 6 workdays | 5.78 (1.96–17.06) | 5.74201 (1.93001–17.08318) | −.03799 / −.02999 / +.02318 |
| 7 workdays | 8.38 (1.99–35.27) | 8.34862 (1.97665–35.26141) | −.03138 / −.01335 / −.00859 |

For experience 6–10 the lower limit uses the smaller wider band ±.0105. The largest normalized error is 5.207 wider bands on its upper limit. The minimum attainable discrepancy remains unknown.

## Non-uniqueness and evidence

| Quantity | Outer bounds | Attained values at wider tolerance | Evidence |
|---|---|---|---|
| Managers working five days among the 38 nonevents | 0–10 | Unresolved | Margins of 16 and 10 give the bounds. No joint witness was found. |

These searches used within-outcome swaps of one predictor, retaining the exact outcome-by-category counts in all 288 possible profiles. Local derivatives of the fitted log ORs and limits ranked proposals. Acceptance required actual logistic refits and final scoring used the largest absolute OR-scale discrepancy divided by its component band. The saved files are synthetic search results.

* [Initial searches](runs.csv) used NumPy seeds 1–20 and up to 395 steps per seed, including paired swaps. Seed 13 gave the [first best miss](closest.csv) at 7.755 bands.
* [Further local searches](refinement.csv) used seed 21 on that table and 23 new starts (22–44). They tried single, paired and triple swaps over five weighting stages, at most 225 refinement steps after initialization. A separate four-swap attempt used seed 901, up to 20 steps at each of four weighting stages. Neither improved on the first best table.
* [Diversified restarts](restarts.csv) used seeds 45–180 and at most 340 steps per start, varying the early weighting of the OR and limit errors. Seed 45 gave the recorded best miss. No run demonstrated compatibility or proved infeasibility.

### What can be matched without the adjusted limits?

A [separate diagnostic](points/plan.md) started from the best saved joint attempt, seed 313, and retained the exact counts, all crude triples and all 11 adjusted ORs at the wider tolerance. The [example allocation](points/example.csv) meets these requirements. Its largest adjusted OR discrepancy is 0.01925. **Sixteen of its 22 adjusted confidence limits fail**. For example, the upper limit for less than a year of experience is 39.744 versus 51.74. See [all refits and differences](points/refits.csv). This establishes that the adjusted point estimates can coexist. The joint interval question remains open.

Holding that pooled table fixed, an integer program varied the number of non-events who were managers working five days. The [11 saved non-event vectors](points/overlap.csv) attain every value from 0 through 10 under this narrower diagnostic. The columns after the overlap follow the example's profile order. Subtract each from pooled totals for event counts. R expands each allocation and rechecks every count, estimate and limit.

## Reproduction and limitations

From the repository root with Python 3, NumPy, SciPy and base R 4.5.2, run

```sh
python3 batch/check.py PMC11430934
cd studies/PMC11430934
python3 seek.py
python3 refine.py
python3 combine.py
python3 restart.py
python3 points/search_points.py
python3 points/range.py
Rscript --vanilla verify.R
```

The R verifier independently expands all crude counts, tests the interval inequalities and refits the saved misses. The joint wider check remains open. An actual pooled cross-tabulation of the five terms together with the outcome margins, or a verified integer construction, would permit a direct fit under the stated assumptions. A different model sample, interval method or rounding process would need its own check.
