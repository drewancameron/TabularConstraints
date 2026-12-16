# PMC11581797 · Intestinal parasitic infection, Table 5

**The published duration cells and crude OR cannot coexist under the same unweighted analysis.** This holds at printed precision and under the wider tolerance. The discrepancy already arises before any adjustment.

## Inputs and population

[Tables 1–5 and section 2.8](https://pmc.ncbi.nlm.nih.gov/articles/PMC11581797/#tab5) · [Analysis plan](analysis.md) · [Inputs](inputs.csv) · [Linked rows](linked.csv)

Each of the eight [Table 5 margins](margins.csv) gives 165 positive and 255 negative inmates. The account of participation lists one missing specimen and two refusals, as well as 420 enrolled with complete observations. Tables 3, 4 and 5 support 420 analyzed. No extra exclusions can be applied while retaining all displayed regression cells. Use the printed references and assume an ordinary logistic model with 95% log-Wald intervals. The point calculation does not depend on the CI method.

## Numerical evidence

| Table 5 crude comparison | Printed OR (CI) | Calculated OR (CI) | Calculated minus printed |
| --- | --- | --- | --- |
| ≥1 year versus <1 year | 4.23 (2.61–3.65) | 2.42450 (1.61234–3.64577) | −1.80550, −0.99766, −0.00423 |
| ≥10 occupants versus <10 | 1.50 (1.06–2.33) | 0.63690 (0.42947–0.94452) | −0.86310, −0.63053, −1.38548 |

Tables 4 and 5 both give 111/117 positives/negatives for the longer stay and 54/138 for the shorter. The ratio is 111 × 138 / (117 × 54). Reversing a single coding gives 0.41246. Either way the reported 4.23 is unattainable. Even allowing ±0.02, the printed OR is above the printed upper confidence limit. No deletion pattern can reproduce that triplet with a log-Wald interval. Reversing occupancy gives 1.57010 (1.05873–2.32846). This nearly recovers the limits but still misses the point.

There are also constraints on what the categories can mean. Table 2 gives 128 untrimmed and 292 trimmed, reversed in Table 5. Clean and unclean totals are also reversed. Post-toilet washing may refer to the 319 reporting this habit. Table 2 shows 225 and 64 by use of soap, leaving 30 unallocated even under that interpretation. Table 5 has 225 and 195. Do not turn the residual into a complete-case rule or assume it represents a particular group.

[All ten crude comparisons](crude.csv) include both CI endpoints. Six pass rounding, seven pass the wider band. [Independent R fits](verify_crude.csv) agree. The [adjusted necessary conditions](adjusted.csv) also exclude the printed hygiene triplet under log-Wald reporting. Its largest possible geometric mean of the limits is 3.16465, below 3.175. This particular exclusion vanishes at wider tolerance.

## Scope and reproduction

The full feasible set is empty under the stated assumptions. No rearrangement across classes can alter these fixed crude contrasts. The adjusted-only fit at wider tolerance is unresolved. A corrected mapping of the rows, denominators and the regression output would be needed to reassess the full table. No cause is established.

Run from the project root with Python 3 and R. Rebuilding linked rows uses the cached XML from `python3 screening/calibrate.py`.

```sh
python3 batch/check.py PMC11581797
python3 studies/PMC11220119/linked.py PMC11581797
Rscript --vanilla studies/PMC11220119/verify.R PMC11581797
```

## Secondary check of the adjusted column alone

Holding **all Table 5 integer cells** fixed, a [within-outcome swap search](secondary.py) used seeds 83–88 with a limit of 2,000 iterations each. All six stalled by iteration 465. Up to 30 additional [paired-swap steps](refine.py) per saved attempt did not improve the result. In the [closest table](candidate_84.csv), eight of ten adjusted contrasts pass the wider band. For duration the fitted 4.25746 (2.59602–6.98221) misses the lower limit of 2.62 by 0.02398. For hygiene the fitted 3.15728 (1.98857–5.01286) misses both the reported point and upper limit by more than 0.02. [Independent R refits](secondary_refits.csv) give component errors across all six starts. This secondary search leaves wider adjusted-only feasibility unresolved.

```sh
# Optional regeneration with NumPy and SciPy
python3 studies/PMC11581797/secondary.py
python3 studies/PMC11581797/refine.py
(cd studies/PMC11581797 && Rscript --vanilla secondary.R)
```
