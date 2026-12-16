# PMC11104620 · Episiotomy, Table 5

**The crude birth-weight results cannot be obtained from the printed cells.** The public supplement reproduces those counts. Its seven-factor adjusted fit comes close to the adjusted column, with differences in the two birth-weight rows and in some other tabulated counts.

## Inputs and population

[Tables 2–5 and methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC11104620/#pgph.0003216.t005) · [Plan and S1 source](analysis.md) · [Inputs](inputs.csv) · [Linked cells](linked.csv)

Each [Table 5 predictor](margins.csv) covers 222 episiotomies and 200 other deliveries. The high and low categories from Table 3 contain 28 and 95 births, with 299 normal. The counts agree with Table 5. The low row labels 95 of 422 as 2.5%, whereas the counts imply 22.51%. The calculations below use the integers. Keep previous pregnancy history separate. Assume ordinary main-effects logistic fits with the seven displayed predictors and model-based 95% log-Wald intervals.

## Crude constraints

| Table 5 comparison with low birth weight | Printed OR (CI) | From the cells | Calculated minus printed |
| --- | --- | --- | --- |
| Normal | 2.28 (1.52–3.41) | 2.04553 (1.27448–3.28306) | −0.23447, −0.24552, −0.12694 |
| Macrosomia | 3.59 (1.51–8.56) | 4.09722 (1.63489–10.26811) | +0.50722, +0.12489, +1.70811 |

Normal versus low uses (166 × 59)/(133 × 36). Macrosomia versus low uses (20 × 59)/(8 × 36). These are invariant over every allocation of other predictors. Both estimates miss ±0.02 independently of the interval method. Even deleting observations from these cells cannot produce the reported interval widths under an ordinary Wald method. The minimum possible log-OR standard errors are 0.24139 and 0.46875 by the four reciprocal counts. Deletions only increase them. The maximum allowed by the two pairs of limits, log((upper + 0.02)/(lower − 0.02)) divided by 3.91993, is 0.21100 and 0.44661 respectively.

[All crude calculations](crude.csv) and [independent R fits](verify_crude.csv) agree. Four of eight triples pass each band with the provisional punctuation reading for the FGM row. The two birth-weight conclusions do not use that row. All eight [adjusted necessary conditions](adjusted.csv) remain open.

## Supplement check

[Grouped S1 profiles](profiles.csv) · [Margin comparison](source_margins.csv) · [All crude and adjusted refits](source_refit.csv)

S1 has 422 complete observations on these fields. The stored birth-weight grouping agrees with the observed gram values using <2500, 2500–3999 and ≥4000. Its labels instead place 4000 g in the middle group. Applying the label literally would move five births, four with episiotomy, and yield 16/7 for the high category, an OR of 3.746 versus low. That would lose the printed 28-person group and still miss 3.59.

For meconium the stored cells are 57/21, against 55/23 in Tables 4 and 5. For the longer second stage the stored category gives 47/13 versus 47/12. Recoding the recorded minutes at ≥90 gives 48/11. No model-specific exclusions are stated. These discrepancies remain distinct from the crude weight results.

The S1 seven-factor refit reproduces six of eight adjusted triples at printed precision and seven at the wider band. Normal versus low gives 2.04110 (1.20529–3.45649), compared with 2.04 (1.20–3.45). Macrosomia gives 4.26962 (1.51304–12.04836), compared with 4.30 (1.53–12.04). The latter point misses ±0.02 by 0.01038. This comparison is conditional on coding and model selection. The supplement fails to provide a simultaneous witness. The full printed constraints have no allocation under the common-sample interpretation. Clarifying the precise analysis extract and fit syntax could explain the differences. Their cause is undetermined.

## Reproduction

Run from the project root with Python 3 and base R. The optional source step needs R packages haven and tidyselect plus shasum. It fetches the S1 file, checks its hash and saves only group counts. The linked-row check uses cached XML from `python3 screening/calibrate.py`.

```sh
python3 batch/check.py PMC11104620
python3 studies/PMC11220119/linked.py PMC11104620
# Optional, regenerate profiles.csv
Rscript --vanilla studies/PMC11676556/source.R PMC11104620
Rscript --vanilla studies/PMC11220119/verify.R PMC11104620
```

## Secondary check of the adjusted column alone

Holding **all published Table 5 integer cells** fixed, a [synthetic allocation](candidate_84.csv) reproduces all eight adjusted ORs and all 16 confidence limits within ±0.02. The largest component discrepancy is 0.01759 for the upper limit on induced labor. For example, the macrosomia result is 4.30575 (1.53929–12.04417). This synthetic table differs from S1. It cannot reconcile the published crude estimates, and printed precision for the adjusted column alone remains unresolved.

The [within-outcome swap search](secondary.py) used six starts with seeds 83–88 and up to 2,000 iterations. Seed 84 succeeded at iteration 65. The other five attempts stalled. [R refits](secondary_refits.csv) check all six saved tables and give component errors. No range claim is made for this secondary fit.

```sh
# Optional regeneration with NumPy
python3 studies/PMC11104620/secondary.py
(cd studies/PMC11104620 && Rscript --vanilla secondary.R)
```

## Source of the grouped data

[profiles.csv](profiles.csv) contains counts grouped by the coded predictors and outcome. [The aggregation script](../PMC11676556/source.R) selects fields, relabels categories and counts matching profiles from the public S1 file accompanying [Belay et al. (2024)](https://doi.org/10.1371/journal.pgph.0003216). The source article is © 2024 Belay et al., distributed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [analysis record](analysis.md) for the source file and coding choices.
