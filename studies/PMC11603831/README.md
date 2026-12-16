# PMC11603831 · Table 4 treatment-resistant depression

**Finding** — The seven published outcome margins cannot coexist in one 412-person allocation under either outcome orientation. The current cigarette smoking block fixes a different event total from the other six blocks.

## Inputs and analysis population

The source is the 2024 BMJ Open article e087006. The checked-in inputs transcribe Table 4, including its Yes/No headers, CORs and AORs with both 95% CI endpoints, from the [PMC XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC11603831.1/PMC11603831.1.xml). The publication locator is [Table 4, PDF p. 6](https://bmjopen.bmj.com/content/bmjopen/14/11/e087006.full.pdf#page=6). A second review of the publisher PDF confirmed the column labels and the sex and smoking counts used in the margin contradiction.

The unit is an adult outpatient with major depressive disorder. The Methods sections on operational definitions and data processing and analysis describe binary treatment-resistant depression (TRD) and bivariable and multivariable logistic regression in SPSS 20. The Results section on factors associated with TRD names the seven covariates entered into the adjusted model. The Table 4 COR reference is male for sex and No for the other covariates, as marked by a 1. The adjustment reference for admission is inferred because its reference cell is blank in the AOR column. Tables 1–3 report the corresponding covariate totals, including 199 current cigarette users and 213 nonusers in Table 3.

Table 4 gives n=412 and every displayed binary block totals 412. The paper does not give a separate denominator or missing-data rule for each regression. The calculation treats each block as a tabulation of the stated 412-person population, with a single outcome definition. Crude comparisons assume unweighted ordinary logistic regression and log-scale Wald intervals. The same predictor references are used for both outcome orientations.

## Numerical criteria

Compare the crude OR, lower endpoint and upper endpoint on the OR scale, requiring every absolute difference to be at most 0.005 for a match at printed precision. Use a separate sensitivity check with at most 0.02 for each component. Counts are exact in both checks.

## Joint check

| Contrast | Published COR (95% CI) | Printed Yes as event | Printed No as event | Reversed match |
|---|---:|---:|---:|---|
| Female vs male | 2.73 (1.81–4.12) | 0.366 (0.243–0.551) | 2.732 (1.814–4.115) | ±0.02 only |
| Comorbid psychosis | 1.93 (1.26–2.97) | 0.517 (0.337–0.792) | 1.935 (1.262–2.966) | Printed precision |
| Comorbid anxiety | 1.83 (1.22–2.74) | 0.548 (0.365–0.822) | 1.825 (1.216–2.740) | Printed precision |
| Comorbid medical illness | 1.81 (1.22–2.69) | 0.552 (0.371–0.821) | 1.811 (1.219–2.692) | Printed precision |
| Family history of mental illness | 1.91 (1.22–2.99) | 0.524 (0.335–0.820) | 1.908 (1.219–2.985) | Printed precision |
| History of admission | 1.63 (1.01–3.00) | 0.613 (0.412–0.911) | 1.632 (1.097–2.428) | Fails both |
| Current cigarette smoking | 1.79 (1.02–3.10) | 0.556 (0.374–0.827) | 1.798 (1.209–2.673) | Fails both |

Decisions use the unrounded values and signed discrepancies in [output.csv](output.csv). With printed Yes as the event, zero of seven crude triplets match in either band. With printed No as the event, four match at printed precision and five within ±0.02. The reversed sex upper endpoint is about 0.00526 below its target. Reversal leaves both admission endpoints and both smoking endpoints outside ±0.02.

Six blocks sum to 171 Yes and 241 No. Smoking sums to 173 Yes and 239 No. Reversal exchanges the two column totals within each block and preserves their disagreement. A joint integer allocation would have one common event total across all seven complete partitions. The contradictory totals make the feasible set empty before any adjusted fit, and the direct crude results also fail as a common set under the Wald assumption. No adjusted ORs, adjusted intervals or unreported comparisons were estimated.

## Reproduction and limitations

Verified with R 4.5.2. From this directory, run `Rscript check.R`. The [code](check.R) calculates the log OR and its 95% Wald interval directly from the four counts for each contrast in [inputs.csv](inputs.csv). There is no random search or seed. A corrected or separately identified smoking-by-outcome table and confirmation of outcome coding and model denominator would allow the adjusted analysis to be revisited. The CI method remains a separate uncertainty for the crude comparisons.
