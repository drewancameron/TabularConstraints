# Detailed checks of the second 100-paper sample · 16 December 2026

**Three of the 13 primary assignments have verified joint fits at the wider tolerance. Nine have a contradiction under the specified assumptions. One remains unresolved.** No primary assignment passes ordinary rounding on all linked outputs. A separate loneliness analysis in the social isolation paper also fails a necessary interval condition. Across all 14 models that gives three compatible, ten incompatible and one unresolved.

These are [the 13 joint assignments](../../screening/round3/README.md) selected before numerical testing. Each result concerns the named combination of tables, analysis population and regression specification. A transcription discrepancy can exclude a literal reconstruction even when the fitted results are reproducible with a single hypothetical change. The findings cannot establish what happened to the original records or estimate error rates in a field.

## Most informative cases for follow-up

| Study and report | What the published numbers imply | What the reconstruction adds |
| --- | --- | --- |
| [Initial TB treatment](../../studies/PMC10920864/README.md) | Table 1 has 50 matched pairs. One count of 26 is marked 53%. The fitting procedure is ambiguous. | None of 2,966,964 complete allocations matches even the three adjusted ORs under ordinary logistic regression. Removing one case or its whole pair also fails. Under pair-conditioned logistic regression, every pairing gives an information bound of at most 2.633 where the liver interval requires at least 2.80688. |
| [Orthostatic hypotension](../../studies/PMC11552219/README.md) | Two treatment rows each cover 239 of 240 respondents. The four adjusted effects all point against their respective raw differences. | All four directions together violate a necessary logistic score equation, even without the CIs. The contradiction survives all 44 tested ways to complete or exclude unaccounted treatment observations. Reversing the outcome alone cannot reconcile the crude results. |
| [Workplace support and breastfeeding](../../studies/PMC11574394/README.md) | The expression-room crude OR is 2.192 from the table versus 1.62 reported. A separate score bound excludes all four adjusted ORs jointly. | Keeping the two nonevent cells fixed, the only event split matching the crude OR and both limits is 27/99 in place of 34/92. This permits all 24 regression components at wider tolerance. It is a hypothetical reconstruction. |
| [Malnutrition relapse](../../studies/PMC10801196/README.md) | The wealth block counts 206 relapses. Each other block counts 112. | With the reported wealth totals and 112 events, exactly one split fits all four crude triples. It reverses the two outcome columns. That permits all 102 regression components at wider tolerance when using counts. A separate no-diarrhea percentage discrepancy remains. |
| [Prenatal depression](../../studies/PMC11075266/README.md) | In a sample of 329, gravidity cells sum to 238 and pregnancy-intention cells to 330. Prior depression totals conflict. Two interval checks fail independently of the counts. | Specific alternative splits for gravidity, intention and depression history permit 82 of 84 regression components together when setting aside contradictory percentages and freeing the poor-support crude upper limit and first gravidity adjusted OR. |

## Other conflicts

| Report | Wider-tolerance result |
| --- | --- |
| [Underweight and TB](../../studies/PMC11368320/README.md) | The morbidity rows imply 52 underweight people against 41 elsewhere. Even changing labels and varying all splits with 41 cases does not recover the socioeconomic crude OR and both Wald limits. |
| [Heart failure self-care](../../studies/PMC10805850/README.md) | The fewer-than-five-medications group has 26 in Table 2 and 226 in Table 4. Only 226 gives the printed 65.9% of 343. Using Table 4 permits all 72 regression components. |
| [Functional disability](../../studies/PMC11499910/README.md) | The adjusted divorce OR of 1.32 cannot centre a log-Wald interval of 0.66–3.08. The other 59 components fit when its upper limit is free. Two examples give upper limits 2.490 and 2.529. |
| [Delayed healthcare seeking](../../studies/PMC11260697/README.md) | The education crude upper limit is 2.47024 from the counts versus 2.40 reported. Even arbitrary deletions of those cells cannot bring it within 0.02. The remaining 59 components fit together. |

## What the compatible allocations determine

