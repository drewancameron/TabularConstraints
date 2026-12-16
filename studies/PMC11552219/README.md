# PMC11552219 · Orthostatic hypotension, Tables 2, 3 and 5

**Finding — Incompatible under the printed counts and coding.** Two treatment margins in Table 5 cover 239 of the stated 240 people. Three of the four crude triples fail even the wider bands. Independently, the four adjusted directions together are impossible for the specified ordinary logistic fit, even allowing the two unaccounted treatment entries to be filled or excluded.

## Inputs and analysis population

[PMC version 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11552219/#Tab5) and [publisher PDF pp. 4–5](https://pmc-oa-opendata.s3.amazonaws.com/PMC11552219.1/PMC11552219.1.pdf#page=4) agree on the tables. The [versions](../../screening/round3/versions.csv) and [notices](../../screening/round3/notices.csv) files show one version and no relevant notice. [STROBE supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC11552219.1/12877_2024_5519_MOESM1_ESM.docx) items 12b–d state that all cases were included with no missing values and mark interactions and sampling adjustments inapplicable. The [logged supplement checksum](../../screening/round3/supplements.csv) matched.

Methods pp. 2–3 describe consecutive convenience sampling of treated hypertensive patients aged ≥60. Of 250 approached, 240 responded. The outcome is measured orthostatic hypotension (OH), with or without symptoms, a fall of ≥20 mmHg systolic or ≥10 mmHg diastolic at three minutes standing from supine. Blood pressure (BP) control uses sitting BP below 140/90. The outcome count is 57 OH and 183 without OH. Results p. 5 name the four terms taken into the adjusted SPSS 20 model after bivariable screening at 0.20. See the [plan](analysis.md) and [Table 5 transcription](inputs.csv).

Each exposure is Yes versus No, with OH Yes first. The beta blocker (BB) crude reference is inferred from the blank No cell and adjusted 1.0 there. Assume an intercept, main effects for calcium channel blocker (CCB), toxic goiter, controlled BP and BB, independent unweighted logistic maximum likelihood and model-based 95% log-Wald intervals. The article does not spell out the CI calculation.

## Linked counts and missingness

- Table 2 p. 4 gives eight with toxic goiter, matching 5 + 3. Comorbidities can overlap. The 154 with controlled BP match 43 + 111. Both blocks give 57/183. The differing Table 1 sex, residence and education denominators do not define the model N because none is a final factor.
- The [CCB and BB margins](margins.csv) each give 27/119 versus 30/63, or 57/182. Both lack one noncase relative to the stated full analysis. Equal margins do not imply identical users.
- [Table 3 treatment counts](treatments.csv) give 22 on the listed triple, 101 on the three listed pairs and 118 in the five “alone” categories. The CCB-containing rows sum to 146, matching Table 5 users if these combinations are disjoint. The BB-alone count of two measures only one regimen. As exact mutually exclusive regimens the nine rows would require 241 patients. Further, single-class counts total 118 against 95 on one drug/tablet if classes correspond one-for-one to counted drugs. The drugs/tablets totals are 95, 115, 29 and 1 on one through four.
- Even allowing unlisted combinations, the four **non-BB alone** counts total 43 + 53 + 18 + 2 = 116. If “alone” denotes exclusive treatment, at most 240 − 116 = 124 could be BB users, below the 146 already counted. This last bound does not depend on how many tablets one class requires. The remaining checks allow arbitrary treatment overlap, so even relaxing Table 3 cannot remedy them.

## Joint check

Use exact counts. Printed half-width h is half the final unit shown for each OR and each limit. Wider half-width is max(h, min(0.02, 0.05x)) for target x. [Crude calculations](crude.csv) and [independent R calculations in both directions](directions.csv) include every endpoint. The table below uses the displayed denominators and calculated minus printed differences.

| Yes versus No, crude | Published OR (95% CI) | Calculated OR (95% CI) | Differences, OR / lower / upper | Result |
| --- | --- | --- | --- | --- |
| CCB | 0.476 (0.261–0.871) | 0.47647 (0.26072–0.87077) | +0.00047 / −0.00028 / −0.00023 | Printed |
| Toxic goiter | 0.173 (0.040–0.75) | 5.76923 (1.33416–24.94758) | +5.59623 / +1.29416 / +24.19758 | All miss wider |
| Controlled BP | 0.502 (0.256–0.983) | 1.99228 (1.01735–3.90148) | +1.49028 / +0.76135 / +2.91848 | All miss wider |
| BB | 0.501 (0.187–1.341) | 0.47647 (0.26072–0.87077) | −0.02453 / +0.07372 / −0.47023 | All miss wider |

Reversing the goiter and controlled-BP contrasts gives 0.17333 (0.04008–0.74954) and 0.50194 (0.25631–0.98295), both matching printing. CCB matches in its original direction. BB fails in both directions. A single reversal of the modeled outcome cannot explain all four rows.

### Adjusted sign certificate

Each [adjusted OR and its two endpoints](adjusted.csv) passes the individual log-Wald symmetry and information checks on its displayed cells. A common fit adds a stronger condition. Let η be the fitted linear predictor including the intercept, p its inverse logit, y the OH indicator and b the four slopes. The intercept and slope score equations imply

    sum((y − mean(y)) η) = sum((p − mean(p)) η) ≥ 0.

The inequality follows since p increases with η. Equivalently the right side is the sum of (pᵢ − pⱼ)(ηᵢ − ηⱼ) over unordered pairs divided by N. Multiplying the left side by N gives the sum over predictors of bⱼ × (M aⱼ − 57 cⱼ), where M is the number of noncases, aⱼ the cases exposed and cⱼ the noncases exposed.

The adjusted ORs **2.029, 0.133, 0.517 and 1.705** force signs +, −, −, + throughout the wider bands. The centred counts have signs −, +, +, −. Thus each of the four products is negative. No allocation with these margins can yield even the adjusted points under this model.

[Score calculations](scores.csv) verify this for all of the following margins, permitting independent positioning of the unaccounted entries and retaining all 57 cases.

| Sensitivity scenario | N | CCB and BB exposed noncases, each | Goiter and controlled-BP exposed noncases |
| --- | --- | --- | --- |
| Complete both absent entries | 240 | 119–120 | 3 and 111 |
| Exclude the same noncase for both | 239 | 119 | 2–3 and 110–111 |
| Exclude two different noncases | 238 | 118–119 | 1–3 and 109–111 |

All 44 combinations have negative upper bounds for the weighted sum. The missingness scenarios are hypothetical because the methods and supplement explicitly say complete. The sign argument concerns the four reported terms, their stated coding and the ordinary score equations. It does not depend on the CI method.

## Non-uniqueness and evidence

A separate [enumeration](possible_crude.csv) frees the treatment margins while retaining 57 cases and M = 181, 182 or 183 noncases. At each denominator it checks all 56 × (M − 1) positive integer splits for each crude triple. Zero cells cannot give these finite ordinary estimates. Only the observed 27/119 at N = 239 reproduces the CCB triple at printing. Only 50/171 at N = 240 reproduces the BB triple at printing in the displayed direction. Its complement is 7/12. At wider tolerance BB allows 50/169 at N = 238, 5/30 or 50/170 at N = 239, and 5/30 or 50/171 at N = 240. These conditional splits cannot represent simple completions of the printed BB counts.

The two margins of 27 users each permit 0–27 dual users among 57 OH cases in isolation. **No overlap survives the full assignment** at either tolerance. The enumeration supplies no replacement for Table 5.

## Reproduction and limitations

Run from this directory with Python 3 and base R. The checks and enumeration are deterministic.

```sh
python3 ../../batch/check.py PMC11552219
Rscript --vanilla verify.R
```

The count conflicts stand independently of regression coding. Clarifying the treatment cross-tabulations, intended treatment combinations and direction of the OH and predictor codes would be necessary to assess another interpretation.
