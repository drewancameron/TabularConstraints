# Table 6 analysis plan

[Article and Table 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC11682220/#Tab6) · [Publisher table](https://www.nature.com/articles/s41598-024-82703-1/tables/6)

Analyze burnout per Table 6 for 360 nurses. Results reports 374 invitations and 360 questionnaire responses. Exclude nonrespondents before defining these margins. Table 1 relates to sample-size planning. Tables 2–5 supply shared demographic, workplace, organizational and behavioral totals. Supplementary materials 1 and 2 are an interview guide and questionnaire. Data processing and analysis describes checking completeness and using SPSS 25. There is no separate model N or stated imputation. Check the common-sample interpretation against all 16 binary predictors. The Results paragraph on multivariable analysis identifies 16 selected variables. Treat the Table 6 column marked AO as the adjusted odds ratios identified by the footnote and Results.

If the necessary conditions pass, search by swaps within each burnout group, preserving all margins. Save grouped integer candidates and refit with independent logistic regression. Explore alternatives preserving the same sufficient statistics when possible. Treat search failures as unresolved.

## Prespecified numerical rules

Use the PMC version 1 JATS source in the [manifest](../../screening/calibration/manifest.csv). Record the [counts and reported contrasts](inputs.csv) before testing. Each reference row is marked 1. Fix counts exactly. Use ordinary unweighted logistic regression with main effects, treatment contrasts and 95% model-based log-Wald limits as working assumptions where unspecified. Compare each reported OR and both endpoints simultaneously. At printed precision allow half a unit in the last displayed digit, including ties. For sensitivity use the larger of that half-unit and the smaller of 0.02 or 5% of the reported component. This gives leeway for numerics with a relative cap close to zero. Percentages redundant with exact counts are recorded as a separate consistency condition where relevant. A contradiction in the exact counts or any required output excludes a joint witness under that interpretation. Failure to find a witness proves nothing by itself.

## Additional analyses after inspecting the crude discrepancies

Several deviations are positive fractions of 0.01. Investigate a mixed two-decimal reporting convention where positive numbers may have been rounded or truncated. This exploratory band extends from 0.005 below to 0.010 above each displayed number. Also test uniform ±0.02, relaxing the 5% cap on small limits. Report these separately from the two prespecified results. Seek simultaneous recalculation of all ORs and all endpoints under these sensitivity scenarios. Allow up to six seeds and 2000 iterations per attempt, using progress in objective value to identify stalls.

For a uniform ±0.02 sensitivity allocation examine the number of non-cases simultaneously in the female and alcohol yes rows. The marginal bounds are 0 through 7. Hold a candidate's predictor profile totals fixed and vary the integer distribution of cases preserving all case margins. Verify every claimed count separately. This is a non-uniqueness demonstration, with no substantive interpretation.

After reviewing the mixed-rule results, also check whether the same display transformation works for all crude estimates and limits. Round first to three decimal places and discard the third digit. This exploratory rule addresses reporting precision only. The article gives no such formatting instruction.
