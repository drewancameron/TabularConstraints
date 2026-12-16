# Five in-depth table and regression checks

**The clearest candidate for a specific correction is the stroke-duration table. The advertising paper gives the clearest example of why to check confidence limits.** For stroke duration, a single table recovers the published crude results to their displayed precision even after withholding the descriptive duration counts. For advertising, all 18 adjusted point estimates can fit the counts simultaneously, but several confidence limits cannot.

Each of the five papers received a separate agent investigation. I checked the source figures and limiting cells, ran additional joint reconstructions, and reran the independent verification. These are follow-ups selected from the [original 20 investigations](README.md). None of the five complete sets of printed constraints passed under the working assumptions. The alternative fits below deliberately change or release named constraints. They cannot identify the authors’ actual data, code or intended corrections.

| Paper and main finding | What would resolve the remaining question |
| --- | --- |
| [Post-stroke depression](../studies/PMC11616239/followup/README.md) · The proposed duration counts **81 and 62** are uniquely recovered at printed precision. | Check the two outcome cells against the duration cross-tabulation used for Table 4. |
| [Food advertising](../studies/PMC11054689/followup/README.md) · **18/18 adjusted estimates** fit the counts. Their intervals fail under both Wald and profile likelihood. | Obtain the Table 5 coefficient, SE and interval output, including any weights or different denominator. |
| [Dietary non-adherence](../studies/PMC11628244/followup/README.md) · **No BMI allocation** with 260 events and 145 non-events fits the three crude estimates and six limits. | Verify the regression BMI cross-tabulation, category definitions and underweight upper limit. |
| [Postpartum depression](../studies/PMC11261082/followup/README.md) · **At most 19/21 crude results** fit any common sample up to 552 under the wider tolerance. | Check the EPDS cutoff, analytic records and reference groups for individual crude fits, especially support from partner and parents-in-law. |
| [Maternal dietary diversity](../studies/PMC11153174/followup/README.md) · **At most 216** can satisfy the reported autonomy definition, against 361 high. The adjusted regression is conditionally reproducible. | Obtain the scoring rule, the three item patterns by outcome and composite, and the original crude income and antenatal output. |

## What changed when we released constraints?

### 1. Stroke duration can be recovered two ways

