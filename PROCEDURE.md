# Checking a table against a fitted model

The unit of analysis is an assigned table–model combination. A **witness** is an explicit allocation satisfying all its constraints. One witness proves compatibility under the recorded assumptions. Two witnesses that disagree on a quantity show that the constraints do not determine that quantity.

## 1. Establish what must match

Record the source version, page, table cells, figure rows and relevant methods. Identify the unit being counted, outcome direction, time point, subgroup, matching or sampling scheme, reference categories, covariates, interactions, weights, estimation method, confidence level and interval construction. Label each item as stated, derived or assumed. Use the numeric cut points where labels are ambiguous.

Identify which rows share the same underlying sample and which models use different subsets. A candidate must reproduce all linked outputs together, applying each model's own selection rule. If cohorts cannot be linked, check them separately. A conditional regression on matched sets needs the pairing structure or a reconstruction that also varies the allowed pairings.

Represent the unknowns as nonnegative integer counts by joint profile, outcome and any necessary stratum. Each published count fixes a sum of cells. Include cross-tabulations and forbidden combinations when supplied. A zero count, a suppressed cell and an unreported category convey different information. For rounded percentages, enumerate integers compatible with their denominators and displayed precision. Do not coerce weights or overlapping multiple responses into mutually exclusive person counts.

## 2. Trace missingness from the table into each fit

1. Find the group totals and the denominator of each relevant row. Read the table notes, sample flow, model-specific N and events, missing-data methods and relevant supplement. Look for restrictions applied after tabulation. Record the exact wording or location supporting each rule.
2. For exhaustive, mutually exclusive levels, subtract their sum from the group total. Keep any residual as an explicit unknown category in the full table. Check whether it denotes missing, ineligible, suppressed or unlisted observations. Keep responses such as “prefer not to answer” distinct unless the authors combine them.
3. Give each candidate a joint missingness pattern. Within a group of size N, let m_j be the missing count for required variable j. With only those margins known, the number of complete records lies between **max(0, N − Σm_j)** and **N − max(m_j)**. For two variables their overlap ranges from max(0, m₁ + m₂ − N) to min(m₁, m₂). Use known overlaps, analysis N and outcome counts to narrow these ranges. Retain variation in which observed categories the excluded rows occupy.
4. Apply the reported rule to each candidate. Recompute the included counts, events and any pair or cluster exclusions. Preserve the original table including the excluded rows. Univariate fits may use all records observed on each variable while the adjusted fit uses their intersection.

| Evidence in the paper | Reconstruction rule |
| --- | --- |
| Complete-case analysis | Exclude the union of missing rows for the variables in that fit. If whole pairs are excluded, enforce that at pair level. |
| Available records per analysis | Build a mask for each analysis on the common underlying allocation. |
| Missing category or indicator | Reproduce the stated coding. Check for an empty outcome cell, separation and loss of rank before interpreting a coefficient. |
| Imputation | Preserve observed cells and missing flags. Vary only allowed fills. For multiple imputation reproduce the pooling of coefficients and within- and between-imputation variances on the analysis scale. A single filled table cannot generally recover a pooled CI. |
| Weighting or likelihood handling incomplete data | Reproduce the specified weights or likelihood. If required inputs are unavailable, mark that branch unresolved. |
| Unspecified handling | Separate defensible scenarios supported by the paper. Report conditional conclusions and identify information that would distinguish the scenarios. |

The omission of missing rows from a display gives no regression exclusion rule by itself. Never assume independence of missing flags or assign all missing values to one arbitrary overlap.

## 3. Calculate what the margins already determine

Where applicable, compute the crude contrasts directly. For two levels with case/control counts (a,b) and (c,d), the OR is ad/(bc). Under ordinary independent-observation logistic regression the log OR has Wald SE √(1/a + 1/b + 1/c + 1/d). Use the paper's own interval method where specified. With a zero cell, investigate estimability under that method.

If the reference is unstated, compare every defensible reference and any relevant pooled alternative using the estimate and CI. Retain all compatible codings. Use direct calculations only where the table and model actually share the needed counts. If exclusions change those counts, repeat the calculation inside the allocation search.

## 4. Define the match before searching

For each published estimate and each confidence limit, record the scale, printed precision, target and allowed discrepancy. Keep exact counts fixed. Use simultaneous, componentwise comparisons, so a small average error cannot conceal one missed endpoint.

