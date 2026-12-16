# PMC11628244 · Table 4 analysis record

Use [PMC XML v1](https://pmc-oa-opendata.s3.amazonaws.com/PMC11628244.1/PMC11628244.1.xml), Tables 1–4, Methods on variables, quality and analysis, and Results on eligibility, beliefs and the PDAQ endpoint. Check all eleven factors with displayed adjusted coefficients plus every crude result, as in [the transcription](inputs.csv). Use Table 4 categories and rows marked 1 as references. Compare exact group totals to Tables 1–3 and the susceptibility and benefits counts accompanying Figure 2. Keep Table 4 labels >5 and >126 distinct from ≥5 and ≥126 in the earlier tables. Check if accommodating unknown boundary counts changes the limiting result.

The Results interpret ORs as odds of non-adherence. Use that column as event and check whether reversing it could explain the limiting crude contrasts. There were 405 respondents out of 421 eligible, and Table 4 states n = 405. Daily completeness review and logistic modeling with SPSS 26 and R 3.4.3 are described. No separate exclusion, imputation, interval-construction or sampling-weight procedure is given. Primary targets are the literal Table 4 entries. Keep alternative estimates from the narrative distinct.

## Matching rule set before calculation

Keep every count exact. Assume ordinary unweighted main-effects logistic regression with model-based 95% Wald limits on the log-odds scale, exponentiated for reporting. Require each reported point and each endpoint to match simultaneously on the same allocation. The primary band is half a unit in the last displayed place, including both boundaries. For each positive OR-scale component x, the sensitivity band is the larger of that half-unit and min(0.02, 0.05 x). This allows small numerical differences without giving tiny limits an unrestricted 0.02 allowance.

Check linked counts, direct crude contrasts where published, and necessary adjusted interval conditions first. A contradiction excludes the whole assigned combination under that scenario. Only if all necessary conditions hold, seek integer allocations and independently verify fits. A failed search leaves feasibility unresolved.

## Conditional BMI recovery

If the BMI cross-tab was displayed under incorrect labels, leave the original comparison intact and ask a secondary question. Could the Table 2 BMI totals, the 260 non-adherent respondents implied by the Table 4 blocks and the three Table 4 crude BMI contrasts with both limits hold together, on dropping only the disputed BMI cell counts? Enumerate every positive integer split of those four BMI totals for ordinary unweighted logistic regression, with obesity as the explicit reference. Keep both possible outcome directions and both existing tolerances separate. A zero cell cannot give a finite unpenalized estimate in the saturated categorical crude model. Do not substitute a hypothetical reconstruction in the primary analysis.
