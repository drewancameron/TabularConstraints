# PMC10805850 · Poor self-care in heart failure, Tables 1–4

**Finding — The linked counts are incompatible as printed.** For fewer than five medications, Table 2 reports 26 participants and Table 4 gives 158 + 68 = 226. Using Table 4's counts, one integer allocation reproduces **all 72 regression components** within the wider tolerance. Three crude components rule out ordinary rounding even in that narrower analysis.

## Inputs and analysis population

The [archived article](https://pmc.ncbi.nlm.nih.gov/articles/PMC10805850/#Tab4) and [publisher PDF, version 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC10805850.1/PMC10805850.1.pdf#page=6) agree on the cells. The [plan](analysis.md) records the sources and criteria before fitting. The [version](../../screening/round3/versions.csv) and [notice](../../screening/round3/notices.csv) records list one PMC version and no relevant notice.

Methods pp. 2–3 specify simple random recruitment, exclusion of incomplete records before inclusion and 343 final participants from 385 approached. The event is a standardised EHFScBS-9 score below 70. Table 3 p. 5 gives 253 poor and 90 good. Table 4 p. 6 uses No then Yes for poor self-care. The [transcription](inputs.csv) puts the event first. Each [factor](margins.csv) includes all 343, with no room for additional missing predictor values on these counts. No distinct fit N, imputation or subsequent deletion is reported.

SPSS 24 logistic regression used a bivariable p < 0.25 screen. The eight displayed factors account for the 12 df reported on p. 4. Assume an intercept and exactly those 12 indicator coefficients, independent unweighted maximum likelihood and model-based 95% log-Wald limits. Reference categories are male, urban, college or above, no traditional medication, no alcohol, no admission in the previous year, NYHA I and fewer than five medications. The education intervals in the text on p. 4 differ from the assigned table. All targets come from Table 4.

## Joint check

Treat exact counts as binding. Table 1 p. 4 and Table 2 p. 5 agree with the Table 4 category totals apart from the medication count. The Table 2 entry “26 (65.9)” and the other level 117 leave 200 unaccounted for. Among 343, **226 is the only integer rounding to 65.9%**. It also equals 343 − 117. The conditional fit uses 226 and 117 as in Table 4. A correction would require confirmation.

For every OR and endpoint x, the printed half-width is h, half the final displayed unit. The separate wider half-width is max(h, min(0.02, 0.05x)). Differences below are calculated minus published. [Direct crude calculations](crude.csv), [adjusted necessary conditions](adjusted.csv) and [independent R refits](refits.csv) cover every target.

| Table 4 contrast | Published OR (95% CI) | Calculated OR (95% CI) | Differences, OR / lower / upper | Result |
| --- | --- | --- | --- | --- |
| Rural, crude | 7.88 (3.5–17.73) | 7.87876 (3.50003–17.73553) | −0.00124 / +0.00003 / +0.00553 | Upper misses printed ±0.005 |
| Illiterate, crude | 3.09 (1.52–6.31) | 3.09091 (1.51470–6.30733) | +0.00091 / −0.00530 / −0.00267 | Lower misses printed ±0.005 |
| ≥5 medications, crude | 1.85 (1.08–3.20) | 1.85846 (1.07877–3.20167) | +0.00846 / −0.00123 / +0.00167 | OR misses printed ±0.005 |
| Rural, adjusted | 5.76 (2.47–13.43) | 5.74176 (2.45137–13.44870) | −0.01824 / −0.01863 / +0.01870 | Wider |
| Alcohol, adjusted | 1.06 (0.50–2.21) | 1.07160 (0.51993–2.20864) | +0.01160 / +0.01993 / −0.00136 | Wider |

All crude triples and all twelve adjusted triples fit the wider bands together in [fit_113.csv](fit_113.csv). The largest adjusted absolute discrepancy is 0.019926 at the alcohol lower limit. Adjusted-only feasibility at printing remains unresolved.

### Outcome items

The [Table 3 item counts](items.csv) need a separate condition. The fatigue row already totals 343 before its blank fifth cell, forcing zero on a complete reading. The prescribed-medication item has 118 + 80 + 48 + 4 + 0 = 250, leaving 93 responses unaccounted for. Its “80 (36.6)” cannot be a complete-sample count and percentage. The report does not specify the treatment of such a residual. Complete-item deletion of 93 people would not give 343 scores.

As a sensitivity check, treat the 250 as observed, the other 93 as unknown and the redundant percentage as unreliable. Assume a linear reversal of the 9–45 scale, 100 × (45 − sum)/36, so that a raw sum ≥20 denotes poor self-care. [Eight-item profiles](item_profiles.csv) use all the other reported item counts. Their sums are at most 14 for the 90 good and at least 23 for the 253 poor, so **every** remaining item value 1–5 preserves the label. Append the observed 250 scores and any 93 fills in any order, then join the item and regression profiles within outcome. This proves extendibility under that scenario without choosing an overlap of missing items with any predictor. It does not establish whether the residual represents missing answers or a display error.

## Non-uniqueness and evidence

| Conditional count | Outer bounds | Attained integers | Evidence |
| --- | --- | --- | --- |
| Rural and traditional medication use among the 90 with good self-care | max(0, 7 + 10 − 90) to min(7, 10) | **0–7, every integer** | [Range](range.csv) and [allocations](reallocations.csv) |

Each row of the allocation file gives case counts in the named profile file's row order. Subtract them from the profile totals for controls. Holding the totals and all design-column event counts fixed leaves the logistic likelihood and information unchanged. Base R verified every margin and refit every allocation. These are conditional synthetic possibilities.

## Reproduction and limitations

From this directory, Python 3 with NumPy and SciPy and base R suffice.

```sh
python3 ../../batch/check.py PMC10805850
Rscript --vanilla verify.R
```

To regenerate the search in a working copy, use the following commands. [Within-outcome swaps](../../batch/search.py) tried seeds 111–120, up to 140 iterations each, with single and paired exchanges. Seed 113 produced the saved fit. [Integer reassignment and item construction](reallocate.py) require no further random starts.

```sh
python3 ../../batch/search.py PMC10805850 --seed 113 --starts 1 --hits 1
python3 reallocate.py
Rscript --vanilla verify.R
```

The linked-count contradiction is independent of interval assumptions. The narrower calculation relies on the Table 4 coding, interval convention and medication total. Resolving the complete article requires the intended Table 2 cell and clarification of the Table 3 medication item and scoring.
