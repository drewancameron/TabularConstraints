# PMC11054689 · Table 5 follow-up

**The adjusted points can coexist with the linked counts. The points and confidence limits together cannot coexist under either ordinary model-based log-Wald or conventional profile-likelihood intervals.** This conclusion holds at printed precision and at the wider tolerances. For weekly ad viewing, even the full sample of 471 is too small to put a conventional lower limit so close to the reported estimate, whatever the reference group.

## Inputs and population

The [publisher PDF, pp. 3–8](https://pmc-oa-opendata.s3.amazonaws.com/PMC11054689.1/PMC11054689.1.pdf#page=3) and [PMC XML v1](https://pmc-oa-opendata.s3.amazonaws.com/PMC11054689.1/PMC11054689.1.xml) agree on the linked counts and Table 5 targets in the [transcription](../inputs.csv). Methods §§2.1–2.4 describe an online convenience sample of adult social media users in Saudi Arabia, excluding people with medical restrictions requiring specific diets and excluding the 20-person pretest responses. The 471 analyzed responses include 375 self-reported unhealthy eating events and 96 healthy responses (§3.2, Figure 1). Every predictor block gives those totals. For the malformed village entry the unhealthy count 15 also follows from 16 total less 1 healthy.

| Table | Predictors | Table 5 reference groups |
|---|---|---|
| 1, p. 5 | Gender, location, activity | Female, village, high intensity |
| 2, p. 6 | Usual food source | Meal subscriptions |
| 4, p. 7 | Viewing, liking, increased appetite | No views last month, no likes last month, never |

Section 2.4 describes SPSS 23 binary logistic regression after bivariate screening. Table 5 on p. 8 gives adjusted estimates and 95% limits. Its footnote supplies no CI algorithm. No separate model denominator, imputation, weighting or further exclusions are specified. The [analysis record](analysis.md) assumes all seven factors jointly enter an ordinary unweighted main-effects logit with intercept and finite maximum likelihood estimates. For the full sample there is no residual missing category to allocate. The first three bounds below also cover any subset of the sample with the same category coding. No crude regression targets were given.

## Joint check of all 18 points and 36 endpoints

Apply inclusive ±0.005 on each OR-scale number, then separately ±max(0.005, min(0.02, 0.05 x)) around each x. A failure for one row excludes the whole fit. Counts below refer to rows excluded by each necessary condition separately, with overlap. Passing is inconclusive. [All bounds and row flags](bounds.csv) supplement the [original Wald midpoint check](../README.md).

| Assumptions for bound | Excluded triples, printed / wider | Excluded by width alone, printed / wider |
|---|---:|---:|
| Either method, reported category sizes as maxima | 8 / 8 | 7 / 6 |
| Either method, most favorable category pair in each factor | 4 / 4 | 1 / 1 |
| Either method, just N ≤ 471 | 3 / 3 | 0 / 0 |
| Wald, full outcome margins, minimum side distances only | 8 / 8 | 8 / 7 |
| Profile likelihood, full outcome margins | 10 / 10 | 9 / 8 |

For [weekly viewing versus none](https://pmc-oa-opendata.s3.amazonaws.com/PMC11054689.1/PMC11054689.1.pdf#page=7), Table 4 gives 98 unhealthy and 21 healthy versus 20 and 24. Table 5 gives **2.58 (2.19–4.73)**. Even allowing ±0.02 everywhere, the largest log distances from the point are log(2.60/2.17) = 0.18078 on the left and log(4.75/2.56) = 0.61814 on the right. Each must be at least 0.69163. The two largest ad-viewing groups, 221 and 119, would still require a total width of at least 0.89141 versus the most favorable 0.78342. Thus switching category labels alone cannot repair even the interval in isolation. Allowing *any* two disjoint groups drawn from 471 still requires at least 0.36124 on each side. The left distance alone requires at least 1,881 independent observations by this bound. That is a necessary minimum, with no claim that any such fit exists.

### Why the bounds apply

At the maximum likelihood fit, shift all logits for category 1 by t·n₀/(n₀+n₁) and for its reference by −t·n₁/(n₀+n₁), leaving other categories fixed. This is possible with the intercept and factor indicators. The contrast changes by t. The directional score starts at zero. Since every Bernoulli contribution has curvature p(1−p) ≤ 1/4, negative log-likelihood curvature along this path is at most 1/[4(1/n₀+1/n₁)]. Profiling the remaining coefficients can only reduce the likelihood loss. Thus twice the profile loss at t is at most t²/[4(1/n₀+1/n₁)]. Reaching the usual one-df 95% cutoff z², z = 1.959964, requires at least **2z√(1/n₀+1/n₁)** on each side. The same bound follows for Wald from the information at the maximum. This is at least 4z/√N, even allowing equal groups covering everyone. Dropping subjects cannot weaken the size bound.

With fixed outcomes y in a group of n the score gives Σpᵢ = y. Holding all other terms fixed, a uniform shift s costs at most n log(1 + (y/n)(exp(s)−1)) − ys in negative log likelihood by concavity of log. Add the two groups' bounds and minimize over shifts differing by t. This gives exactly the two-group marginal profile loss as an upper bound on the adjusted loss. Solving separately in each direction gives the full-margin profile radii 0.74821 and 0.77323 for weekly viewing. The analogous Wald radius is z√(1/98+1/21+1/20+1/24) = 0.75780.

In each check let [P₋, P₊] denote the permitted point band and L₋, U₊ the extreme allowable endpoints. For required distances hₗ, hᵤ the same point must belong to both [P₋, P₊] and [L₋ exp(hₗ), U₊ exp(−hᵤ)]. Empty intersection is a certificate of exclusion. A reversed second interval already excludes the limits alone.

## Point estimates alone and non-uniqueness

Dropping CI requirements yields multiple integer solutions. [Witness A](points_11054689.csv) and [witness B](points_11054690.csv) each match all 25 pairs of unhealthy and healthy counts and all 18 adjusted points to printed precision. Maximum OR errors are 0.00499763 and 0.00489575 respectively. Each CSV lists nonzero joint profiles with event and non-event counts. The [refits](refits.csv) give every point and both endpoints on each allocation with signed differences. These are synthetic examples. The full joint feasible set under either interval method is empty. No extrema of the point-only allocations are claimed.

| Weekly views, published 2.58 (2.19–4.73) | Synthetic OR (95% CI) | Signed differences, point / lower / upper | Result |
|---|---|---|---|
| A, Wald | 2.57650 (1.08052–6.14367) | −0.00350 / −1.10948 / +1.41367 | Point passes, both limits fail even ±0.02 |
| A, profile | 2.57650 (1.08313–6.19811) | −0.00350 / −1.10687 / +1.46811 | Same |
| B, Wald | 2.58136 (1.11968–5.95116) | +0.00136 / −1.07032 / +1.22116 | Same |
| B, profile | 2.58136 (1.12280–6.00593) | +0.00136 / −1.06720 / +1.27593 | Same |

No published joint table or skip rule ties likes to views. A and B allow positive likes with no views. In an additional sensitivity [witness C](points_11054691.csv) imposes a like-frequency category no higher than the viewing category, including zero likes with zero views. All 18 points pass the wider bands on C (maximum error 0.017449, against 0.0175 for the OR of 0.35). Printed precision under this extra restriction remains unresolved. The interval exclusions allow arbitrary overlap and therefore apply throughout.

## Reproduction and limitations

From this folder the saved files need only base R for [independent verification](verify.R). R rederives the bounds by shifting the groups' fitted event counts in opposite directions, checks each integer margin, expands all allocations, checks convergence, rank and score, and refits Wald and profile limits by direct constrained likelihood. Tested with R 4.5.2. Python 3.14 with NumPy 2.4.1 and SciPy 1.17.1 can regenerate the files.

```sh
Rscript --vanilla verify.R
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python3 bounds.py
python3 points.py 11054689
python3 points.py 11054690
python3 points.py 11054691 --ordered --steps 1800
Rscript --vanilla verify.R
```

[Search code](points.py) uses within-outcome swaps, ranked by a first-order update of the model score and accepted after a full Newton refit. When no single swap helps, pairs are proposed by nearest-neighbor search. Runs A and B stopped at steps 200 and 166 of 500. For C, a sorted start failed to converge and an initial printed-precision search stalled. A randomized feasible start targeting wider tolerances reached the bands at step 386 of 1,800. Numerical libraries can change search paths. The saved tables are the evidence of attainment. This is an optimization, with no posterior interpretation.

The exclusions depend on ordinary independent logistic likelihood or its model-based covariance and the indicated CI cutoffs. The exact analysis sample, design or weights, contrast definitions and original CI computation or output would be needed to address other methods. The analysis cannot identify the source of a discrepancy.
