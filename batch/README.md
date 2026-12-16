# Twenty detailed investigations · 16 December 2026

The [100-paper screening batch](../screening/calibration/README.md) yielded 20 candidates for joint reconstruction. Each received a numerical investigation. One paper required two outcome-specific analyses, giving 21 models. This was a targeted search for checkable papers in a 2024 open-access sample. The findings do not estimate error rates in any field.

**Two papers have verified joint reconstructions at the wider tolerance.** Another 17 have a conflict in at least one required constraint under the specified working assumptions. The remaining paper has a conditional exclusion for a two-predictor model whose specification needs confirmation. That distinction matters. A printed cell, a crude contrast, an interval convention and a fitted model can each account for a failed joint check. Several adjusted columns can be reproduced even where the complete assignment is impossible.

| First decisive evidence at the wider tolerance | Papers | Interpretation |
| --- | ---: | --- |
| Crude comparison or necessary adjusted interval condition fails | 15 | Includes both small display differences and large disagreements. Some also have conflicting counts. |
| Linked counts disagree despite passing the above conditions | 2 | Separate fits to the regression table alone succeeded in both. |
| Final adjustment set ambiguous | 1 | The two displayed predictors alone cannot generate the estimates. Extra terms could change that conclusion. |
| One or more verified joint allocations | 2 | All modeled counts, assigned estimates and both endpoints fit simultaneously. Printed precision remains unresolved. |

The [model-level calculations](checks.csv) cover **287 crude and 269 adjusted contrasts with 1,112 confidence limits**. R independently refit the crude contrasts. A separate linear-program check verified each necessary adjusted interval condition. Under the wider rule, 45 crude triples and 31 adjusted triples failed these checks. Under ordinary printed rounding the counts were 109 and 52. These are overlapping, dependent constraints. Passing the row checks alone cannot establish a common allocation.

## Where to start reviewing

The [five in-depth follow-ups](followup.md) revisit post-stroke depression, postpartum depression, food advertising, dietary non-adherence and maternal dietary diversity. They test which results survive recoding or relaxing selected constraints. The original screening counts and classifications above remain unchanged.