[Tables 3 and 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC11616239.1/PMC11616239.1.pdf#page=7) give 394 participants and duration cells totaling 420. The first investigation kept the duration category totals. The new enumeration deliberately withheld all category totals, percentages and cells, keeping only 169 cases and 225 noncases. Among 350,363,328 positive tables, **31** reproduce both crude ORs at printed precision. Adding all four CI endpoints leaves **one**. Its case counts are 26, 81, 62 and its noncase counts are 56, 98, 71. These reproduce all three withheld totals and change just the two printed case counts 98 and 71.

The wider bands leave [543 possible tables](../studies/PMC11616239/followup/checks.csv) before reinstating the duration totals. Only the same table survives either restoring those totals or preserving the printed noncase column. It alone changes as few as two cells.

On that specific alternative, 20 crude and 20 adjusted ORs with all 80 confidence limits fit the wider bands together with the linked integer counts. The [additional reconstructions](../studies/PMC11616239/endpoints/README.md) establish every possible combination of unemployment and prior depression overlap. **All 240 pairs** from 0–23 cases crossed with 0–9 noncases remain possible. The unique duration correction conditional on the model coexists with completely undetermined overlap for those two predictors.

### 2. Food advertising separates the estimates from the intervals

Two different integer allocations reproduce every category-by-outcome count and all 18 adjusted estimates in [Table 5](https://www.mdpi.com/2072-6643/16/8/1215) at ±0.005, setting aside the CIs. A third respects a hypothetical restriction that liking frequency cannot exceed viewing frequency and passes the wider point bands.

For viewing advertisements one to three times per week versus no views, the adjusted OR is 2.58 (2.19–4.73). The two category sizes of 119 and 44 require at least 0.692 log units between the point and **each** confidence limit under both ordinary methods. The most favorable lower-side distance at wider tolerance is only 0.181. Even allowing arbitrary group sizes, the lower limit would require at least **1,881** independent observations by this bound. The paper has 471. The [proof and all 18 bounds](../studies/PMC11054689/followup/README.md) show eight rows fail by group sizes alone when considering points and endpoints together.

### 3. The BMI discrepancy survives dropping both BMI tables

The [dietary non-adherence article](https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2024.1484071/full) gives BMI group sizes 21, 208, 153, 23 in Table 2 and 108, 133, 102, 62 in Table 4. Even with all those sizes released, no table of 260 non-adherent and 145 adherent participants fits all nine crude BMI components under the model. Retaining only N = 405 leaves four tables at the wider tolerance, with 32, 32, 62 or 371 events. The underweight versus obesity comparison needs at least 55 people at this tolerance, or 46 even with a flat ±0.02, against 44 in Table 2.

Restoring Table 2 totals and 260/145 gives exactly [one split](../studies/PMC11628244/followup/one_released.csv) matching any eight components at wider tolerance, even across all BMI label permutations and both event directions. The underweight upper limit is 4.0059 versus 4.40. This isolates a useful value to check. It does not resolve the conflicting Table 4 cells or establish a whole-model fit.

### 4. A different depression cutoff explains one row only

The [published partner-support comparison](https://pmc-oa-opendata.s3.amazonaws.com/PMC11261082.1/PMC11261082.1.pdf#page=8) is 9.90 (5.45–17.97). The cases at the specified EPDS threshold of 10 give 21.15 (13.14–34.03). The [histogram](https://pmc-oa-opendata.s3.amazonaws.com/PMC11261082.1/gr1.jpg) appears to contain 63 women at scores ≥14. That is exactly the number required by the only split retaining the support group sizes and matching the printed triple. A nested allocation is possible, but the graph does not give support by score. The age CI excludes 63 cases as a common explanation.

Even freeing **all** predictor counts and the outcome split permits [at most 15 crude triples at printed precision and 19 at wider tolerance](../studies/PMC11261082/followup/coverage.csv). This includes all common subsets with N ≤ 552. At 176/376 the two unattainable wider results are partner and parents-in-law support. Different samples per row remain a distinct possibility. The [adjusted-only search](../studies/PMC11261082/joint/README.md) did not find a solution after 12 starts across two family codings. Its feasibility remains unresolved.

### 5. Maternal autonomy depends on the scoring rule

The [published rule](https://pmc-oa-opendata.s3.amazonaws.com/PMC11153174.1/PMC11153174.1.pdf#page=3) requires participating in all three decisions. The item totals are 389, 262, 216. Every all-three count from 0 through 216 can occur, excluding both 361 and a label-swapped 260. An alternative rule of at least two permits 123–433. The [questionnaire](https://pmc-oa-opendata.s3.amazonaws.com/PMC11153174.1/mmc1.docx) gives no scoring syntax.

If at least two sufficed, five [adjusted reconstructions](../studies/PMC11153174/joint/README.md) preserve the item totals, all tabulated predictor counts and all 14 adjusted Table 3 estimates and 28 limits at wider tolerance. With 361 high under that alternative, 0–117 could have participated in all three. The unreported crude OR comparing all three with everyone else has [6,695 finite positive values](../studies/PMC11153174/followup/pairs.csv) from 0.02286 to 1,376.19. Zero, infinity and an empty all-three group are possible too. Even its direction is unidentified.

The independent crude conflicts remain. The two income ORs must be 4.612 and 7.558 from the cells, against 1.61 and 2.56, although all four limits round correctly. One antenatal limit is 1.18574 versus 1.16. In addition, Results gives an adjusted education OR of 4.10, outside the range for 4.0 in Table 3 and the abstract even under the wider rule.

## Scope and rerun

Use the [study procedure](../PROCEDURE.md) and each paper's linked analysis record. Unless a branch says otherwise, the reconstruction assumes a common sample, independent unweighted logistic main effects with the displayed references, and 95% model-based Wald limits on the log scale. Each reported OR and both confidence limits must agree on the same allocation. The printed band is half a last-place unit. The wider band is the greater of that half-unit and min(0.02, 0.05 × reported value). Integer counts are exact. Where a percentage duplicates a count and disagrees, the conditional fits retain the count and flag the percentage separately. Specified alternatives, such as different scoring or withholding CIs, are diagnostic only.

The [PDF hashes](pdfs.csv) and [PMC versions and DOI records](sources.csv) identify the source versions. A further [PubMed record check](followup_sources.csv) on 16 December 2026 found no linked correction resolving these discrepancies. This cannot rule out unindexed updates.

Run in the project root with Python 3.10+, NumPy, SciPy, base R and a C++17 compiler available as `c++`.

```sh
python3 batch/verify_followup.py
```

The [offline verifier](verify_followup.py) reruns deterministic searches and independently refits saved allocations in temporary copies. It checks the resulting tables against the saved evidence. Success means the results above were reproduced. To repeat the stochastic searches, use the individual reports in working copies. The original 20-paper verification remains available through `python3 batch/reproduce.py`.
