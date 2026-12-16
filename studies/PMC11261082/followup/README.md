# Myanmar postpartum depression · Could a different sample or outcome explain Table 4?

**Incompatible under ordinary unweighted logistic regression with log-Wald intervals.** No single split into cases and noncases, even with any sample size up to 552 and every binary predictor freely recoded, can give all 21 crude odds ratios and their 42 confidence limits. At most **19 of the 21** can coexist within ±0.02. The partner-support row alone has an interesting possible explanation. An EPDS threshold of 14 can reproduce all three printed numbers while preserving the published support counts at the stated threshold of 10. That explanation cannot apply to the whole column.

## Inputs and analysis population

Wyunn et al., *Heliyon* 10 (2024), e33425. I checked [the PDF, pp. 2–8](https://pmc-oa-opendata.s3.amazonaws.com/PMC11261082.1/PMC11261082.1.pdf#page=2) and [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC11261082/) against [the inputs](../inputs.csv). See [analysis plan](analysis.md) and [earlier fixed-margin checks](../README.md).

- Sections 2.1 and 2.7 describe women 6–8 weeks postpartum. Of 580 participants, 6 incomplete questionnaires, 2 twin births and 20 deaths of the last child were excluded. The remaining 552 include 176 with Edinburgh Postnatal Depression Scale (EPDS) ≥10 and 376 below 10.
- In [Tables 1–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC11261082/#tbl1), each of the 21 modeled variables sums to 176 and 376 separately. Partner education and breastfeeding have shortfalls of 9 and 16, respectively. Neither appears in Table 4. There is no stated further exclusion or per-fit event count. Exact counts take precedence in this check. For instance, the Table 2 case percentages for antenatal visits are interchanged relative to 134 and 42. The free-cell calculation below also allows arbitrary changes in those counts.
- Section 2.5 groups very good/good as support and the other three ordered categories as no support, and describes coding absent sources of support as no. [Questionnaire item 33](https://pmc-oa-opendata.s3.amazonaws.com/PMC11261082.1/mmc1.docx) concerns pregnancy and delivery support and includes an “Other” response with no explicit mapping. Item 13 is a distinct relationship question. No counts of ambiguous responses are given. The calculation allowing any binary recoding covers every mapping of these responses.
- Section 2.8 names SPSS 25 and 95% intervals. [Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC11261082/#tbl4) presents unadjusted and adjusted estimates, with all listed variables included in adjustment. I assume each unadjusted contrast is an ordinary independent logistic regression with intercept and one binary indicator, using model-based normal 95% limits on the log odds scale. The paper does not identify the interval algorithm. Each OR and **both** limits must match on a common allocation within ±0.005, or separately within ±0.02 in OR units. These are the original bands for every crude target.

## Direct checks

For exposed cases and noncases (a,b) and reference cases and noncases (c,d), the crude OR is ad/(bc) and its log standard error is √(1/a + 1/b + 1/c + 1/d). For no partner support versus support, Table 3 gives (118,33) and (58,343). Even before considering the interval, changing the outcome direction or reference gives the reciprocal 0.0473 and cannot resolve the discrepancy.

| Contrast | Reported OR (95% CI) | From the counts | Calculated minus printed, OR / lower / upper | Result |
| --- | --- | --- | --- | --- |
| No partner support | 9.90 (5.45–17.97) | 21.1463 (13.1399–34.0311) | +11.2463 / +7.6899 / +16.0611 | Fails both |
| Nuclear vs extended family | 1.45 (1.00–2.09) | 0.6911 (0.4795–0.9960) | −0.7589 / −0.5205 / −1.0940 | Fails both |
| Extended vs nuclear, sensitivity | 1.45 (1.00–2.09) | 1.4470 (1.0040–2.0855) | −0.0030 / +0.0040 / −0.0045 | Passes both |
| Insufficient household income | 3.49 (2.37–5.17) | 3.4883 (2.3693–5.1358) | −0.0017 / −0.0007 / −0.0342 | Fails both |
| No support from parents-in-law | 6.75 (4.39–10.29) | 6.7506 (4.3848–10.3928) | +0.0006 / −0.0052 / +0.1028 | Fails both |
| Traditional birth attendant | 5.60 (1.73–18.12) | 5.6024 (1.7321–18.1210) | +0.0024 / +0.0021 / +0.0010 | Passes both |
| Age >28 | 1.61 (1.12–2.31) | 1.6122 (1.1239–2.3126) | +0.0022 / +0.0039 / +0.0026 | Passes both |

[All 21 direct calculations and all reversals](arithmetic.csv). With the printed references, 13 pass at printed precision and 17 at the wider tolerance. The family row suggests a possible reference reversal. The fixed failures already rule out a joint fit to both columns. The [separate adjusted-only search](../joint/README.md) remained inconclusive.

## Could any common sample or coding work?

Let Y be the number of events and U the number of nonevents. I retained only Y + U ≤ 552, releasing **every** published 2×2 cell count, predictor total, event definition, and reference direction. This includes the reported sample, every common subset, and many samples unrelated to the tables. For each possible pair (Y,U) each contrast can use its own positive integer cells summing to these two totals. A zero cell cannot produce these finite ordinary estimates. When the only shared information is outcome totals, the separate splits can always be realized together by assigning each binary predictor independently within the two outcome groups. The maxima below therefore apply exactly to this relaxation. They do not certify compatibility with the original tables.

### A short certificate using three rows

1. At N = 552, the partner triple permits 4 distinct event totals at printed precision (63, 151, 401, 489) and 20 at the wider tolerance. The birth-assistant triple permits 4 and 8, respectively. [The two lists are disjoint at both tolerances](anchors.csv).
2. Across **all** samples of size ≤552, the two triples have no common pair at printed precision. At the wider tolerance the [complete set of 10 pairs](overlap.csv) consists of (70,480), (79,465), (80,470), (84,313), (94,444) and their reversals.
3. For any binary predictor, 1/a + 1/c ≥ 4/Y and 1/b + 1/d ≥ 4/U. Across these ten pairs the log standard error must be at least **0.22707**. The age limits permit at most log(2.33/1.10)/(2 × 1.959964) = **0.19147** even at the wider tolerance. Thus none of the pairs can fit age.

Even if the partner row is removed entirely, birth assistant, support from parents-in-law and planned pregnancy alone have no common pair at ±0.02. [Independent enumeration](verify.py) checks that intersection without any age restriction.

### How many rows can agree?

| Cell constraints | At ±0.005 | At ±0.02 |
| --- | ---: | ---: |
| All counts and directions fixed | 13/21 | 17/21 |
| All cells released, 176 events and 376 nonevents fixed | 15/21 | 19/21 |
| All cells released, any common N ≤ 552 | 15/21 | 19/21 |

At printed precision only (176,376) and its reverse attain the free-cell maximum. At ±0.02 those same pairs permit 19 triples, with the two impossible rows being partner and parents-in-law support. The only other maximizing pairs are (253,265) and its reverse, which fail marital status and birth assistant. Changing any **one** reported triple therefore cannot suffice. [Per-row projections](projection.csv) · [All maximizing pairs and exclusions](coverage.csv) · [Integer splits attaining each maximum](coverage_examples.csv).

At the reported 176/376 split, no binary recoding of partner support gives its reported triple. With predictor-specific deletions **and** arbitrary recoding, the largest possible partner-only samples retaining the EPDS ≥10 outcome are [511 at printed precision and 548 at the wider tolerance](support_subsets_recoded.csv). The 548-person example has (53,16) without support and (120,359) with support. Even if all four deletions were from the no-support group, at least 78 retained women would have to change support classification. With deletions alone and unchanged labels the [earlier limits](../possible_subsets.csv) are 440 and 458.

## A possible row-specific threshold

[Figure 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC11261082.1/gr1.jpg) shows a histogram with one bar per integer EPDS score. Reading the bars to the nearest person gives 176 at ≥10, 75 at ≥13 and **63 at ≥14**. The first two totals agree with the text (31.9% and 13.6%, respectively). These readings are inferred from bar heights. The paper specifies ≥10 for its analyses and mentions ≥13 as a comparison.

Holding both support totals fixed and preserving the EPDS ≥10 cross-tabulation, I tried every score cutoff from 1 to 21. For stricter thresholds, new cases in each support category must be a subset of its original cases. For lower thresholds the original cases must remain cases. [Only ≥14 works](threshold.csv), with exactly one split at either tolerance. The following is a **synthetic** allocation.

| Score range | No support | Support | Total |
| --- | ---: | ---: | ---: |
| 0–9 | 33 | 343 | 376 |
| 10–13 | 72 | 41 | 113 |
| 14–21 | 46 | 17 | 63 |

At ≥10 it reproduces Table 3. At ≥14 the cells become (46,105) and (17,384), yielding **9.8958 (5.4488–17.9722)**. The differences from the partner triple are −0.0042, −0.0012 and +0.0022. This is a numerical possibility for that row only. The figure does not give support by score. With 63 cases and 489 noncases the minimum log standard error of any binary contrast would be 0.2677, already too large for age.

## Reproduction and limitations

Run from this folder with Python 3.10+, a C++17 compiler named `c++`, and R. Tested with Python 3.14.3 and R 4.5.2. There are no random starts or seeds.

```sh
python3 enumerate.py
python3 verify.py
Rscript --vanilla check.R
```

- [Python](enumerate.py) first bounds (Y,U) using the age interval and also checks partner support alone at the full N. For each a, setting c = Y − a and d = U − b makes the odds ratio decrease with b. Solving for b at the two OR bounds gives the entire integer search interval. Every candidate is checked against both endpoints. [Sequential intersections](intersections.csv) and [saved splits](splits.csv) show this search, which stops at an empty intersection.
- [C++](independent.cpp) independently enumerates all 21 rows without the age filter. For each a,b,c it bounds d by the OR limits using integer arithmetic in thousandths and by N ≤ 552. [Verification](verify.py) compares the projections and all 3,412 qualifying cell tables at 42 selected outcome splits with the Python calculation. In [anchors.csv](anchors.csv), the tolerance on full-sample rows gives the narrowest band passed. The other rows show the overlapping birth/partner splits or the largest recoded subsets. [R](check.R) independently refits all 1,400 saved result rows from the direct, overlap, maximum-coverage and sequential searches by binomial GLM, including repeated tables. All converged.
- The exclusion depends on a common sample and outcome, binary coding, unweighted ordinary likelihood and model-based log-Wald limits. Separate samples or outcomes by row, a different variance procedure, weights or a different model would require corresponding analysis information. No cause of the discrepancy is established.

**Most useful clarification.** Request the exact 2×2 table used for the partner-support regression, including its EPDS cutoff, support mapping and exclusions, and confirmation of whether age, birth assistant and the other crude regressions used the same outcome, records and CI procedure. The original software output for the parents-in-law interval and the family reference level would distinguish the remaining discrepancies.
