# Maldives glycemic control · Tables 1–2

**An adjusted logistic model containing only the displayed age and marital-status terms is impossible on these margins**, even allowing ±0.02 on all four adjusted ORs. The published stepwise model may contain additional terms. The actual adjusted specification remains unresolved.

## Inputs and population

[Publisher article](https://link.springer.com/article/10.1186/s12889-024-18693-6) · [Table 2 PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC11047027.1/PMC11047027.1.pdf) · [Analysis plan](analysis.md) · [All inputs](inputs.csv)

Tables 1 and 2 give 173 participants with HbA1c >7% and 168 without. The [eight blocks](margins.csv) cover all 341 people. The age category sizes are 137, 145 and 59 with 57, 85 and 31 events. The single, married and ever-married rows contain 89, 144 and 108 people with 44, 84 and 45 events. Use the printed categories. No model-specific deletion or imputation is described.

## Fixed comparisons

Of 19 [crude ORs and intervals](crude.csv), 16 round as printed and all 19 pass the wider rule. The three misses beyond ±0.005 are small. Secondary versus tertiary education gives 0.974910 (0.426537–2.228297), reported as 0.98 (0.43–2.23), differences −0.005090, −0.003463 and −0.001703. The other misses involve living alone and with a child. Rounding in two stages could explain such differences.

## Joint adjusted check

Age 40–60 and ≥60 versus ≤40 have adjusted ORs of 3.35 and 1.65. Single and married versus ever married have 2.53 and 1.82. All [individual adjusted constraints](adjusted.csv) admit some point and Wald interval. The joint score equations exclude the displayed-only model before any interval constraints are needed.

For the pooled 3 × 3 counts nᵢⱼ, baseline odds t, and age and marital odds multipliers Aᵢ and Bⱼ, the fitted probabilities must equal tAᵢBⱼ / (1 + tAᵢBⱼ). In an ordinary finite maximum-likelihood fit, summing nᵢⱼ times these probabilities along each row and each column must reproduce the corresponding event count. This holds regardless of the distribution of events **inside** the pooled cells.

- [Integer search](enumerate.py) generates every possible first and third age row respecting column capacities. These rows fix the middle row. Intersecting the necessary baseline odds intervals and retaining nonnegative counts leaves 157,616 pairs. Of these, 8,000 survive all row score bounds and zero survive the column bounds. Intervals are rounded outwards.
- [Exact cross-check](certificate.py) splits positive baseline odds into [six intervals](certificate.csv). On each interval, monotonicity gives lower and upper probabilities for all nine cells using ±0.02 on each OR. The saved nonnegative weights on the twelve resulting inequalities, plus signed weights on the six totals, produce a contradiction. The weighted left side is at least 341 times its smallest cell coefficient, strictly above the weighted right side. All arithmetic in the checker is rational. This even excludes fractional allocations.

No unique allocation or range exists for this model. The argument does not cover extra predictors, interactions, different analysis populations, weighted fits or penalties. The paper discusses ten variables across several tables. The key clarification is the final term list and N for Table 2, including whether the other domains entered jointly.

## Reproduction

From the root run `python3 batch/check.py PMC11047027`, then `(cd studies/PMC11047027 && python3 enumerate.py && python3 certificate.py)`. The saved certificate requires only Python's standard library. Regeneration with `python3 certificate.py --generate` uses SciPy to find multipliers and rechecks them exactly.
