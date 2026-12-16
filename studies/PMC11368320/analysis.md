# Underweight and adult tuberculosis · prospective numerical record

[PMC11368320.1](https://doi.org/10.4103/jfmpc.jfmpc_1805_23), XML and PDF. [inputs.csv](inputs.csv) retains all Table 4 cells, crude and adjusted ORs and endpoints p. 2949, including morbidity present 35/22. Cases are underweight (WHO Asian adult BMI criteria). The named references are Muslim, other caste, below middle class, morbidity absent, cash received, counselling received, high/marginal household food security. Table 4 row ns in input order are (40,40), (22,58), (35,45), (23,57), (12,68), (12,68), (8,72). Keep these labels and counts for the primary check, including Table 4’s 21.39 Hindu AOR upper endpoint. Do not replace it with the different abstract value.

Methods pp. 2947–48 describe simple random sampling and SPSS 26 logistic regression with p < 0.20 or biological relevance. Use the seven factors in Table 4, n = 80, with one record per participant, for both sets of ORs. Results report 80 studied without dropout, with no model-specific missingness rule or imputation specified. Tables 1–3 pp. 2948–49 fix religion (40,40), caste (22,34+12+12), status (25+10,15+30), chronic morbidity (14+6+2+1,57), cash (68,12), counselling (12,68), food security (6+2,72) and underweight vs other (12+13+16,29+10) in the assigned order. Food security combines household scores 2–6 vs 0–1.

After the literal check, enumerate every split of the descriptive category totals with 41 events and 39 non-events, including reversed contrasts as a separate sensitivity to labels. Look for any possible recovery of the crude triples and adjusted interval conditions before attempting a joint fit. If viable, vary the overlap of Hindu religion and no dietary counselling among underweight patients.

## Criteria fixed before fitting

Check the exact nonnegative integer counts first. In a count-based branch take counts before duplicative percentages, identifying disagreements separately. For each printed crude and adjusted OR and each lower and upper limit x, compare on the original ratio scale with both inclusive half-widths.

* The printed rule uses h, half one unit at the last displayed place, preserving trailing zeros.
* The numerical sensitivity uses max(h, min(0.02, 0.05 × x)). This allows modest extra numerical variation while limiting relative slack at small values.

Require every component within its own band on one allocation. Treat 1 as the unit OR for the indicated reference. Use ordinary unweighted logistic maximum likelihood with an intercept, separate indicators, main effects only, independent observations, inverse information and two-sided 95% log-Wald intervals. The CI construction and covariance are working assumptions. Compute crude results directly on the corresponding two rows. For adjusted results, check log symmetry and the information bound based on the four cells before any allocation search. An open individual contrast does not prove joint feasibility.

Where viable, seek synthetic integer allocations by within-outcome exchanges of factor levels, testing all adjusted components after refitting. Keep conditional scenarios separate. A miss provides no exclusion. Independently verify conclusions and any saved examples in base R. Give marginal bounds separately from attained values and certification. No tests of variable selection, significance or model-fit statistics.
