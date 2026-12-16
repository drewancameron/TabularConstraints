# Table 5 analysis plan

[Article and Table 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC11581797/#tab5) · [Publisher article](https://doi.org/10.1155/2024/7677743)

Use positive infection as event and the 420 inmates in Tables 1 and 2, including the 165 positives in Table 3. The Results reports complete data for participants alongside two refusals and one missing specimen. Treat those three as outside the analyzed sample under the 420-person interpretation. Examine the possibility of a smaller observed sample separately if the printed margins allow one. Check shared age and duration cells in Table 4 and the eight predictors in Table 5 against the same population.

Section 2.8 describes SPSS 25 logistic regression following screening. Include the eight predictors displayed with adjusted terms. Use ≥45 years and categories marked 1 as references. For discordant binary rows consider reversing levels or event direction without rewriting the published cells. Check the subgroup meaning of post-toilet washing against Table 2. If a marginal condition fails, document the contradiction and limits of an adjusted-only interpretation.

## Prespecified numerical rules

Use the PMC version 1 JATS source in the [manifest](../../screening/calibration/manifest.csv). Record the [counts and reported contrasts](inputs.csv) before testing. Each reference row is marked 1. Fix counts exactly. Use ordinary unweighted logistic regression with main effects, treatment contrasts and 95% model-based log-Wald limits as working assumptions where unspecified. Compare each reported OR and both endpoints simultaneously. At printed precision allow half a unit in the last displayed digit, including ties. For sensitivity use the larger of that half-unit and the smaller of 0.02 or 5% of the reported component. This gives leeway for numerics with a relative cap close to zero. Percentages redundant with exact counts are recorded as a separate consistency condition where relevant. A contradiction in the exact counts or any required output excludes a joint witness under that interpretation. Failure to find a witness proves nothing by itself.

## Secondary adjusted-only question

After establishing the combined discrepancy, hold all Table 5 outcome cells fixed and check the adjusted column alone, excluding the incompatible crude targets and redundant percentage labels only in this secondary analysis. Use the same printed and wider bands, the same reference levels, the displayed predictors and the same Wald assumption. Use a budget of six starts, seeds 83–88, and up to 2,000 swap iterations per start. A witness here cannot reconcile the full assignment.
