# Worked example · Akhtar et al. (2025)

**Finding.** The four regression contrasts in Figure 2 are compatible with the corresponding margins in Table 1 under the model below. The published numbers leave the direction of an unreported adjusted smoking comparison undetermined.

## Inputs and choices

The source is [Akhtar et al., *Vaccines* 13, 407](https://doi.org/10.3390/vaccines13040407). See [Methods §2.5 and Table 1, pp. 5–7](https://www.mdpi.com/2076-393X/13/4/407/pdf?version=1744635494#page=5) and the [publisher's Figure 2](https://mdpi-res.com/d_attachment/vaccines/vaccines-13-00407/article_deploy/html/images/vaccines-13-00407-g002.png). The inputs are [outcome-specific counts](margins.csv) and [reported estimates and limits](figure2.csv). The reference column is inferred. Only the four variables entering this comparison are included.

The matched sample has 4,452 cardiovascular admissions (cases) and 4,452 gastrointestinal admissions (controls). The paper describes matching on age group and sex followed by logistic regression. I used the supplied example's ordinary unconditional model with an intercept and categorical main effects for vaccination, BMI, smoking and income. I used model-based, two-sided 95% Wald limits on the log-odds scale. The matching step is taken as given. The counts do not encode pairs. These results are conditional on the specification and do not address a conditional or cluster-adjusted fit.

All eight point estimates and all sixteen CI endpoints must be within 0.005 of their printed values. The adjusted vaccination target is **0.15**, as printed in the figure. The earlier approximate fit of 0.16 was a search result.

### Which records enter the model?

Table 1 flags smoking and income as incomplete. Section 2.5 describes a reporting threshold for missing values but does not specify their treatment in the regression. Subtracting the displayed counts gives the following.

| Variable | Missing cases | Missing controls |
| --- | ---: | ---: |
| Vaccination | 0 | 0 |
| BMI | 0 | 0 |
| Smoking | 5 | 0 |
| Income | 232 | 0 |

The 717 cases and 569 controls who declined to report income form a recorded response category. They are separate from the 232 omitted cases.

For the crude fits I used each variable's observed categories. For the adjusted fit I assumed complete cases. If k cases lack both income and smoking, 237 − k cases are excluded. The analysis therefore contains 4,215 + k cases and 4,452 controls. **Every k from 0 through 5 has a matching table**, so the printed results allow every analysis N from 8,667 through 8,672 under this rule. The full synthetic table retains the incomplete rows and their observed categories.

The supplied code instead fits separate missing levels. Both missing indicators occur exclusively among cases. Raising their coefficients without bound improves the likelihood for those rows while leaving the other rows unchanged. In this additive model the limiting likelihood for the ordinary coefficients is the complete-case likelihood. The missing-level coefficients have no finite maximum likelihood estimate. This argument depends on the zero control counts and does not generalize to arbitrary missing categories. The true analysis rule remains unknown.

## Direct checks

Among the observed single references and the pooled alternatives compared in [crude.csv](results/crude.csv), the following choices reproduce the printed crude estimates and their limits.

| Contrast | Crude OR (95% CI) | Adjusted target (95% CI) |
| --- | ---: | ---: |
| Vaccinated vs unvaccinated | 0.32 (0.29–0.35) | 0.15 (0.13–0.17) |
| BMI above 30 vs below 25 | 4.41 (3.76–5.18) | 6.14 (5.06–7.45) |
| Current vs former smoker | 1.15 (0.97–1.36) | 1.18 (0.95–1.48) |
| Income below vs above AUD 70,000 | 1.80 (1.62–2.00) | 7.48 (6.45–8.68) |

Changing the reference changes the question. The observed counts give (308 × 1894)/(332 × 2338) = **0.752** for current versus never smokers. They give **11.18** for BMI above 30 versus 25–30. Neither calculation uses a reconstructed joint table.

## How far can the allocation vary?

**A full range for one count.** Of 4,452 cases, 1,467 were vaccinated and 308 currently smoked. Their intersection must lie between max(0, 1467 + 308 − 4452) = 0 and min(1467, 308) = 308. For each integer in that range I fixed the intersection, shuffled the remaining labels within outcome groups and sought a simultaneous match. [The 309 saved tables](results/vaccinated_current.csv.gz) cover every integer. Each was refitted twice, first as grouped binomial counts and then as 8,904 individual rows with complete-case selection. The largest absolute discrepancy across the adjusted targets was below 0.005.

The [six overlap tables](results/overlap.csv.gz) establish a second full range. These are separate searches. They make no claim about every combination of the two counts, or the number or relative likelihood of joint tables.

**Unreported contrasts.** I fixed the missingness overlap at zero and deliberately sought four values of the never-versus-current comparison. All four [synthetic tables](results/contrasts.csv) have N = 8,667 in the fit and reproduce the published summaries. The following are calculated from the same fitted coefficients in each row.

| Never vs current smoker | Never vs former smoker | BMI above 30 vs 25–30 | Income declined vs above AUD 70,000 |
| ---: | ---: | ---: | ---: |
| 0.50 | 0.59 | 29.20 | 5.73 |
| 1.00 | 1.19 | 20.22 | 6.04 |
| 2.16 | 2.56 | 21.34 | 5.90 |
| 6.00 | 7.10 | 52.31 | 6.25 |

These are selected examples. They establish that even the direction of the first comparison can change. They give neither global extrema nor estimates of the authors' unpublished coefficients. The [full fits](results/contrast_fits.csv) mark the contrasts constrained by Figure 2. The 1.00 entry is 1.00067 before rounding.

## Why a sampler alone could mislead here

The [demonstration](sampler.R) starts four chains at counts 0, 100, 200 and 308. Each uses 4,000 proposals with the exchangeable allocation prior and a hard joint tolerance. Under ±0.005 the chains visited 0–5, 96–101, 195–200 and 304–308 respectively. Under ±0.02 they visited 0–18, 100–106, 179–200 and 282–308. After discarding the first 1,000 iterations, rank-based R-hat for this count was about 4.18 and 4.58 respectively. The chains have poor overlap. No posterior frequencies are inferred.

## Reproduce from the project root

```sh
# Verify saved counts and regenerate crude.csv and contrast_fits.csv
Rscript --vanilla studies/akhtar_2025/check.R

# Optional demonstration of poor mixing
Rscript --vanilla studies/akhtar_2025/sampler.R

# Rebuild synthetic tables from the two inputs, then verify them
Rscript --vanilla studies/akhtar_2025/generate.R
Rscript --vanilla studies/akhtar_2025/contrasts.R
Rscript --vanilla studies/akhtar_2025/check.R
```

The generator tries seeds 1–12 in order with up to 900 search iterations per attempt and records the successful seed. During verification one candidate crossed the ±0.005 threshold by 0.00000023 in the individual fit. The count searches therefore select examples with grouped discrepancies below 0.00498 to allow for numerical variation in the final iteration. Both fits must pass the original ±0.005 check. Each value of `k` or `probe` identifies one table of 96 profiles. Read compressed files with `read.csv()`. The sampler uses seeds 700 plus each starting count. Verified with R 4.5.2 and optional `posterior` 1.7.0 for sampling diagnostics. Search paths can vary with numerical libraries.
