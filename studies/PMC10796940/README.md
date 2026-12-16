# PMC10796940 · Depression among ART clinic participants in Adama

**A single crude point estimate prevents a simultaneous match at the wider tolerance.** For the middle recent-CD4 category versus the highest, the Table 5 counts imply 1.072589 instead of 1.10. Both confidence limits agree at printed precision. Two distinct allocations reproduce all ten adjusted estimates and twenty adjusted limits at the wider tolerance with every linked integer count fixed.

## Inputs and population

The [article PDF, pages 4–6 and 8](https://pmc-oa-opendata.s3.amazonaws.com/PMC10796940.1/PMC10796940.1.pdf#page=8) and [XML](https://pmc.ncbi.nlm.nih.gov/articles/PMC10796940/#Tab5) agree on the recent-CD4 cells. Table 5 gives 220 cases (PHQ-9 ≥5) and 200 noncases. The authors state incomplete questionnaires were rejected. All seven [outcome margins](margins.csv) agree and [all corresponding Table 1–4 counts](linked.csv) are accounted for. No additional model exclusions were identified.

The [analysis plan](analysis.md) and [inputs](inputs.csv) retain all seven factors. Assume ordinary unweighted logistic regression with 95% log-Wald intervals. Apply ±0.005 for printing, and max(0.005, min(0.02, 0.05 × x)) for each reported number x for sensitivity. The branch based on integer cells does not require duplicate percentages to agree. For example, the Table 4 count 194 of 420 rounds to 46.2% at one decimal whereas the printed percentage is 46.1%. That discrepancy remains if every percentage must also match literally.

## Literal check

| Table 5 recent CD4, 200–499 vs ≥500 | OR | Lower | Upper |
| --- | ---: | ---: | ---: |
| Printed crude | 1.10 | 0.70 | 1.63 |
| From 90/104 versus 71/88 | 1.072589 | 0.703923 | 1.634339 |
| Calculated minus reported | −0.027411 | +0.003923 | +0.004339 |

Five of the ten [crude triples](crude.csv) fail ordinary rounding. Only the point shown above still fails the wider ±0.02 band for this row. The ratio (90 × 88) / (104 × 71) is fixed, so changes to correlations cannot remove its gap. [Enumerating](cd4.py) the coarser problem using only 67, 194 and 159 participants per level with 220 total cases gives 10,508 splits. Of these, 420 have a zero cell, precluding finite ordinary estimates for all contrasts. Among the remainder the printed counts [uniquely minimize](cd4.csv) the maximum absolute discrepancy over both CD4 crude triples. Even relaxing which participants have the outcome within each CD4 level cannot bring that maximum down to 0.02.

## Adjusted model and sensitivity

All [adjusted triples](adjusted.csv) pass individual necessary checks. For the narrower question of whether the counts and adjusted output can coexist, [seed 4](candidate_4.csv) and [seed 5](candidate_5.csv) both pass the wider bands. [Independent R refits](refits.csv) give every adjusted deviation. For instance, Table 5 gives 1.03 (0.62–1.71) for the same adjusted CD4 contrast. Seed 4 produces 1.02449 (0.60728–1.72833), with differences −0.00551, −0.01272 and +0.01833. Neither witness matches the full adjusted column at printed precision. Existence at that precision remains unresolved.

Holding every other tolerance at the wider setting, the minimum required allowance on the single crude estimate 1.10 is exactly **1.10 − (90 × 88) / (104 × 71) ≈ 0.027411**. The four cells give the lower bound and either witness attains it. This is a post hoc sensitivity threshold. The original wider criterion still fails. The result alone cannot distinguish a display issue from a different regression subset or estimator.

## Non-uniqueness of the narrower fit

For each witness we fixed the pooled predictor profiles and redistributed events while preserving every covariate-by-outcome count. This preserves the logistic sufficient statistics, hence the coefficients and model-based intervals. [Integer reassignments](intersections.csv) give the case counts in the corresponding candidate file's row order. Controls are the remainders.

| Employed and on ART ≤24 months | Outer bounds | Verified values | Coverage |
| --- | ---: | ---: | --- |
| Among 200 noncases | 0–12 | 0–12 | Every integer, globally sharp under the narrower fit |
| Among 220 cases | 0–64 | 21–41 | Every integer in the interval, global endpoints unresolved |

Seed 4 has 41 people in the intersection, giving 29–41 cases across its reassignments. Seed 5 has 33, giving 21–33 cases. The ranges for cases and noncases are linked. These are synthetic examples only.

## Reproduction

From the project root, run the following offline. [Verification](verify.R) confirms all seven margins, the crude threshold, and every adjusted result by expanding the saved integer tables to individual rows and refitting in base R, including all 26 reassignments.

```sh
python3 batch/check.py PMC10796940
(cd studies/PMC10796940 && python3 cd4.py && Rscript --vanilla verify.R)
```

The optional [search](search.py) used six starts with NumPy seeds 1–6 and four phases of at most 80 iterations each. Within-outcome swaps are ranked by analytic derivatives of the fitted log estimates and limits. Later phases consider paired swaps. Improvements are checked by refitting. The [search log](search_log.csv) reports the final maximum error divided by its allowed wider tolerance. The [range code](ranges.py) uses SciPy integer optimization. Use a working copy to repeat the search because floating-point differences can change which witnesses are saved. The saved examples are sufficient for exact count checks and independent refitting.

```sh
cd studies/PMC10796940
python3 search.py
python3 ranges.py
Rscript --vanilla verify.R
```
