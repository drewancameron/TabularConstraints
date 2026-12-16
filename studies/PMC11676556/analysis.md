# Table 6 analysis plan

[Article](https://pmc.ncbi.nlm.nih.gov/articles/PMC11676556/) · [Table 6](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0316094#pone.0316094.t006) · [S1 File](https://pmc-oa-opendata.s3.amazonaws.com/PMC11676556.1/pone.0316094.s001.sav)

Use the IDF definition of metabolic syndrome. The reported 498 respondents are adults, one per sampled household. The study population section excludes incomplete laboratory testing. Data processing and analysis describes checking questionnaires for completeness and screening for missing values before SPSS 25. No per-model deletions or imputation are given. Assume one 498-person analysis with Table 6 cases in its second outcome column, cross-checking sex, age and education with Table 1 and sitting and exercise with Table 2. Pool vigorous and moderate exercise. Keep physical activity at work separate. Sex-specific percentages for exercise in the lifestyle results may provide an additional constraint.

The methods use a screening step and then a reduced model. Use the five variables with adjusted results, entering age categorically. Check education in the crude analysis. Use the exercise reference as printed in Table 6. Check the reverse comparison separately against the Results text (0.39, 0.17–0.88). Do not equate the abstract's description of this contrast to the table coding without checking direction. Sampling uses clusters and a design effect for sample size. The regression description does not specify a design correction.

Use the public SPSS file as an additional candidate allocation. Check the labeled grouped fields first. Determine missing values for required fields and check margins before interpreting any refit. Retain grouped profile counts only. If the coding differs, keep a separate conditional analysis. Analyze the displayed table independently of this candidate.

## Prespecified numerical rules

Use the PMC version 1 JATS source in the [manifest](../../screening/calibration/manifest.csv). Record the [counts and reported contrasts](inputs.csv) before testing. Each reference row is marked 1. Fix counts exactly. Use ordinary unweighted logistic regression with main effects, treatment contrasts and 95% model-based log-Wald limits as working assumptions where unspecified. Compare each reported OR and both endpoints simultaneously. At printed precision allow half a unit in the last displayed digit, including ties. For sensitivity use the larger of that half-unit and the smaller of 0.02 or 5% of the reported component. This gives leeway for numerics with a relative cap close to zero. Percentages redundant with exact counts are recorded as a separate consistency condition where relevant. A contradiction in the exact counts or any required output excludes a joint witness under that interpretation. Failure to find a witness proves nothing by itself.

## Additional analysis after inspecting the crude discrepancies

Several deviations are positive fractions of a displayed unit. Also record whether each component is compatible with either rounding or truncation, allowing half a unit below and a unit above. Where this fails, describe the numerical residuals on the candidate allocation. Keep this interpretation separate from the two original bands.
