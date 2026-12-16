# Tabular Constraints

**Can a single dataset reproduce a paper’s tables, its regression estimates and both ends of every reported confidence interval?** If many datasets fit, how much can they disagree about a quantity the paper did not report?

This repository contains a method for answering those questions from aggregate counts, reusable R code, paper-specific Python and C++ programs, and preliminary results from two rounds of screening. The current examples focus on binary logistic regression with categorical predictors.

[Method](PROCEDURE.md) · [R guide](R/README.md) · [Worked example](studies/akhtar_2025/README.md) · [Round 1](batch/README.md) · [Round 2](batch/round3/README.md) · [Reproduce the checks](#reproduce-the-checks)

## Preliminary results

We screened two sets of 100 open-access papers across epidemiology, nutrition, social science and psychology. We selected 33 papers with enough linked information to investigate adjusted models. Including two additional outcomes, the checks cover **35 models, 779 odds ratios and 1,558 confidence limits**.

| Screening round | Papers screened | Primary comparisons investigated | Joint fit found | At least one constraint conflicts | Still open |
| --- | ---: | ---: | ---: | ---: | ---: |
| [First](screening/calibration/README.md) | 100 | 20 | 2 | 17 | 1 |
| [Second](screening/round3/README.md) | 100 | 13 | 3 | 9 | 1 |

The last three columns count each paper once and use the wider numerical tolerance described below. The first open case depends on which predictors entered the final model. In the second, a search has yet to establish joint feasibility. The [pilot](screening/pilot/README.md) and original worked example are separate.

**These counts cannot estimate how often published analyses contain errors.** The [search](screening/README.md) favoured papers that reported enough numbers to check. A conflicting count, a small discrepancy in one confidence limit and a contradiction involving an entire regression all enter the same column. The findings concern the specified calculations. They do not establish how a discrepancy arose or imply anything about the authors’ intentions.

## How the check works

A typical table might say how many cases and controls smoked and how many had a particular BMI. It rarely says how many people had **both** characteristics. That overlap can affect an adjusted regression. We represent each possible combination of characteristics by integer counts of cases and controls.

1. **Reconcile the sample.** Record the reference categories, outcome direction, exclusions and missing values. If different models use different subsets, apply each selection rule to the same underlying table. Where the rule is unclear, examine alternatives separately.
2. **Check what the counts already determine.** A crude odds ratio (OR) for two categories follows directly from their four cells. An adjusted OR usually depends on the unknown overlaps. Some interval constructions also impose constraints that hold for any overlap.
3. **Find or exclude a common fit.** Enumerate small tables, derive bounds where possible, or search by exchanging labels within outcome groups. A valid reconstruction preserves every assigned integer count and matches every assigned estimate and both confidence limits simultaneously. We refit saved examples independently.
4. **Vary what remains unknown.** Seek the smallest and largest possible overlap or unreported contrast. A saved synthetic table demonstrates a possibility. A failed search leaves the question open. An exclusion requires an exhaustive check or a mathematical contradiction under explicit assumptions.

For **printed precision**, we allow half a unit in the last displayed place. The **wider check** uses the greater of that half-unit and `min(0.02, 0.05 × reported value)` for each positive OR or confidence limit. For example, 3.44 allows 3.42 to 3.46 in the wider check. Neither rule relaxes integer counts.

Most checks assume unweighted logistic regression with the displayed main effects, an intercept and model-based 95% Wald intervals on the log scale. The reports explain departures, including matched pairs and robust standard errors. Different analysis samples, omitted terms, weights or interval methods could change particular findings.

## Round 1 · What could explain the discrepancies?

### Post-stroke depression — can the regression recover two table entries?

The [published duration rows](https://pmc-oa-opendata.s3.amazonaws.com/PMC11616239.1/PMC11616239.1.pdf#page=7) sum to 420 people in a study of 394. We set aside all duration counts, retaining only the overall numbers with and without depression. Of 350,363,328 tables with positive cells, 31 reproduced the two crude ORs at printed precision. Requiring all four confidence limits left **one**.

| Time since stroke | With depression, printed | With depression, inferred | Without depression, unchanged |
| --- | ---: | ---: | ---: |
| Under 6 months | 26 | 26 | 56 |
| 6–12 months | 98 | **81** | 98 |
| Over 12 months | 71 | **62** | 71 |

That table also recovers the independently reported duration totals. With those two hypothetical substitutions, all 40 crude and adjusted ORs and their 80 limits can fit together at the wider tolerance. This makes the two cells useful candidates for verification against the original cross-tabulation. [Enumeration and assumptions](studies/PMC11616239/followup/README.md)

### Food advertising — when the estimates fit but the intervals do not

Two synthetic allocations reproduce all 18 adjusted ORs in [Table 5](https://www.mdpi.com/2072-6643/16/8/1215) to printed precision. For viewing advertisements one to three times per week versus no views, the reported OR is 2.58 with limits 2.19–4.73. One allocation gives 2.5765 with Wald limits 1.0805–6.1437.

The stronger evidence comes from a [bound on interval width](studies/PMC11054689/followup/README.md). Under either ordinary log-Wald or conventional profile-likelihood intervals, even the most favourable division of all 471 respondents between two groups would leave the lower limit too close to the reported estimate. The interval method and denominator used for this row would help resolve the discrepancy.

### Three other instructive cases

- **[Maternal dietary diversity](studies/PMC11153174/README.md).** Two income comparisons give crude ORs of 4.61 and 7.56 from the cells, against 1.61 and 2.56 printed. All four confidence limits round as reported. Separately, the stated requirement to participate in all three decisions permits at most 216 people in the high-autonomy group, compared with 361 reported. A different scoring rule could matter.
- **[Dietary non-adherence](studies/PMC11628244/followup/README.md).** Two tables disagree on BMI group sizes. Even freeing those sizes while retaining 260 events and 145 non-events leaves no split matching the three crude ORs and six Wald limits. Checking which BMI categories and records entered the regressions would be informative.
- **[Postpartum depression](studies/PMC11261082/followup/README.md).** A different depression threshold could plausibly explain the partner-support row in isolation. The age interval appears inconsistent with that same explanation. The analysis leaves open whether different rows used different samples.

[All 20 investigations](batch/README.md) · [Five follow-ups](batch/followup.md) · [Model-level checks](batch/checks.csv)

## Round 2 · What changes when the design is uncertain?

### Initial tuberculosis treatment — did the fit use the matched pairs?

The [study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10920864/) reports 50 matched pairs and three final predictors. The description of stepwise selection leaves the role of pair identity unclear. Under ordinary logistic regression, none of **2,966,964** full-sample allocations could reproduce the three adjusted ORs together. One liver-disease entry gives 26 cases as 53%. Allowing one missing value, with or without removing its matched control, did not resolve the problem.

For a model conditioned on pairs, a separate calculation suggests that the liver-disease interval would require more statistical information than any permissible pairing supplies. Both results depend on the specified terms. The exact model command and fitted sample size would distinguish other possibilities. [Enumeration and paired calculation](studies/PMC10920864/README.md)

### Malnutrition relapse — a possible column reversal

In [Table 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC10801196.1/PMC10801196.1.pdf#page=9), the wealth rows count 206 relapses, while the eight other factors each give 112. Holding the wealth group totals and 112 events fixed, only one split reproduces the four crude ORs and their limits. It interchanges the two outcome columns for wealth.

Under that hypothetical reading, all 102 regression values fit within the wider bands using the integer counts. A separate percentage discrepancy remains in the no-diarrhea row. [Conditional reconstruction](studies/PMC10801196/README.md)

### Other cases worth checking

- **[Orthostatic hypotension](studies/PMC11552219/README.md).** The four adjusted effects all point against their respective crude differences. A single reversal can occur after adjustment. Under the displayed coding, these four reversals together violate the logistic fitting equations, even across 44 scenarios for the unaccounted treatment entries. The reference categories and treatment counts warrant clarification.
- **[Workplace support and breastfeeding](studies/PMC11574394/README.md).** The expression-room cells imply a crude OR of 2.19 versus 1.62 reported. With the non-event counts fixed, the only event split matching the crude estimate and limits is 27 and 99 in place of 34 and 92. It also permits a joint fit to all 24 regression values at wider tolerance. Other changes would be possible if more cells were allowed to vary.
- **[Prenatal depression](studies/PMC11075266/README.md).** The gravidity and pregnancy-intention rows total 238 and 330 in a sample of 329. Three alternative count blocks permit 82 of 84 regression values to fit together after setting aside conflicting percentages and labels. The remaining two values are the first gravidity adjusted OR and the poor-support crude upper limit.
- **[Community pharmacist burnout](studies/PMC11430934/README.md).** One allocation matches all 11 adjusted ORs within the wider bands but misses 16 of 22 adjusted limits. Whether another allocation can match everything remains **unresolved**.

[All 13 investigations](batch/round3/README.md) · [Findings by outcome](batch/round3/findings.csv) · [Model-level checks](batch/round3/checks.csv)

## How much do compatible results tell us?

The same method can show exactly what is left unknown. Each range below includes a verified example for every integer between the endpoints under the study’s stated reconstruction assumptions.

| Unreported overlap | From the counts alone | Also matching the assigned regressions |
| --- | ---: | ---: |
| [Vaccinated among 308 cases who currently smoked](studies/akhtar_2025/README.md), worked example | 0–308 | 0–308 at printed precision |
| [Women among 98 food-insecure student anxiety cases](studies/PMC10820830/README.md), round 1 | 22–98 | 22–98 at wider tolerance |
| [Short residence and resource barriers among 34 socially isolated respondents](studies/PMC11518758/README.md), round 2 | 0–11 | 0–5 at wider tolerance |
| [Non-severe errors among 14 residents reporting severe errors](studies/PMC11524500/README.md), round 2 | 0–14 | 11–13 at wider tolerance |

In the resident example, each error item was observed for 288 of 296 respondents. The complete-case model also used 288, so the same eight people must have been missing all four items. With individual Huber–White standard errors and the assumed finite-sample correction, 2,003 different integer tables fit. Their frequencies carry no probability interpretation.

## Reproduce the checks

Run from the repository root. The worked example and R tests use base R.

```sh
Rscript --vanilla tests/run.R
Rscript --vanilla studies/akhtar_2025/check.R
```

The batch checks also use Python 3.10+, NumPy and SciPy. The five follow-ups and the optional full enumeration require a C++17 compiler. The following commands use the saved evidence offline. Some regenerate derived CSV files, so use a clean checkout when comparing results.

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r batch/requirements.txt
python3 tests/test_screening.py
python3 batch/reproduce.py
python3 batch/verify_followup.py
python3 batch/round3/reproduce.py --enumerate
```

Omit `--enumerate` to verify the saved second-round results without rebuilding the two special-design enumerations. Each study report explains how to repeat any stochastic searches. Numerical libraries can affect the path of a search.

## Evidence and scope

- [Screening](screening/README.md) records the queries and eligibility decisions. The second 100-paper sample lives in `screening/round3/` because an earlier pilot preceded the two full rounds.
- [The procedure](PROCEDURE.md), [reviewer instructions](AGENTS.md) and [report template](REPORT_TEMPLATE.md) describe the checks. AI agents assisted with screening, transcription, analysis and reporting. The verification scripts test numerical consistency with the recorded inputs. A transcription or interpretation can still need correction.
- [Study folders](studies/) contain source links, assumptions, counts, code and results. Most reconstructed tables are synthetic. Two grouped tables come from public supplements to [Ahmed et al.](studies/PMC11676556/README.md) and [Belay et al.](studies/PMC11104620/README.md). The repository omits downloaded papers and raw supplement files.
- [First-round sources](batch/sources.csv) and [second-round sources](batch/round3/sources.csv) identify the versions checked. Later corrections, fuller model descriptions or original output could change these preliminary assessments.
