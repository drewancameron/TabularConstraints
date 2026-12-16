# PMC11368320 · Underweight among adults with tuberculosis

**Finding — Incompatible at both tolerances.** Table 4 reports 35 underweight and 22 other patients in a group labelled n = 23. Its two chronic morbidity rows total 52 underweight, against 41 in Table 3 and in each of the other six factors. Even allowing every split of 41 events and both reference directions within the descriptive totals, the socioeconomic contrast cannot reproduce its crude OR and both 95% log-Wald limits together.

## Inputs and analysis population

[Roy et al. (2024)](https://doi.org/10.4103/jfmpc.jfmpc_1805_23), PMC version 1. The archived XML and [publisher PDF, Tables 3 and 4, p. 2949](https://pmc-oa-opendata.s3.amazonaws.com/PMC11368320.1/PMC11368320.1.pdf#page=4) agree on the disputed cells. The [source checks](../../batch/round3/sources.csv) and [PMC notices](../../screening/round3/notices.csv) identified no linked correction. The [analysis record](analysis.md) gives the coding and descriptive counts. [inputs.csv](inputs.csv) keeps the literal Table 4 counts, references, estimates and limits, including the Hindu adjusted upper limit 21.39. The abstract prints 29.39 and describes receipt of counselling. Table 4 gives the counselling contrast for nonreceipt against receipt.

Methods and Results, pp. 2947–48, describe a simple random sample of 80 adults, no dropout and SPSS 26 logistic regression with entry for p < 0.20 or biological relevance. Table 3's mild, moderate and severe underweight groups give 12 + 13 + 16 = 41 cases using the paper's BMI classification. Normal and heavier groups give 29 + 10 = 39 others. Assume each fit uses all 80, as Table 4 states n = 80 and all factor blocks count 80. There is no residual missing category, separate exclusion rule or reported imputation. Excluding participants at the regression stage could not reconcile the descriptive counts.

The check assumes unweighted ordinary logistic regression, an intercept and all seven Table 4 binary indicators as main effects, independent observations and model-based two-sided 95% log-Wald intervals. References are Muslim, other caste, below middle class, morbidity absent, incentive received, counselling received and high/marginal food security. The paper does not state the interval construction.

## Joint check

The following numbers are counts for the first level of each contrast. Second-level totals are the complements to 80. Tables 1–2 appear on p. 2948.

| First level | Tables 1–3 | Table 4 label | Table 4 underweight + other |
| --- | ---: | ---: | ---: |
| Hindu | 40 | 40 | 28 + 12 = 40 |
| General caste | 22 | 22 | 33 + 25 = 58 |
| At least middle class | 35 | 35 | 26 + 19 = 45 |
| Chronic morbidity present | 23 | 23 | 35 + 22 = 57 |
| No cash incentive | 68 | 12 | 37 + 31 = 68 |
| No dietary counselling | 12 | 12 | 7 + 5 = 12 |
| Low/very low food security | 8 | 8 | 5 + 3 = 8 |

For each estimate and limit x, the inclusive printed half-width h is half one unit in the last place. The wider half-width is max(h, min(0.02, 0.05 × x)). Exact counts take precedence over duplicate percentages. [Margins](margins.csv), [all direct crude results and signed differences](crude.csv) and [adjusted interval conditions](adjusted.csv) cover all seven comparisons. Each crude result uses only that block's four counts. The calculations do not presume that the blocks already describe a common sample.

| Crude comparison | Published OR (95% CI) | Direct OR (95% CI) | Calculated minus printed, in order | Half-widths printed / wider | Result |
| --- | --- | --- | --- | --- | --- |
| General caste | 2.31 (0.83, 6.35) | 2.31000 (0.83946, 6.35659) | 0, +0.00946, +0.00659 | 0.005 / 0.02 each | Wider only |
| At least middle | 1.83 (0.77, 4.46) | 1.82456 (0.74675, 4.45802) | −0.00544, −0.02325, −0.00198 | 0.005 / 0.02 each | Neither |
| Morbidity present | 4.50 (1.54, 13.17) | 0.56150 (0.19209, 1.64132) | −3.93850, −1.34791, −11.52868 | 0.005 / 0.02 each | Neither |

The other four crude triples pass at printed precision. The adjusted caste OR 1.293 (0.39, 4.39) fails the log-Wald identity at printed precision. The smallest geometric mean of the two admissible limits is √(0.385 × 4.385) = 1.299317, above 1.2935. All seven adjusted rows individually permit some wider-band log OR and standard error at least as large as the square root of the sum of reciprocal cell counts. These individual conditions cannot establish a common fit.

## Sensitivity to labels and unknown event splits

[All 316 oriented splits](splits.csv) include every integer number of cases in a group of size n from max(0, n − 39) through min(n, 41), with the remaining cells forced. Both orientations of each descriptive grouping are considered, even where group sizes are equal. A zero cell precludes the finite ordinary fit. At the named references no split matches even the wider crude point target for caste, socioeconomic status or morbidity.

Reversing the contrasts allows exactly one wider point match for each of these three factors. Caste gives 33/25 vs 8/14. Morbidity gives 35/22 vs **6/17**, which would additionally require interchanging the outcomes in the second printed row. It yields 4.50758 (1.54204, 13.17617). For socioeconomic status the only option is 26/19 vs 15/20. Its lower limit is 0.74675, below the permitted 0.75000. These are hypothetical alternatives. There is no joint allocation under either criterion, so no conditional overlap can be ranged.

## Reproduction and limitations

From the repository root run the following commands with Python 3 and base R (checked with Python 3.14.3 and R 4.5.2).

```sh
python3 batch/check.py PMC11368320
cd studies/PMC11368320
Rscript --vanilla verify.R
```

[verify.R](verify.R) independently expands the crude rows for logistic refits, checks adjusted interval feasibility by intersecting allowable standard error ranges, and regenerates the exhaustive enumeration. No random search is needed. Correct row labels and outcome counts, especially for morbidity, are needed to reconstruct the intended table. A different interval method could change the socioeconomic sensitivity result. The count contradictions are independent of that choice.
