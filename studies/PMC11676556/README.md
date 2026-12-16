# PMC11676556 · Metabolic syndrome, Table 6

**The printed constraints fail conventional rounding and the planned wider band.** A large part of the disagreement is consistent with truncation. The supplementary data reproduce all integer margins and give a much closer adjusted fit when education is included, although its adjusted cells are blank.

## Population and coding

[Tables 1, 2 and 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC11676556/#pone.0316094.t006) · [Plan and S1 source](analysis.md) · [Inputs](inputs.csv) · [Linked rows](linked.csv)

The [outcome margins](margins.csv) all cover 133 IDF cases and 365 noncases. The [grouped S1 data](profiles.csv) have no missing observations on the assigned fields and reproduce [all Table 6 counts](source_margins.csv). The 92 adults exercising moderately or vigorously comprise 54 men and 38 women, consistent with the percentages of the total in Results. Table 2 gives 406 low or none and 81.6%. Direct rounding of 406/498 gives 81.5%, while taking the complement of the displayed 12.4% and 6% gives 81.6%.

The comparisons assume unweighted ordinary logistic regression and 95% log-Wald intervals. Sampling involved clusters. A design-corrected fit would require the design and variance specification. The methods describe a screening and reduction procedure without complete final syntax.

## Results

| Quantity | Reported OR (CI) | Calculated OR (CI) | Calculated minus reported |
| --- | --- | --- | --- |
| Crude primary school versus university | 2.6 (1.5–4.8) | 2.68324 (1.49149–4.82726) | +0.08324, −0.00851, +0.02726 |
| Female versus male, S1 five factors | 10.8 (5.3–21.8) | 9.43728 (5.09865–17.46782) | −1.36272, −0.20135, −4.33218 |
| Same comparison with education included | 10.8 (5.3–21.8) | 10.80879 (5.35751–21.80674) | +0.00879, +0.05751, +0.00674 |
| Ages 35–44 versus 19–24, including education | 2.3 (0.73–6.97) | 2.33612 (0.78272–6.97243) | +0.03612, +0.05272, +0.00243 |

For primary education the cells force 34 × 146 / (74 × 25). This exceeds the 2.65 upper edge in both planned bands. Among [12 crude comparisons](crude.csv), three pass at printed precision and four in the wider band. All 12 pass an exploratory rule allowing rounding or truncation separately for each printed component. [Independent R fits](verify_crude.csv) confirm the calculations. The [adjusted checks](adjusted.csv) also rule out the >64 row at printed precision under log-Wald symmetry. The smallest admissible geometric mean of the limits is 9.16355, above 9.15. That exclusion disappears at the wider band.

[Complete S1 refits](source_refit.csv) compare five displayed adjusted factors with the same model adding education, which appears in the crude column. Across the nine adjusted contrasts, the five-factor model matches zero full triples at either planned band. Including education gives two at printed precision, four at the wider band and eight under mixed truncation or rounding. The remaining miss under the last rule is the age 35–44 lower limit. The reverse exercise contrast from that six-factor fit is 0.39164 (0.17377–0.88271), agreeing with the Results comparison for active versus low or no exercise. The label in the abstract points the other way.

Every allocation of these exact counts has the same crude discrepancy under the two planned rules. The alternative refit is evidence about a possible model specification. It does not establish the original syntax or exclude all other allocations under a different reporting convention. The missing details are the final term list, reporting convention and source of the age interval.

## Reproduction

Run from the project root with Python 3 and base R. Optional regeneration needs R packages haven and tidyselect plus shasum. It retrieves S1 temporarily, verifies its hash and saves only profile counts. The linked-row check uses cached XML from `python3 screening/calibrate.py`.

```sh
python3 batch/check.py PMC11676556
python3 studies/PMC11220119/linked.py PMC11676556
# Optional, regenerate profiles.csv
Rscript --vanilla studies/PMC11676556/source.R PMC11676556
Rscript --vanilla studies/PMC11220119/verify.R PMC11676556
```

## Source of the grouped data

[profiles.csv](profiles.csv) contains counts grouped by the coded predictors and outcome. [The aggregation script](../PMC11676556/source.R) selects fields, relabels categories and counts matching profiles from the public S1 file accompanying [Ahmed et al. (2024)](https://doi.org/10.1371/journal.pone.0316094). The source article is © 2024 Ahmed et al., distributed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [analysis record](analysis.md) for the source file and coding choices.
