# PMC11075266 · Prenatal depression, Tables 1–3

**Finding — incompatible at both tolerances.** Table 3 gravidity counts total 238 and pregnancy intention counts total 330 in a sample of 329. The depression-history rows have different totals from Table 2. Even allowing changes to those counts, a crude social-support interval and an adjusted gravidity interval each preclude a full log-Wald reconstruction.

## Inputs and analysis population

[PMC11075266.1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11075266/) and the [PDF pp. 3–6](https://pmc-oa-opendata.s3.amazonaws.com/PMC11075266.1/PMC11075266.1.pdf#page=6) supply the measurements and analysis, descriptive Tables 1–2 and Table 3 regression results. The [version](../../screening/round3/versions.csv) and [notice](../../screening/round3/notices.csv) checks found no later version or linked correction. The [analysis plan](analysis.md), [literal Table 3 cells and targets](inputs.csv) and [linked Table 1–2 counts](linked.csv) retain all eleven predictors.

The paper reports 329 of 330 eligible participants, recruited systematically at five antenatal facilities. The event is EPDS ≥13. The reported 33.1% prevalence and the consistent rows imply 109 events and 220 nonevents. Completeness was checked before data entry. No model-specific N, exclusions or missing-data rule are given. Comparisons use Table 3 references, including No for previous depression. That adjusted reference is inferred from the blank cell, explicit crude reference and results text.

The SPSS 24 analysis used a p < .25 candidate screen and backward likelihood-ratio selection. The precise step underlying every displayed AOR is unspecified. For a joint check assume one full-sample, unweighted independent main-effects logistic fit with intercept, ordinary maximum likelihood and model-based 95% log-Wald limits. The table and crude contradictions do not depend on which backward step was printed. Codes retain Table 3's “2–34” for gravidity and the parental-violence row label. The middle gravidity row is aligned with Table 2's 2–4 only conditionally.

## Joint check

All regression targets have two decimal places. Test all 14 crude and 14 adjusted ORs and their 56 limits at inclusive ±.005 and separately max(.005, min(.02, .05 × target)). Counts are exact. See the [group totals](margins.csv) and [complete comparison of counts and row percentages](counts.csv).

* Gravidity 1, middle and ≥5 have 44, 148 and 46 people in Table 3. Table 2 gives 44, 148 and 137. Table 3 has all 109 events but only 129 nonevents. If 91 nonevents were omitted, the displayed ≥5 row would still disagree with its percentages and Table 2. No omission rule is stated.
* Intended pregnancies sum to 202 (52/150) compared with 201 in Table 2. The 128 unintended pregnancies therefore bring the Table 3 total to 330 with 110 events. Missingness cannot create the extra observation.
* Table 3 previous depression Yes/No totals are 178/151. Table 2 reports 221/108. The Results text on p. 4 says 32.8% had a history, implying 108 Yes. Neither direction of Table 2's labels gives the displayed Table 3 totals.
* The other eight predictors reconcile by count. Some linked percentages cannot be ordinary rounding even on the stated denominators, including low-income cases (80/178), substance nonusers without depression (194/278) and moderate-support cases (27/135). The comparison file enumerates compatible integer cases per linked denominator without changing the cells.

### Direct arithmetic and interval checks

These five of fourteen [crude triples](crude.csv) fail both bands. The other nine pass with inclusive rounding, including the moderate-support OR of 1.175 exactly on a boundary for 1.17. The convention for that tie cannot affect the conclusion. Differences are calculated minus published.

| Crude comparison | Published OR (95% CI) | Literal cell calculation | Differences, OR / lower / upper |
|---|---|---|---|
| Gravidity 1 vs ≥5 | 1.05 (0.49–2.26) | 0.10417 (0.03969–0.27339) | −.94583 / −.45031 / −1.98661 |
| Middle vs ≥5 | 1.97 (1.19–3.25) | 0.19476 (0.08988–0.42203) | −1.77524 / −1.10012 / −2.82797 |
| Unintended vs intended | 2.44 (1.52–3.90) | 2.39011 (1.49431–3.82292) | −.04989 / −.02569 / −.07708 |
| Prior depression Yes vs No | 5.69 (3.43–9.42) | 3.43420 (2.08052–5.66865) | −2.25580 / −1.34948 / −3.75135 |
| Poor vs strong support | 5.21 (2.43–11.43) | 5.20615 (2.43357–11.13756) | −.00385 / +.00357 / −.29244 |

The [adjusted checks](adjusted.csv) test necessary interval conditions on each triple. Two fail both bands.

1. Gravidity 1 vs ≥5 is 1.67 (0.41–3.31). Under log-Wald inference, the OR must be the geometric mean of the limits. Even the maximum permitted mean at wider tolerance, √(0.43 × 3.33) = 1.19662, is below 1.65. This requires no cell counts or assumptions about the other terms.
2. The middle comparison is 1.69 (0.84–3.40). At wider tolerance the largest log-scale SE permitted by the endpoints is log(3.42/0.82)/(2 × 1.959964) = 0.36432. The literal cells require at least √(1/61 + 1/87 + 1/36 + 1/10) = 0.39454. Within each level the logistic score fixes total fitted events. Concavity of p(1−p) therefore bounds information above by the constant-risk information there. Estimating other terms can only reduce the information for the contrast. This second obstruction is specific to those cells.

The crude poor-support interval independently fails log symmetry even if the counts change. Its smallest wider-band geometric mean is √(2.41 × 11.41) = 5.24386, exceeding the allowed 5.23. Passing the other adjusted row checks would not establish a joint fit.

## Conditional integer evidence

For each problem block, hold the linked descriptive totals and 109 events fixed and enumerate every nonnegative integer event split. Zero cells cannot give the finite crude triples by ordinary maximum likelihood. Test all comparisons within a block together. The [enumeration counts](splits.csv) and [attaining splits](matches.csv) use Table 3 level order.

| Linked totals used | Splits (finite) | Matches at printed / wider | Only attaining event and nonevent vectors |
|---|---|---|---|
| Gravidity 44/148/137 | 3,960 (3,698) | 1 / 1 | 12/61/36 and 32/87/101 |
| Intention 128/201 | 110 (108) | 1 / 1 | 58/51 and 70/150 |
| Prior depression 221/108 | 109 (107) | 0 / 0 | None |
| Prior depression 108/221 per prose | 109 (107) | 1 / 1 | 64/45 and 44/176 |
| Support 137/135/57 | 4,727 (4,452) | 0 / 0 | None |

The first two hypothetical changes replace ≥5 gravidity nonevents 10 with 101 and intended events 52 with 51. Both also recover the corresponding printed row percentages. The prior-history split conditional on the prose yields 5.68889 (3.43499–9.42170) and requires replacing both Table 3 rows. These are conditional arithmetic results only. No full-table overlap has a feasible range under the original constraints.

### How much of the regression output can coexist?

A separate sensitivity uses all three unique alternative splits above, takes the middle gravidity category as 2–4 and retains the other eight count blocks. It sets aside the superseded cells, the Table 2 prior-history labels and the conflicting printed percentages. It withholds exactly two regression targets, the upper crude limit for poor support and the adjusted point estimate for gravidity 1. Both adjusted gravidity limits remain required. All eleven predictors stay in the same fit.

**All 82 retained components can hold together at wider tolerance.** The 41 retained crude components also meet inclusive printed precision. Printed compatibility of the entire reduced set is unresolved. The [initial successful allocation](focused_best.csv), [its R refit](conditional_refits.csv) and [two endpoint refits](endpoint_refits.csv) retain the original targets in the output so the two omitted discrepancies remain visible. In every case the poor-support crude upper limit implied by the cells is 11.13756 versus 11.43.

| Overlap among 109 events | Adjusted gravidity 1 vs ≥5, published | Conditional refit | Differences, OR / lower / upper | Largest retained error in wider units |
|---|---|---|---|---|
| 13 | 1.67 (0.41–3.31) | 1.18520 (0.42457–3.30853) | −.48480 / +.01457 / −.00147 | 0.72841 |
| 58 | 1.67 (0.41–3.31) | 1.17415 (0.41702–3.30594) | −.49585 / +.00702 / −.00406 | 0.97724 |

The unreported overlap is the number of participants with both unintended pregnancy and previous depression among events. The hypothetical margins give 58 and 64 out of 109, bounding their intersection by 13 and 58. **Every integer from 13 to 58 is attained.** The [low-end allocation](extreme_13.csv) admits [splits covering 13–47](overlaps_extreme_13.csv). The [high-end allocation](polished.csv) admits [splits covering 23–58](overlaps_polished.csv). The first successful pool also admits [16–50](overlaps.csv). Each row lists the case counts in the order of its pooled file. Subtract these from pooled profile totals to obtain nonevents. Changing that split leaves the logistic sufficient statistics fixed. R also refits every split on expanded records. No claim is made about how many allocations map to each value or which value was observed.

## Reproduction and limitations

From the repository root with Python 3.10+, NumPy, SciPy and base R 4.5.2, run the direct checks and independently verify the saved examples with

```sh
python3 batch/check.py PMC11075266
cd studies/PMC11075266
python3 reconcile.py
Rscript --vanilla verify.R
```

R independently refits the crude rows, checks interval feasibility by intersecting the inequalities for log OR and half-width, and repeats the split enumeration. The original exclusion uses deterministic checks. The following additional commands in the study directory reproduce the narrower searches and integer reallocations.

```sh
python3 conditional.py
python3 focus.py
python3 extremes.py
python3 large.py
python3 narrow.py
python3 polish.py
python3 range_overlap.py
python3 range_overlap.py extreme_13
python3 range_overlap.py polished
Rscript --vanilla verify.R
```

Searches exchanged predictor levels within outcome groups, also moving pairs of exchanges together. Derivatives ranked proposals before full refits. The withheld gravidity point used a negligible search weight with the geometric mean of its limits as a guide. A common acceptance check retained the original bands for all 82 required components. Some early stages targeted narrower intervals to guide the search. The following logs give seeds and errors.

* [Seeds 201–220](conditional_runs.csv) used at most 370 steps per start. The [best miss](conditional_best.csv) still missed five components at wider tolerance (largest discrepancy 1.319 times its band). [Seeds 221–222](focused_runs.csv) used up to 440 steps, with an early preference for narrower limits. Seed 222 succeeded.
* [Fixed-pair searches](extremes.csv) exchanged intention and prior depression as one four-level label, keeping both predictors separate in the model. Seed 301 reached the lower bound. Even seeds 302–346 tried 58 with zero to three overlapping nonevents, using up to 440 steps each. Seed 326 gave the [smallest miss](upper_miss.csv) in this series. [Seed 601](polished_runs.csv) refined it in at most 480 further steps, giving the upper endpoint.
* [Additional searches](large_runs.csv) targeted 53–57 with zero overlapping nonevents, skipping previously attained targets (45 starts in seeds 401–450, at most 440 steps each). Seed 425 attained 53. [Seeds 501–530](narrow_runs.csv) used at most 536 steps per start with greater early emphasis on the intention limits. Seed 530 independently attained 58. Integer programming then varied the case split on three passing pooled tables, holding their margins fixed. Coverage follows from the saved examples and the outer bounds.

These changes are conditional examples only. Reassessment of the original display would need reconciled counts and labels, the source estimates and limits for the asymmetric intervals, and the actual step and sample behind each reported regression.
