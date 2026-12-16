# PMC11061431 · Tables 1 and 3 crude stunting models

**Finding.** Under the full-sample Wald assumptions, neither crude contrast matches at printed precision in either direction. At ±0.02, one family-size allocation matches with ≥5 as the comparison group and 1–4 as the reference. Dietary diversity has no full-sample match at either tolerance. A separate sensitivity analysis finds joint matches at ±0.02 for smaller shared samples.

## Inputs and analysis population

The source is the published Frontiers in Nutrition article (2024), PMC11061431.1, DOI 10.3389/fnut.2024.1356931. The cached primary XML identifies the Table 1 rows “Family size” and “Dietary diversity,” Table 3 crude odds ratios and references for the same rows, and the Results subsection “Prevalence of stunting” accompanying Figure 1. [Published article](https://pmc.ncbi.nlm.nih.gov/articles/PMC11061431/)

- Table 1 reports 192 children in households of 1–4 and 209 in households of ≥5, plus 297 with poor and 104 with good dietary diversity. The Results report 197 of 401 children stunted (height-for-age Z score < −2), leaving 204 without stunting.
- Table 3 lists ≥5 as the family-size reference and good dietary diversity as the dietary-diversity reference. The Results prose describes the adjusted family-size comparison in the opposite direction. Both directions are evaluated for each crude estimate with stunting held fixed as the event. Published entries are transcribed in [inputs.csv](inputs.csv).
- The Table 1 counts exhaust the study sample for both predictors. The Statistical analysis subsection describes binary logistic regression in SPSS but provides neither crude model denominators nor an interval formula. This pilot assumes each crude model used all 401 children and unweighted, independent-observation logistic regression with two-sided 95% Wald intervals on the log-odds scale. Table 2 flags missingness in other predictors, including WHO stage and CD4. The footnote and CD4 counts give different missing totals. If the authors restricted crude fits to a shared complete-case sample, the retained counts, stunting total and missingness overlaps would be needed.

## Joint check

For each contrast and direction, the criteria require the odds ratio and both 95% limits to fall simultaneously within 0.005 of their two-decimal printed targets on the odds ratio scale. A separate sensitivity criterion uses ±0.02 for each of the three components. Boundaries are included.

| Comparison direction | Published OR (95% CI) | Closest OR (95% CI) | Signed differences, OR / lower / upper | Printed matches | ±0.02 matches |
| --- | --- | --- | --- | ---: | ---: |
| Family size 1–4 vs ≥5 | 1.70 (1.15–2.52) | 1.66444 (1.12125–2.47078) | −0.03556 / −0.02875 / −0.04922 | 0 | 0 |
| Family size ≥5 vs 1–4 | 1.70 (1.15–2.52) | 1.70928 (1.15088–2.53861) | +0.00928 / +0.00088 / +0.01861 | 0 | 1 |
| Poor vs good dietary diversity | 2.30 (1.45–3.64) | 2.23611 (1.40597–3.55640) | −0.06389 / −0.04403 / −0.08360 | 0 | 0 |
| Good vs poor dietary diversity | 2.30 (1.45–3.64) | 2.32619 (1.46513–3.69331) | +0.02620 / +0.01513 / +0.05331 | 0 | 0 |

Closest means the smallest maximum absolute difference across the three components.

## Non-uniqueness and evidence

Fixing the number of stunted children in the Table 3 comparison category determines all four cells. The code enumerates 193 splits for family size (0–192 stunted in households of 1–4) and 105 for dietary diversity (93–197 stunted in the poor-diversity category). Each predictor has two boundary splits with a zero cell, which cannot yield a finite ordinary logistic coefficient and Wald interval. Each split is evaluated in both directions. [All enumerated allocations](allocations.csv)

The sole sensitivity witness has 81 stunted and 111 nonstunted children in households of 1–4, with 116 stunted and 93 nonstunted children in households of ≥5. It reproduces the family-size summary under the reverse reference direction within ±0.02. The dietary-diversity constraints rule out a simultaneous witness for both contrasts under either tolerance and the stated assumptions.

## Sensitivity to a shared analysis subset

This exploratory follow-up was motivated by the missing counts in Table 2. Suppose the two crude models used the same restricted sample. If one and two missing records on other variables are the only exclusions, their union removes two or three children. This scenario uses the footnote as a hypothetical rule. The discrepancy between the CD4 cells and that footnote remains unresolved.

Holding the Table 3 references fixed, I varied the retained event total and every retained predictor margin consistent with those exclusions. I then paired the qualifying splits at a common event count and refitted both crude models on a single integer table. No pair met ±0.005. Four pairs met ±0.02, two at N = 399 after excluding two stunted children and two at N = 398 after excluding three nonstunted children. For example, the first N = 399 table gives 1.702 (1.145–2.530) for family size and 2.286 (1.432–3.648) for dietary diversity. Each saved allocation preserves the two original predictor margins and 197 events among all 401 children.

[Paired fits](subset_fits.csv) and [one allocation for each pair](subset_witnesses.csv) show why the unknown analysis denominator matters. The subset assumptions are unconfirmed. No inference is made about other predictors or the full adjusted model.

## Reproduction and limitations

Run `Rscript --vanilla missingness.R` from this directory for both analyses or `Rscript --vanilla enumerate.R` for the full sample with base R (verified with R 4.5.2). Enumeration is deterministic and uses no seed. A grouped binomial `glm` independently verifies all qualifying allocations. In the output CSV, cell counts use the Table 3 level order through both fit directions, and `fitted_level` and `fitted_reference` identify the fitted contrast. [Full-sample code](enumerate.R) and [shared-subset code](missingness.R)

The conditional exclusions apply to the two assigned crude odds ratios and their intervals. Confirming the crude model denominators, interval construction and family-size coding would establish whether these are the authors’ fit conditions. The adjusted model was outside this pilot.