1. **[Post-stroke depression](../studies/PMC11616239/README.md)** gives a particularly informative recovery. The [published Table 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC11616239.1/PMC11616239.1.pdf#page=7) counts 420 people in the duration rows against a total of 394. Exactly one of 10,041 splits of Table 3 totals reproduces the two crude duration ORs and their four limits. Substituting 81 and 62 for 98 and 71 in the event column then permits all 20 crude and 20 adjusted results and their limits to fit within tolerance. The two inferred numbers remain hypothetical.
2. **[Postpartum depression](../studies/PMC11261082/README.md)** gives a missingness example. The [partner-support cells](https://pmc.ncbi.nlm.nih.gov/articles/PMC11261082/#tbl3) imply a crude OR of 21.15 against 9.90 reported. Even allowing arbitrary deletions, no common subset can reproduce the partner-support triple and the age interval under the ordinary Wald model. Different variable-specific subsets remain a separate possibility.
3. **[Student anxiety](../studies/PMC10820830/README.md)** demonstrates non-uniqueness. Among 193 cases there were 117 women and 98 food-insecure students. Every integer from 22 to 98 for their overlap remains possible while all nine adjusted ORs and 18 confidence limits match at the wider tolerance. The extremes are synthetic possibilities.
4. **[Maternal dietary diversity](../studies/PMC11153174/README.md)** illustrates the value of checking both endpoints. Two income rows give crude estimates of 1.61 and 2.56 below their printed lower limits. The counts yield 4.61 and 7.56, with both pairs of confidence limits matching at printed precision.

## All paper reports

The links below lead to the individual plans, transcriptions, results and reproduction commands. Each numerical conclusion is conditional on the sample, coding, design and interval method described in its report.

| Topic query | Paper and assigned model | Main result and narrower checks |
| --- | --- | --- |
| Epidemiology | [Metabolic syndrome](../studies/PMC11676556/README.md) | Crude estimates are sensitive to truncation. Supplementary data reproduce the counts. Including education improves the adjusted fit, with one lower limit still discrepant under mixed rounding. |
| Epidemiology | [Episiotomy](../studies/PMC11104620/README.md) | Birth-weight crude results disagree with the cells. Supplementary data support those cells. The adjusted column alone admits a wider-band reconstruction. |
| Epidemiology | [Burnout among nurses](../studies/PMC11682220/README.md) | One crude limit misses its wider boundary by 0.000516. An exploratory uniform ±0.02 gives full regression fits on the integer counts. A duplicate percentage still differs. |
| Epidemiology | [Glycemic control](../studies/PMC11047027/README.md) | An exact certificate excludes the displayed two-factor model. The final stepwise terms need confirmation. |
| Epidemiology | [Childhood iron deficiency](../studies/PMC10927344/README.md) | Sex totals and several crude results disagree. All nine adjusted results can hold on the narrower Table 3 margins. |
| Epidemiology | [Intestinal parasites](../studies/PMC11581797/README.md) | Duration counts imply 2.42 against 4.23, which exceeds the printed upper limit. The adjusted-only search remains unresolved. |
| Epidemiology | [Current syphilis](../studies/PMC11220119/README.md) | Tables 1 and 2 disagree. Table 2 alone has verified fits for all 30 contrasts. |
| Nutrition | [Maternal dietary diversity](../studies/PMC11153174/README.md) | Income estimates disagree with their cells. The stated autonomy definition also conflicts with item totals. |
| Nutrition | [Student anxiety](../studies/PMC10820830/README.md) | Verified joint fit. A single allocation misses no reported component by more than 0.004583. |
| Nutrition | [Street vendor hygiene](../studies/PMC11665452/README.md) | Descriptive tables and Table 5 give different numbers with good hygiene and knowledge. Table 5 alone admits a joint reconstruction. |
| Nutrition | [Dietary non-adherence](../studies/PMC11628244/README.md) | BMI totals disagree. Even reallocating events within the descriptive BMI totals fails to recover all three crude results. |
| Nutrition | [Mother–child malnutrition](../studies/PMC10912183/README.md) | Dietary diversity totals are reversed across tables. Eight adjusted intervals fail the log-Wald conditions. |
| Social science | [Eating and food advertising](../studies/PMC11054689/README.md) | Ten adjusted intervals fail necessary conditions. Six are too narrow even using only category sizes. |
| Psychology | [Depression and anxiety](../studies/PMC10836403/README.md) | Two depression blocks exceed sample size. Anxiety counts agree, but the income interval is reversed and five adjusted triples fail. |
| Psychology | [Police burnout](../studies/PMC11074469/README.md) | Work–family counts are reversed. All crude triples match. One adjusted interval fails even using corrected stress definitions. |
| Psychology | [Post-stroke depression](../studies/PMC11616239/README.md) | Two duration cells conflict. The unique alternative split permits verified joint fits. |
| Psychology | [Postpartum depression](../studies/PMC11261082/README.md) | The partner-support discrepancy persists when combined with the age interval on any common subset. |
| Psychology | [Urban antenatal depression](../studies/PMC11581861/README.md) | Three crude and five adjusted triples fail. One adjusted estimate exceeds its upper limit. |
| Psychology | [Antenatal depression in Afghanistan](../studies/PMC11069254/README.md) | Verified joint fit. Among noncases, every overlap from zero to eight between older age and recent trauma is attainable. |
| Psychology | [ART clinic depression](../studies/PMC10796940/README.md) | One crude OR is 1.07259 versus 1.10, with both limits matching. All 30 adjusted components fit on the exact margins. |

## Scope, sources and method

Three detailed agents each handled five papers. The coordinating agent handled five, ran the common checks and cross-checked the saved evidence. No fast triage was used to assign numerical work. See the [shortlist](../screening/calibration/shortlist.csv) for the pre-existing assignments.

[Source records](sources.csv) link each PMCID to the Crossref DOI, registered publisher link, archived XML checksum, available PMC XML versions and notices. [Publisher PDFs held by PMC](pdfs.csv) supply a second rendering. Only version 1 was listed for each article at retrieval. The [police burnout corrigendum](https://pmc.ncbi.nlm.nih.gov/articles/PMC12199277/) was incorporated. Version checks use the archives and DOI update metadata. Individual publisher sites may have later changes that are absent there. Recheck the live record and request the relevant model details before any external claim.

Each study has its own `analysis.md`, `inputs.csv`, `margins.csv`, `crude.csv`, `adjusted.csv` and `README.md`. A reference flag of 1 marks the comparison group. Cases denote the modeled event, controls its complement. Empty estimates indicate a reference or an unreported quantity. Exact modeled counts take precedence over redundant percentages in count-based branches. Where counts are unavailable, a rounded percentage constrains possible integers. Reports separate duplicate-percentage conflicts, unreported exclusions, alternative references, narrower fits and hypothetical replacements. No search overwrites the original source cells.

For each printed OR or endpoint x, h is half a unit in the last shown place, retaining trailing zeros. The second half-width is max(h, min(0.02, 0.05 × x)). These study choices allow modest discrepancies while limiting relative changes near zero. All assigned targets must pass individually on one allocation. A uniform ±0.02, truncation and corrections to cells are exploratory when explicitly invoked. The [general procedure](../PROCEDURE.md) describes other designs and missingness rules.

### Why a negative result can be decisive

The working model is ordinary unweighted logistic regression with main effects, an intercept, a finite maximum likelihood estimate and model-based 95% log-Wald intervals. The reported software alone does not establish all those details. Survey, clustered, penalized or alternative interval methods could change conclusions that rely on them.

- Fixed event-by-level counts fix the unweighted crude OR and its conventional interval. No coupling with other predictors can change them.
- For an adjusted OR let b be the log OR, s its standard error and z the normal 97.5th percentile. The allowable bands must simultaneously contain exp(b), exp(b − zs) and exp(b + zs).
- An ordinary category coefficient also constrains s. The score makes the sum of fitted probabilities in each level equal its event count. By concavity, the sum of p(1 − p) is at most cases × controls / level size. Parameterizing this factor by separate level intercepts gives diagonal information for the levels with other coefficients fixed. Estimating other coefficients can only increase the variance of a contrast. Thus s is at least the square root of the sum of the four reciprocal cell counts for the contrasted levels. This requires those level indicators, the common margins and the ordinary model.
- [The Python checks](check.py) project the three interval constraints onto b with and without this floor. If the reported minimum exceeds the maximum, the interval is empty. [Separate linear programs](independent.py) verify each decision. An open row still needs a joint fit. Contradictions across tables and the two-predictor score certificate are additional checks outside these row counts.

### Variability across compatible allocations

For fixed predictors the ordinary logistic likelihood depends on profile totals and the vector of case totals for the design columns. Reassigning cases while preserving both leaves the estimates and model-based intervals unchanged. Integer optimization can use this to vary an overlap. If every integer between the marginal bounds has a verified allocation, the full one-dimensional range is established. Other reported ranges are attained values only. These are feasibility examples without probabilities or claims about the authors' underlying records.

## Reproduction

From the project root run the offline verification with Python 3, NumPy, SciPy with MILP support and base R.

```sh
python3 batch/reproduce.py
```

This recalculates the 21 models' row checks, verifies them independently, runs the study-specific R checks, verifies the saved reconstructions and checks the exact exclusion certificate. It uses the saved transcriptions and examples. Individual reports give commands to regenerate enumeration results or searches. The optional source checks use `python3 screening/calibrate.py` then `python3 batch/sources.py`. Cached source copies are ignored by version control. Reconcile changed hashes before proceeding. `python3 batch/extract.py` recreates the Maldives, Uganda and Myanmar inputs from the XML.

To regenerate the three searches implemented together, use a working copy. Save the original examples as numerical libraries can affect a search path.

```sh
for id in PMC10820830 PMC11069254 PMC10927344
do
  python3 batch/search.py "$id" --starts 40
done
python3 batch/extend.py
python3 batch/tighten.py
python3 batch/range.py
Rscript --vanilla batch/verify.R
```

[Search](search.py) starts at seed 111, stops after three wider-band hits or 40 starts and allows at most 140 iterations per start. Derivatives of the fit rank single and paired within-outcome swaps. Only actual refits decide acceptance. [Additional starts](extend.py) hold selected intersections fixed for up to 12 trials per target. [Refinement](tighten.py) tries successively narrower widths down to printing. [Integer reassignment](range.py) saves one count vector for each attained intersection. The pool identifier names a profile file. Read the case vector in that file's row order and subtract it from pooled row totals for controls. [Independent R verification](verify.R) expands all reassigned profiles, confirms the margins and refits the models. Each row in `refits.csv` identifies its common allocation and reports calculated minus printed differences. Failed or unstable searches are never used as exclusions.