All three primary matches below retain the exact assigned table counts and meet every assigned estimate and confidence limit simultaneously at wider precision. The unreported overlaps describe synthetic possibilities conditional on the specifications.

| Report | Evidence | Range of the selected overlap |
| --- | --- | --- |
| [Resident physician burnout](../../studies/PMC11524500/README.md) | Complete-case S1 Model 4. The eight incomplete respondents must be the same across all four items. Enumeration with individual Huber–White variance yields 2,003 distinct integer tables. | Of 14 reporting severe errors, exactly 11–13 can also have reported non-severe errors. Only eight pairs of counts across burnout groups work. |
| [Rural social isolation](../../studies/PMC11518758/README.md) | Exactly 158 tables fit the isolation model, all with the same pooled predictor counts. | Exactly five of 82 respondents have both short residence and resource barriers. Any number from zero through five of these can be among the 34 isolated respondents. |
| [Older adults' dietary practices](../../studies/PMC11349100/README.md) | Two distinct pooled tables and their verified reallocations reproduce all 72 regression components. | Among 230 with adequate dietary practice every integer from 52 to 99 is attainable for having both credit access and food security. The regression leaves the full marginal range open. |

The **secondary loneliness model** in the [social isolation paper](../../studies/PMC11518758/README.md) reports an adjusted boredom OR of 4.06 and limits 1.63–12.11. Even with the wider bands the smallest log-Wald centre is 4.4119, above the maximum allowed OR of 4.08. Count the paper once in the primary assignments.

## Unresolved

[Community pharmacists](../../studies/PMC11430934/README.md) have 11 crude triples compatible at wider tolerance and all adjusted rows pass the individual necessary conditions. One integer table matches every adjusted OR but misses 16 of the 22 adjusted confidence limits. The best search explicitly targeting the whole model still misses the allowed bands. Neither search proves infeasibility.

## Evidence and replay

- [Findings by outcome](findings.csv) record the reviewed classifications. [Calculated checks](checks.csv) cover **108 crude ORs, 115 adjusted ORs and 446 confidence limits**. At wider precision 16 crude triples and four adjusted triples fail individual checks. At printed precision the counts are 40 and nine. Those counts omit conflicts that require linked totals, common score equations or a joint fit.
- The [method](../../PROCEDURE.md) fixes all relevant counts and varies integer allocations. For a published OR or endpoint x with printed half-unit h, use h for ordinary rounding and max(h, min(0.02, 0.05x)) for the wider comparison. Keep duplicate percentages, sample restrictions and proposed changes explicit. Check the papers' interval methods. Unless specified otherwise, these investigations assume unweighted logistic main effects, an intercept and ordinary 95% log-Wald intervals conditional on the displayed final terms. The paired and sandwich analyses have separate assumptions.
- Three agents investigated 11 papers. The lead investigator handled the paired and sandwich studies, added the pharmacist point-estimate sensitivity and ran the batch checks. [Source hashes](sources.csv), [version listings](../../screening/round3/versions.csv), [PubMed notices](../../screening/round3/notices.csv) and [attachments](../../screening/round3/supplements.csv) document the material checked. No linked corrections were identified for these 13 in those records. Each study folder contains its plan, transcriptions, calculations, scripts and verification instructions.

Run from the project root with Python 3, [NumPy and SciPy](../requirements.txt) and base R.

```sh
python3 batch/round3/reproduce.py
```

The replay checks cached source hashes when present, recomputes direct contrasts, independently tests adjusted interval conditions by linear programming, refits the crude models in R and executes all 13 study verifiers. It uses the saved allocations for stochastic searches. To regenerate and compare both the TB and resident-burnout enumerations in temporary folders, add `--enumerate` with a C++17 compiler installed. See individual reports to repeat other searches. Keep the original examples when trying different seeds or libraries.

The optional [source check](sources.py) uses the screening XML and downloads uncached PDFs and Crossref metadata. Run `python3 screening/next_batch.py --retrieve` to restore screening XML if needed, then `python3 batch/round3/sources.py` with pdftotext installed. Cached responses preserve the version reviewed. A fresh update check needs fresh metadata and reconciliation of any changed sources.
