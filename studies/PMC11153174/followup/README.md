# PMC11153174 · Which decision rule could yield 361 women with high autonomy?

**The published all-three rule is incompatible with the counts.** Only 216 women participated in the decision about family visits. At most 216 could have participated in all three decisions. The reported high group exceeds that bound by 145 women. Swapping high and low still leaves an excess of 44. No regression method can change that count constraint.

A hypothetical **at least two** rule allows the reported 361 women and the adjusted results at the wider tolerance. Under that rule the published summaries leave even the direction of the crude association for **all three versus everyone else** undetermined. The original crude results still fail.

## Inputs and analysis population

[Mekonen et al., Heliyon 10 (2024) e31735, §§2.3–2.5, p. 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC11153174.1/PMC11153174.1.pdf#page=3) assign one point for participation alone or jointly. Both §§2.3 and 2.4 require all three decisions for high autonomy. The [questionnaire, §IV](https://pmc-oa-opendata.s3.amazonaws.com/PMC11153174.1/mmc1.docx), asks three Yes/No questions. Its wording and Table 1 include husband/parents, while the methods also use husband/partner. I treated these as the same three items. The blank form supplies neither individual responses nor a composite coding key. The [data statement, p. 8](https://pmc-oa-opendata.s3.amazonaws.com/PMC11153174.1/PMC11153174.1.pdf#page=8), offers data upon reasonable request.

* [Table 1, p. 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC11153174.1/PMC11153174.1.pdf#page=4) gives participant/nonparticipant counts of **389/232** for own health (A), **262/359** for major purchases (B) and **216/405** for family visits (C). The composite is 361 high and 260 low.
* [Table 3, p. 6](https://pmc-oa-opendata.s3.amazonaws.com/PMC11153174.1/PMC11153174.1.pdf#page=6) gives 103 adequate and 258 inadequate dietary outcomes for high, 36 and 224 for low. Adequate means at least five of ten food groups in 24 hours. All eight predictor blocks have 139 events and 482 non-events. The [22 counts by outcome and regression targets](../inputs.csv) agree with the [XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC11153174.1/PMC11153174.1.xml). We use explicit counts wherever given, including where a duplicate percentage disagrees.
* Of 645 eligible pregnant women in six sampled clusters, 621 were included. The items and regression margins exhaust these 621. There are no displayed residuals to distribute. Assume one common sample without additional exclusions. The paper specifies binary logistic regression in SPSS 23. As in the [analysis record](analysis.md), assume unweighted main effects and model-based 95% log-Wald intervals. No separate fit denominator, imputation or variance correction is specified.

## Joint check

Each OR and both limits must pass together. For these rows the printed band is ±0.005 and the wider band is ±0.02 per component. Elsewhere the corresponding bands are half a last-place unit and the greater of that half-unit and min(0.02, 0.05 × reported value). Differences are calculated minus reported in point/lower/upper order.

| Contrast | Published OR (95% CI) | Calculation or refit | Differences | Result |
| --- | --- | --- | --- | --- |
| Crude displayed high vs low | 2.48 (1.63–3.78) | 2.48407 (1.63284–3.77904) | +0.00407 / +0.00284 / −0.00096 | Printed |
| Adjusted displayed high vs low, seed 1 | 2.82 (1.73–4.59) | 2.81402 (1.72069–4.60207) | −0.00598 / −0.00931 / +0.01207 | Wider only |
| Crude income 1,000–2,000 vs <1,000 ETB | 1.61 (2.81–7.58) | 4.61198 (2.80585–7.58072) | +3.00198 / −0.00415 / +0.00072 | Fails both |
| Crude income >2,000 vs <1,000 ETB | 2.56 (4.19–13.64) | 7.55818 (4.18716–13.64313) | +4.99818 / −0.00284 / +0.00313 | Fails both |
| Crude one antenatal visit vs none | 2.18 (1.16–4.02) | 2.18235 (1.18574–4.01661) | +0.00235 / +0.02574 / −0.00339 | Fails both |

The crude rows follow directly from fixed cells. Both income points appear below their own lower bounds in the PDF and XML. Each of the four income limits agrees at printed precision. Across [all component checks](regression.csv), six of 42 crude components miss at printed precision and these three still miss at the wider tolerance.

**Conditional adjusted check.** Every compatible item table can extend **any** adjusted allocation with the four displayed autonomy × outcome counts. Pair item patterns with existing records inside each of those four strata. This preserves every original predictor and outcome, so the adjusted design and fitted results are unchanged. The proof requires that the model use only the displayed composite and that there be no additional item-by-predictor constraints.

The [seed 1 extension](extended_match_1.csv) uses the positive minimum below with 361 high. I verified all ten [endpoint examples](endpoints.csv) on each of the [five adjusted matches](../joint/README.md) and refit once per original allocation with the composite reconstructed from items. All 42 adjusted components pass the wider band on each. The maximum non-intercept SE ranges from 0.64689 to 0.65464, rounding to 0.65. Seeds 1, 2, 4, 5 and 6 miss 31, 23, 22, 22 and 30 components respectively at printed precision. Printed compatibility of the adjusted column alone remains unresolved.

## Sharp integer bounds

| Rule for high | Every attained count | 361 high | 260 high if labels reversed |
| --- | --- | --- | --- |
| All three, as stated | 0–216 | Impossible | Impossible |
| Any of the three | 389–621 | Impossible | Impossible |
| At least two | 123–433 | Possible | Possible |

The smallest item bounds the intersection and the largest item bounds the union from below. Let H count women with at least two Yes responses. There are 867 Yes responses in total. At most 621 + 2H and at least 2H responses are possible, giving 123 ≤ H ≤ 433. [Integer tables](thresholds.csv) attain every integer in each row separately. Columns nABC encode the three participation indicators, so n101 means own health and family visits only.

For a fixed H and all-three count T, exactly H − T women have two Yes responses. If dᵢ of them lack item i with margin mᵢ, then mᵢ − H + dᵢ women have only that item. Thus each dᵢ must be at least max(0, H − mᵢ). These minima must sum to at most H − T. The count with no Yes responses is 621 + H + T − 867 and must be nonnegative. Those conditions suffice for 0 ≤ T ≤ H because any surplus in H − T can go to one dᵢ. This constructs [all attainable T values](conditional_counts.csv).

## Conditional crude OR for all three versus everyone else

With 361 high, at least 28 of the 389 health participants must be in the low group. The 361 high women already use at least 722 Yes responses. At most 867 − 28 − 722 = **117** third responses remain. With 260 high after exchanging the labels, the maximum is 216. In the swapped scenario the original printed low row is the group with at least two. The published regression contrast stays in the printed row order, so it compares fewer than two against at least two in that scenario.

Let a and b count adequate and inadequate outcomes among women participating in all three decisions. **Every integer pair** satisfying a + b = T and the indicated capacities is feasible. Place a and b in the two high outcome cells and fill the remaining slots with the other patterns in their respective composite groups. The synthetic OR is a(482 − b) / [b(139 − a)].

| Hypothetical group with at least two | All feasible pairs | Distinct positive finite ORs | Smallest positive OR at (a, b) | Largest finite OR at (a, b) |
| --- | --- | --- | --- | --- |
| Printed high, 361 | 0 ≤ a ≤ 103, 0 ≤ b ≤ 258, 0 ≤ T ≤ 117 | 6,695 | 61/2668 ≈ 0.02286 at (1, 116) | 49543/36 ≈ 1376.19 at (103, 1) |
| Printed low, 260 | 0 ≤ a ≤ 36, 0 ≤ b ≤ 224, 0 ≤ T ≤ 216 | 7,110 | 89/9890 ≈ 0.00900 at (1, 215) | 17316/103 ≈ 168.12 at (36, 1) |

The [exact sets](pairs.csv) are discrete. In both scenarios a = 0 and b > 0 gives zero, a > 0 and b = 0 gives positive infinity, and a = b = 0 leaves the comparison undefined. None of those cases permits a finite ordinary logistic coefficient and Wald interval. These are conditional synthetic comparisons. There is no feasible allocation for the full published constraints and no evidence here identifying the actual scoring rule.

## Reproduction and limitations

Run in this directory with Python 3 and base R, tested with 3.14.3 and 4.5.2.

```sh
python3 sources.py
python3 allocations.py
Rscript --vanilla verify.R
```

The optional [source check](sources.py) uses the cached article or downloads the exact PMC version. It retrieves the article-specific questionnaire unless passed its local path. The [integer enumeration](allocations.py) and [independent checks](verify.R) run offline and use no randomness. The prior [adjusted search](../joint/analysis.md) used six seeds. The bounds cover the requested counts and crude comparison, with no claim of exhaustive coverage of adjusted fits. The scoring syntax would identify the rule used. The all-three count in each dietary outcome group would identify the unreported crude comparison. A full table of item patterns by fitted category and outcome would allow both checks.
