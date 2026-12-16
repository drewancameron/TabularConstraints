# PMC11574394 · Exclusive breast feeding and four workplace factors

**Finding — incompatible at both tolerances on the published counts.** The expression-room cells give a crude OR of 2.192 versus 1.62. Even without the crude targets or confidence limits, the four adjusted ORs together require more fitted events than were observed. A separate change to two room cells permits a joint fit at the wider tolerance.

## Inputs and analysis population

See [PMC11574394.1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11574394/), [PDF pp. 2–4](https://pmc-oa-opendata.s3.amazonaws.com/PMC11574394.1/PMC11574394.1.pdf#page=4), [questionnaire §D](https://pmc-oa-opendata.s3.amazonaws.com/PMC11574394.1/bmjopen-14-11-s001.docx), [plan](analysis.md), [inputs](inputs.csv) and [margins](margins.csv). The [version](../../screening/round3/versions.csv) and [notice](../../screening/round3/notices.csv) checks found no later version or linked correction.

The study recruited 327 formally employed mothers attending three hospitals for nine-month vaccination. It excluded mothers with no maternity leave and those who stopped exclusive breast feeding (EBF) before two months. The event is EBF ≥6 months (126 events, 201 nonevents), the right-hand outcome column of Table 3. All four Table 4 comparisons use Yes against No. Table 3 covers every mother for all four. The questionnaire allows “Don’t know” for policy. How this became a binary result is unspecified. Use the reported binary counts.

Table 2 work sector is missing for two events and Table 3 family support for one event. Their missing sets may overlap in zero or one person. Both variables are outside the reported p < .2 screening set and the displayed model. The four workplace factors met the screen on the displayed p-values. All 327 are inferred to enter each Table 4 regression. No separate model N is given. For the stated SPSS 23 analysis assume independent, unweighted logistic maximum likelihood with an intercept, four main effects and model-based 95% log-Wald limits.

## Joint check

Require exact integers, all four crude and adjusted ORs and both limits. The printed bands are inclusive ±.005 and the wider rule max(.005, min(.02, .05 × target)) gives ±.02 for every component here. Differences below are calculated minus printed.

| Direct comparison | Published OR (95% CI) | Calculated OR (95% CI) | Differences, OR / lower / upper | Result |
|---|---|---|---|---|
| Policy | 2.53 (1.21–5.30) | 2.53091 (1.20782–5.30337) | +.00091 / −.00218 / +.00337 | Printed |
| Flexible schedule | 3.25 (1.57–6.73) | 3.25096 (1.57082–6.72813) | +.00096 / +.00082 / −.00187 | Printed |
| Breaks | 1.77 (0.98–3.17) | 1.76677 (0.98344–3.17404) | −.00323 / +.00344 / +.00404 | Printed |
| Room | 1.62 (0.91–2.89) | 2.19190 (1.25660–3.82337) | +.57190 / +.34660 / +.93337 | Neither |

[Crude calculations](crude.csv) use the four cells directly. Table 3 lists room Yes 34/29 and No 92/172 in event/nonevent order. Thus the OR is 34 × 172 / (29 × 92). The No row's printed 60.2% nonevents also differs from 172/264 = 65.15%. The counts are retained exactly.

### Adjusted score contradiction

The [individual adjusted intervals](adjusted.csv) pass simple row-wise tests. A joint score check is stronger. With a finite logistic maximum likelihood fit the mean fitted risk in the room Yes group must equal 34/63. All four adjusted ORs exceed 1 throughout their wider bands. Hence the all-Yes profile, even if unoccupied, must have fitted risk at least 34/63. Relative to that profile each No response reduces the linear predictor by at most the logarithm of the corresponding maximum OR. Since the logistic derivative is at most 1/4, the resulting decrease in probability is at most a quarter of that change. Averaging over all mothers and using the four No counts gives

```text
mean fitted risk ≥ 34/63 − [46 log(1.89) + 54 log(2.60) + 67 log(1.08)
                             + 264 log(1.44)] / (4 × 327)
                 = 0.40030767.
```

The intercept equation requires 126/327 = 0.38532110. No overlap among these predictors can satisfy both requirements. This independent obstruction uses only the four point estimates and applies even if the interval method differs.

## Conditional reconstruction and non-uniqueness

Holding the two outcome totals fixed, [all 25,000 positive room splits](conditional.py) give [four matches](splits.csv) to the room crude triple at wider tolerance, two at printed precision. With the published room nonevents fixed at 29 and 172 there is only **one** at either tolerance. It assigns 27 events to Yes and 99 to No. Its crude OR is 1.61755 (0.90607–2.88771). The following results drop the original two room event cells and the associated row percentages. They are conditional examples, with no claim that the study used these values.

| Adjusted comparison | Published OR (95% CI) | Conditional refit | Differences, OR / lower / upper | Result |
|---|---|---|---|---|
| Policy | 1.87 (0.86–4.06) | 1.86471 (0.85883–4.04869) | −.00529 / −.00117 / −.01131 | Wider only |
| Flexible schedule | 2.58 (1.15–5.78) | 2.58066 (1.14985–5.79193) | +.00066 / −.00015 / +.01193 | Wider only |
| Breaks | 1.06 (0.54–2.08) | 1.06562 (0.54890–2.06878) | +.00562 / +.00890 / −.01122 | Wider only |
| Room | 1.42 (0.78–2.59) | 1.42410 (0.78483–2.58409) | +.00410 / +.00483 / −.00591 | Wider only |

The [refit](refits.csv) uses [one integer allocation](closest.csv). All four crude triples meet printed precision and all 24 regression components meet the wider rule together. Conditional compatibility at printed precision remains unresolved.

| Conditional quantity | Outer bounds | Attained | Proof |
|---|---|---|---|
| Both policy and flexible schedule among 126 events | 106–116 | All 11 integers | [One integer table per count](range.csv) |

Both Yes margins are 116. Their intersection is at least 116 + 116 − 126 and at most 116. Keeping the same pooled profile counts, integer programming varied the case split while preserving all event margins. Every split has the same sufficient statistics and [refitted ORs and limits](refits.csv).

## Reproduction and limitations

From the repository root using Python 3, NumPy, SciPy and base R 4.5.2, run

```sh
python3 batch/check.py PMC11574394
cd studies/PMC11574394
python3 conditional.py
python3 extend.py
Rscript --vanilla verify.R
```

The [200 conditional searches](runs.csv) used NumPy seeds 1–200 and up to 140 within-outcome swap steps per seed, including paired moves. Nine met the wider rule. Seed 108 had the smallest largest error in wider-band units (0.5965, flexible schedule upper limit). R independently checked crude GLMs, interval conditions, the adjusted score contradiction, alternative room splits and all saved allocations. The original conclusion depends on the shared sample, coding and ordinary model. Different regression counts or a different room definition would require those actual inputs.
