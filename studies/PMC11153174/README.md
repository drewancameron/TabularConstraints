# PMC11153174 · Maternal dietary diversity and autonomy

**Further investigation.** The [item analysis](followup/README.md) gives sharp bounds for three autonomy definitions. The [conditional model check](joint/README.md) reproduces the full adjusted column on five allocations within the wider bands.

**Finding.** No allocation reproduces the linked counts and crude regression results under the common-sample scenario, at either tolerance. The strongest regression evidence is that the income cells reproduce both confidence limits in both rows while missing both point estimates by large amounts.

## Population and constraints

[Table 3 on page 6](https://pmc-oa-opendata.s3.amazonaws.com/PMC11153174.1/PMC11153174.1.pdf#page=6) reports binary logistic fits for adequate dietary diversity, defined as consumption from at least five food groups. All eight [predictor blocks](inputs.csv) contain [139 events and 482 non-events](margins.csv). The 621 included women come from 645 eligible women. There is no residual category in any block. No separate regression exclusions or imputation rule are specified. We assumed ordinary unweighted logistic regression with 95% log-Wald intervals, as detailed in the [analysis record](analysis.md). Six clusters were sampled. Survey weighting or cluster-specific variance would require separate information.

## Direct constraints

Monthly income below 1,000 ETB is the reference, with 24 events and 253 non-events. The other rows contain 77 and 176, then 38 and 53. Using the printed category labels gives the following comparisons. Differences are calculated minus reported, in point, lower and upper order.

| Income | Reported crude OR (95% CI) | Calculated OR (95% CI) | Differences |
| --- | --- | --- | --- |
| 1,000–2,000 ETB | 1.61 (2.81–7.58) | 4.6120 (2.8058–7.5807) | +3.0020, −0.0042, +0.0007 |
| >2,000 ETB | 2.56 (4.19–13.64) | 7.5582 (4.1872–13.6431) | +4.9982, −0.0028, +0.0031 |

Each confidence limit fits ±0.005. The two reported points fall below their own lower limits even at ±0.02. Reversing the event would yield reciprocals, which also miss. Of 14 [crude comparisons](crude.csv), six miss at least one component at printed precision and three still miss in the sensitivity analysis. The third persistent miss is the lower bound for one antenatal visit, 1.18574 versus 1.16. All 14 [adjusted interval checks](adjusted.csv) remain open individually.

The two printed estimates also fail a log-coefficient interpretation. Exponentiating 1.61 and 2.56 gives 5.003 and 12.936. The log odds ratios implied by the counts are approximately 1.529 and 2.023. The discrepancies could arise from changes to the first digits of the two point estimates. The printed cells and limits alone cannot establish the cause.

There is a separate count constraint on the modeled autonomy variable. The operational definition requires participation in all three decisions. [Table 1 on page 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC11153174.1/PMC11153174.1.pdf#page=4) gives participation counts of 389, 262 and 216. The intersection can contain at most 216 women. Both Table 1 and Table 3 imply 361 women with high autonomy. Even swapping the high and low labels gives 260, above the bound. This constraint is independent of the chosen CI method.

## Scope and reproduction

The income ORs are fixed for every allocation with the published cells. The feasible set for the combined assignment is empty under the stated assumptions. This does not isolate an error in the adjusted model. A different definition of high autonomy, a different regression sample or a different estimation procedure would need to be documented. Key entries were checked against both the article PDF and the XML.

Run from the project root with Python 3 and base R. [The R check](verify.R) compares the linked totals and refits every crude contrast independently.

```sh
python3 batch/check.py PMC11153174
(cd studies/PMC11153174 && Rscript --vanilla verify.R)
```
