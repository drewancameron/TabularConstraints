# PMC11616239 · Post-stroke depression in Bahir Dar

**Further investigation.** The [follow-up enumeration](followup/README.md) recovers the same candidate split at printed precision even without the Table 3 duration totals. The [expanded reconstruction](endpoints/README.md) establishes all 240 joint overlap pairs under the alternative at wider tolerance.

**Table 4 cannot describe 394 patients as printed.** The stroke-duration cells describe 420. In a separate reconstruction, exactly one integer split of the Table 3 duration totals matches both crude duration estimates and all four confidence limits. It changes two Yes cells. With those hypothetical substitutions, two independently verified allocations reproduce all 20 crude and 20 adjusted contrasts with their 80 endpoints within the wider bands.

## Literal inputs and population

The [PDF, pages 4–5 and 7](https://pmc-oa-opendata.s3.amazonaws.com/PMC11616239.1/PMC11616239.1.pdf#page=7) and [XML](https://pmc.ncbi.nlm.nih.gov/articles/PMC11616239/#Tab4) show the same cells. The [analysis plan](analysis.md) sets the assumptions and bands. Results give 169 cases among 394 patients. Incomplete charts were excluded before analysis. No distinct fit denominator is stated. Eight of nine [predictor blocks](inputs.csv) agree on [169 cases and 225 noncases](margins.csv), but the duration rows sum to 195 and 225. Missing observations cannot explain an excess of 26 patients in exhaustive categories.

| Duration | Table 3 total | Table 4 Yes | Table 4 No | Printed cell sum | Inferred Yes under the alternative |
| --- | ---: | ---: | ---: | ---: | ---: |
| <6 months | 82 | 26 | 56 | 82 | 26 |
| 6–12 months | 179 | 98 | 98 | 196 | 81 |
| >12 months | 133 | 71 | 71 | 142 | 62 |

[Linked counts](linked.csv) are otherwise consistent. Both crude duration contrasts miss every component at both bands. The other 18 [crude triples](crude.csv) agree at ±0.0005. All 20 [adjusted triples](adjusted.csv) pass the individual necessary checks, which alone cannot establish a fit.

| Crude comparison vs >12 months | Published OR (95% CI) | From literal cells | Calculated minus reported, OR and limits |
| --- | --- | --- | --- |
| <6 months | 0.532 (0.299–0.946) | 0.46429 (0.26264–0.82073) | −0.06771, −0.03636, −0.12527 |
| 6–12 months | 0.947 (0.603–1.485) | 1.00000 (0.64922–1.54031) | +0.05300, +0.04622, +0.05531 |

## Conditional reconstruction

[Enumeration](duration.py) temporarily releases all six duration cells, keeping the Table 3 level totals and the 169 cases. Of 10,041 integer splits, 384 have a zero cell and cannot yield finite ordinary logistic estimates for all levels. Exactly [one split](duration.csv) matches both crude ORs and all four limits, even allowing the wider band. It also matches at printed precision. It preserves every No count and replaces 98 and 71 in the Yes column with **81 and 62**. These are derived candidates. The tables do not establish which entries the authors intended.

Using this split, the two synthetic tables [seed 3](conditional_3.csv) and [seed 6](conditional_6.csv) maintain every other relevant integer count. Independent R fits confirm that all [crude triples](conditional_crude.csv) round as printed and every [adjusted estimate and limit](refits.csv) passes the prescribed wider tolerance. The half-width for each number x is max(0.0005, min(0.02, 0.05 × x)). For example, the adjusted 6–12 month OR is 1.270 (0.726–2.221). Seed 3 gives 1.27184 (0.72700–2.22502), with differences +0.00184, +0.00100 and +0.00402. Neither table reproduces every adjusted number at ±0.0005. Existence at printed precision for this alternative remains unresolved.

The count-based branch uses integer cells as primary when a percentage duplicates a count. It does not match every descriptive percentage. For example, Table 2 age 45–60 shows 130 of 394 as 33.3%, while those counts give 33.0% at one place. Requiring that percentage to round literally would leave this additional conflict.

## Non-uniqueness of the alternative

The exploratory quantity is unemployment together with prior depression. For each synthetic table, hold the pooled counts at every predictor profile fixed. Vary which members of each profile are cases while preserving all nine case margins. This preserves the logistic sufficient statistics and information and hence every fitted value reported here. [Integer reassignments](intersections.csv) give the cases in each corresponding file's row order. The remaining members are controls.

| Group | Outer bounds from the margins | Verified values across the two tables | Coverage |
| --- | ---: | ---: | --- |
| 225 noncases | 0–9 | 0–9 | Every integer, globally sharp for the conditional fit |
| 169 cases | 0–23 | 6–22 | Every integer in that interval from the first two allocations. [Extended to 0–23](endpoints/README.md) |

The pooled intersection is 15 in seed 3 and 22 in seed 6. The case ranges conditional on those tables are therefore 6–15 and 13–22 respectively. At a fixed pooled count the two outcome groups must sum to that count. The [expanded search](endpoints/README.md) allows all pooled counts and attains all 240 pairs.

## Reproduction

Run from the project root. [Independent verification](verify.R) expands each saved integer allocation to individual rows, refits with base R, recomputes the model-based information and verifies all 20 reassignments.

```sh
python3 batch/check.py PMC11616239
(cd studies/PMC11616239 && python3 duration.py && Rscript --vanilla verify.R)
```

To repeat the conditional [search](conditional.py) and [integer ranging](ranges.py) with NumPy and SciPy, use a working copy of the folder. The files record NumPy seeds 1–6. For each start, at most 340 iterations in four phases rank within-outcome swaps using derivatives of log estimates and limits. Later phases also consider paired swaps. Candidate gains are checked by refitting. The [search log](conditional_log.csv) gives the final maximum error divided by its allowed wider tolerance and the number of failed components for each start. Floating-point differences can alter search paths. Verification from the saved examples is independent of that path.

```sh
cd studies/PMC11616239
VECLIB_MAXIMUM_THREADS=1 python3 conditional.py
python3 ranges.py
Rscript --vanilla verify.R
```
