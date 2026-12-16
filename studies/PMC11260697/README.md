# PMC11260697 · Delayed care, Tables 1–4

**Finding — Incompatible at both tolerances under the ordinary log-Wald model.** The crude upper confidence limit for secondary or higher education is 2.47024 from the displayed counts, versus 2.40 reported. A common integer allocation reproduces all **59 other regression components** within the wider tolerance.

## Inputs and analysis population

[PMC version 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11260697/#T4) and the [publisher PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC11260697.1/PMC11260697.1.pdf#page=5) agree on Table 4. See [plan and links to the source cells](analysis.md), [transcription](inputs.csv), [PMC versions](../../screening/round3/versions.csv) and [notice review](../../screening/round3/notices.csv). No relevant notice was listed.

Methods pp. 2–3 describe consecutive recruitment among symptomatic patients, excluding critically ill and psychiatric patients. The cohort and Tables 1–4 pp. 4–5 give 507 participants. Table 2 sets the event at ≥7 days from symptom onset, 311 delayed and 196 early. The methods' two diagnostic counts 461 and 42 sum to 503, whereas Results p. 4 gives 461 and 46. The assigned comparisons do not use diagnostic method. Each of the seven [outcome margins](margins.csv) accounts for all 507. No later exclusion, imputation or different analysis N is specified.

The age, education, condom use, travel time, healthcare professional approach, community-based health insurance (CBHI) and distance totals in Tables 1–3 exactly reproduce Table 4. The oldest label is >35 in Table 1 and ≥35 in Table 4, both totaling 134. Use the Table 4 category without inferring which individuals were exactly 35. Table 3's extra entries 159, 120 and 32 beside the approach categories coincide with Table 4 delay counts. Treat explicit counts as authoritative over duplicate percentages. For example, caring staff have 159 delayed and 119 early, so the printed 49% early conflicts with 119/278 = 42.8%.

SPSS 25 binary logistic regression used forward selection following bivariable p ≤ 0.25. Assume the final seven displayed terms entered jointly as main effects with intercept, unweighted independent observations, maximum likelihood and model-based 95% log-Wald limits. The crude 1s and adjusted blanks identify references of age 15–24, no formal education, condom use, travel under 60 minutes, caring approach, CBHI nonmembership and distance under 10 km. The final selection path and interval algorithm are unspecified.

## Joint check

For each OR and each endpoint separately the printed half-width is half the last displayed unit h, here 0.005. The wider half-width max(h, min(0.02, 0.05x)) is 0.02 throughout. [Crude contrasts](crude.csv) depend only on the published counts. Six triples miss printing and only the education upper limit misses the wider rule. [Adjusted necessary checks](adjusted.csv) leave all ten rows open. [Independent refits](refits.csv) give every component and calculated minus printed discrepancy on [one synthetic table](fit_delay.csv).

| Table 4 contrast | Published OR (95% CI) | Calculated OR (95% CI) | Differences, OR / lower / upper | Result |
| --- | --- | --- | --- | --- |
| Secondary or higher, crude | 1.54 (0.96–2.40) | 1.54266 (0.96339–2.47024) | +0.00266 / +0.00339 / +0.07024 | Upper misses both |
| CBHI member, crude | 1.12 (0.77–1.59) | 1.10769 (0.77046–1.59253) | −0.01231 / +0.00046 / +0.00253 | Wider only |
| Secondary or higher, adjusted | 2.72 (1.55–4.74) | 2.70720 (1.54012–4.75868) | −0.01280 / −0.00988 / +0.01868 | Wider only |
| Neutral approach, adjusted | 2.04 (0.97–4.29) | 2.02408 (0.95062–4.30973) | −0.01592 / −0.01938 / +0.01973 | Wider only |

**A smaller analysis subset cannot resolve the education interval.** With 213/111 delayed/early versus 51/41 for no formal education the log-OR SE is √(1/213 + 1/111 + 1/51 + 1/41) = 0.240212. Deleting records can only increase this SE for finite fits. Even using the smallest permitted OR 1.52, the upper limit is at least 1.52 × exp(1.959964 × 0.240212) = 2.43396, above 2.42. This covers arbitrary deletions from those cells under the working model. A different CI construction requires separate confirmation.

## Non-uniqueness and evidence

With only that crude upper endpoint set aside, the largest adjusted discrepancy is 0.019728. The conditional reconstruction retains all published predictor and outcome counts.

| Conditional count among early presenters | Outer bounds | Attained integers | Evidence |
| --- | --- | --- | --- |
| Travel ≥60 minutes and distance ≥10 km | max(0, 6 + 18 − 196) to min(6, 18) | **0–6, every integer** | [Range](range.csv) and [allocations](reallocations.csv) |

Each vector gives delayed counts in [profile](fit_delay.csv) order. Subtract each from its pooled total for early counts. Integer optimisation holds these totals and each indicator's event count fixed, leaving likelihood and information unchanged. R independently expanded and refit all seven allocations. They describe conditional possibilities only.

## Reproduction and limitations

With Python 3, NumPy, SciPy and base R, run from here.

```sh
python3 ../../batch/check.py PMC11260697
Rscript --vanilla verify.R
```

To replay the successful path in a working copy, use the commands below. The [initial search](../../batch/search.py) tried seeds 111–150 for up to 140 iterations per start. The [closest initial table](best.csv) came from seed 115. [Refinement](anneal.py) used seed 821 with up to 1,800 iterations of single or paired exchanges within outcome and periodic restarts. [Reassignment](reallocate.py) solves for integer counts at each overlap.

```sh
python3 ../../batch/search.py PMC11260697 --seed 115 --starts 1
python3 anneal.py
python3 reallocate.py
Rscript --vanilla verify.R
```

Feasibility of the adjusted column alone at printed precision remains unresolved. The full exclusion uses the specified CI method. Confirmation of the crude education endpoint or interval method would distinguish the alternatives.
