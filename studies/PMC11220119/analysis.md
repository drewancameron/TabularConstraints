# Table 2 analysis plan

[Article and Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC11220119/#T2) · [Publisher article](https://doi.org/10.3389/fpubh.2024.1366795)

Study enrollment and Figure 1 identify 30,744 participants from 39,744 in Zhejiang after eligibility criteria. Table 1 reports 1,717 positive and 29,027 negative. Use current syphilis as event. For each Table 2 level derive noncases by subtracting the numerator from its own denominator. Compare Table 2 with Table 1 on every shared level, retaining the reported outcome counts and category totals separately. Distinguish the Results denominator of 16,331 in the route subgroup discussion from the 16,631 in Table 2. Keep Table 3 subgroup models separate.

Statistical analysis describes SPSS 19 and multivariable models selected by univariable results and prior studies. Assume the seven displayed Table 2 factors with separate residence levels, a modeled unknown history category and the displayed reference institutions. The text also mentions treatment duration. Additional adjustment terms are unresolved. No model-specific N, missingness rule or imputation is specified. Check any integer discrepancy that would have to hold independently of extra terms. If cells disagree, do not replace published entries to construct a single input.

## Prespecified numerical rules

Use the PMC version 1 JATS source in the [manifest](../../screening/calibration/manifest.csv). Record the [counts and reported contrasts](inputs.csv) before testing. Each reference row is marked 1. Fix counts exactly. Use ordinary unweighted logistic regression with main effects, treatment contrasts and 95% model-based log-Wald limits as working assumptions where unspecified. Compare each reported OR and both endpoints simultaneously. At printed precision allow half a unit in the last displayed digit, including ties. For sensitivity use the larger of that half-unit and the smaller of 0.02 or 5% of the reported component. This gives leeway for numerics with a relative cap close to zero. Percentages redundant with exact counts are recorded as a separate consistency condition where relevant. A contradiction in the exact counts or any required output excludes a joint witness under that interpretation. Failure to find a witness proves nothing by itself.

## Additional analysis after comparing the two tables

Table 1 contains entries disagreeing with Table 2. Also check the narrower question of whether Table 2 *alone* permits its seven displayed predictors in one unweighted logistic fit. Fix every Table 2 numerator and denominator. Check both OR columns and all their endpoints using the same bands. Allow up to six seeds and 3000 iterations per attempt, using progress in objective value to identify stalls. This cannot repair any cross-table contradiction.

For the Table 2-only allocation examine the number of positive cases simultaneously in the “Others” route and “Unknown” prior history rows. The marginal bounds are 0 through 9. Hold a candidate's predictor profile totals fixed and vary the integer distribution of cases preserving all case margins. Verify every claimed count separately. This is a non-uniqueness demonstration, with no substantive interpretation.