- **Printed precision.** Start with half a unit in the last displayed place for conventional rounding. The code includes both boundaries conservatively. Resolve ties by the publisher's convention if consequential.
- **Numerical sensitivity.** Predeclare a sensible wider band where justified by reporting precision or numerical variation. A value printed as 3.44 might admit 3.42 through 3.46 under ±0.02. This is wider than ordinary rounding. Choose widths separately for different scales, estimates and limits. A common absolute width may be too permissive near zero.
- **Interpretation.** A confidence interval is itself constrained output. An estimate merely lying inside that interval does not reproduce it. Do not use its width as the numerical tolerance. Record actual discrepancies for the best or qualifying fits and identify which band each meets.

## 5. Search and characterize the feasible allocations

Start with an integer table satisfying the margins. A useful move exchanges one class label between two objects in the same outcome and stratum. Check every extra constraint after moves or design moves that preserve it. Refitting on grouped counts can be much faster when all records in a profile share the same model inputs. Verify final candidates with an independent fit.

Choose the method to suit the size of the problem.

- **Enumeration or certified bounds.** For small problems enumerate unique count tables. For larger ones, mathematical bounds or a solver with a verifiable certificate may suffice. Retain unresolved numerical fits separately.
- **Search.** Use several starts and move sizes. A loss function guides the search. The final decision always uses the componentwise criteria. Save the closest misses and where they fail.
- **Range of a count.** Derive the outer bounds from the margins, fix the count in turn and search over everything else. Witnesses at both outer bounds prove sharp endpoints. Verify interior integers separately if claiming no gaps. Distinct one-dimensional ranges need not form a feasible Cartesian product.
- **Range of an unreported contrast.** Compute it from each common fit, then deliberately seek smaller and larger values, including both sides of a meaningful threshold. Keep exploratory targets separate from published constraints. Without a proof, give attained values and any outer bounds separately.
- **Discrete MCMC.** When exhaustive coverage is impractical, specify the prior over allocations, the observation model for reported summaries and a reversible transition. Run dispersed chains and examine traces, movement, effective sample sizes and between-chain agreement for the quantities of interest. Hard constraints can disconnect the state space. Reassess moves and priors if necessary. Report no posterior probabilities from poorly mixed chains. A posterior interval describes mass under those assumptions and cannot certify feasibility endpoints.

### Shortcuts for categorical logistic models

For an ordinary unweighted main-effects logit with an intercept, the outcome-by-level margins fix the vector X′y of case totals. The remaining information for the likelihood is the **pooled count of each predictor profile**. Two allocations with the same pooled counts and the same X′y have identical likelihoods, fitted estimates and model-based covariance. Enumerate the pooled tables first if convenient. Verify that each retained table can actually be split into the two outcome groups with every linked count preserved. Varying that split is often an efficient way to range an unreported overlap. The [social isolation example](studies/PMC11518758/README.md) has one compatible pool and 158 splits.

At a finite maximum likelihood fit the predicted case totals must also match the observed totals overall and within each modeled level. Bounds on those totals over the allowed coefficient intervals can sometimes exclude every allocation, as in the [breastfeeding example](studies/PMC11574394/README.md). These equations depend on the specified model, including all terms and analysis masks.

Check the variance and sampling design before pooling. For an individual Huber–White sandwich, changing the case split can change the variance even with fixed pooled counts. The [resident burnout example](studies/PMC11524500/README.md) enumerates those splits and retains the individual score contributions. For a pair-conditioned likelihood, keep or bound the within-pair differences, as in the [initial treatment example](studies/PMC10920864/README.md). A stepwise selection label alone does not identify whether pairs entered the likelihood.

## 6. State the narrowest supported conclusion

| Evidence | Permitted conclusion |
| --- | --- |
| A verified witness | Compatible at the specified precision under that scenario |
| A witness only at wider tolerance | Compatible within that tolerance. State whether printed precision remains unresolved or has been excluded. |
| Different witnesses | Non-unique. Report what varies and what is proved invariant. |
| Exhaustive exclusion or a valid mathematical contradiction | Incompatible under the named constraints and tolerance |
| No witness, interrupted enumeration, unstable fits or missing essential information | Unresolved. Describe the limiting detail or search budget. |

Before claiming incompatibility, recheck transcription, reference levels, analysis populations, missingness and CI conventions. An exclusion for one coding cannot rule out other defensible interpretations. The conclusion concerns the specified numerical outputs only.
