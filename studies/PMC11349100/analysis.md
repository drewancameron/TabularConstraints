# Adequate dietary practice · prospective numerical record

[PMC11349100.1](https://doi.org/10.1371/journal.pone.0307748), XML and PDF. [inputs.csv](inputs.csv) preserves Table 4, p. 10, both outcome cells and both OR columns with lower and upper limits. Adequate = ≥3 meals per day AND food consumption score (FCS) >35 (definitions pp. 4–5). The age 65–74 crude upper limit reads 21.3 despite an unmatched parenthesis. Reference groups are female, age ≥85, no credit access, No for each of the five abilities (walk outside, bathe alone, carry, pick up, stand alone), always eating alone and food insecure.

Methods pp. 3–6 and Results pp. 6–8 give 422 people aged ≥65 in Woreta, systematic sampling, 100% response. Exclude the qualitative component. Questionnaires and missingness were checked. No fitted N, exclusion, weighting or imputation rule is specified separately. Assume all 422 enter each crude and adjusted fit, checking residuals per variable. Analysis p. 6 reports binary logistic regression in SPSS 26 with p < 0.20 entry. Results p. 8 name the ten Table 4 factors. Table 1 p. 7 fixes sex (152,270), age (262,94,66), credit (142,280), secure (283,139) in input order. Table 2 p. 8 fixes walk (362,60), bath (361,61), carry (319,103), pick (330,92), stand (374,48). Table 3 p. 8 fixes adequate/inadequate (230,192) and ≥3/<3 meals (231,191). Check the implied overlap with acceptable FCS (85.1%, p. 8, Figure 2 p. 9).

If compatible, vary the overlap of food security and credit access among people with adequate dietary practice. If crude constraints exclude a joint solution, examine the adjusted column separately with all the counts.

## Criteria fixed before fitting

Check the exact nonnegative integer counts first. In a count-based branch take counts before duplicative percentages, identifying disagreements separately. For each printed crude and adjusted OR and each lower and upper limit x, compare on the original ratio scale with both inclusive half-widths.

* The printed rule uses h, half one unit at the last displayed place, preserving trailing zeros.
* The numerical sensitivity uses max(h, min(0.02, 0.05 × x)). This allows modest extra numerical variation while limiting relative slack at small values.

Require every component within its own band on one allocation. Treat 1 as the unit OR for the indicated reference. Use ordinary unweighted logistic maximum likelihood with an intercept, separate indicators, main effects only, independent observations, inverse information and two-sided 95% log-Wald intervals. The CI construction and covariance are working assumptions. Compute crude results directly on the corresponding two rows. For adjusted results, check log symmetry and the information bound based on the four cells before any allocation search. An open individual contrast does not prove joint feasibility.

Where viable, seek synthetic integer allocations by within-outcome exchanges of factor levels, testing all adjusted components after refitting. Keep conditional scenarios separate. A miss provides no exclusion. Independently verify conclusions and any saved examples in base R. Give marginal bounds separately from attained values and certification. No tests of variable selection, significance or model-fit statistics.
