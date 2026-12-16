# Pilot screening results · 16 December 2026

The [100-paper follow-up](../calibration/README.md) supersedes the pilot recommendation. Future papers receive one detailed review.

**Original recommendation.** Use scripts to find papers and prepare reading material. Use a fast model to triage unclear candidates and a stronger model to verify the exact link between counts, coefficients and confidence limits. Continue independent review of exclusions while calibrating. With this small sample the savings from a universal fast pass look modest.

## What ran

[Eight PMC searches](search.json) for 2024 publications returned 4,712 hits representing 4,428 unique PMCIDs. Two enriched hits and one broad hit were selected per topic with the fixed seed `tabular-constraints-01`. The search used topic and reporting words only. The [manifest](manifest.csv) records the XML source, DOI and checksum. One selected [article marked retracted](https://pmc.ncbi.nlm.nih.gov/articles/PMC11092128/) was logged separately and left unreplaced. All other eleven were read by both stages.

| Title query | Enriched hits | Broad hits | Selected | Double-reviewed |
| --- | ---: | ---: | ---: | ---: |
| Epidemiology | 513 | 1,801 | 3 | 2 |
| Nutrition | 122 | 1,082 | 3 | 3 |
| Social science | 38 | 192 | 3 | 3 |
| Psychology | 123 | 841 | 3 | 3 |

A `gpt-6-luna` agent received the [original fast prompt](SCREEN_v1.md) and compact packets. Two `gpt-6.2-sol` agents divided the eleven detailed reviews between them, using [the original vetting prompt](VET_v1.md), methods, tables and XML, without seeing the first decisions. Each paper received one fast and one detailed review. The [raw fast labels](screen.csv) and [two](vet_a.csv) [review files](vet_b.csv) are frozen. A final source review translated these preliminary judgements into the [assignment queue](queue.csv). The fast model's actual price relative to the second model was unavailable.

## Results

- Fast review forwarded eight, marked one uncertain and excluded two. All nine non-exclusions would advance.
- Detailed review assigned five conditional, two partial, one unresolved and three excluded. No paper was immediately ready for a full adjusted reconstruction.
- The adjudicated queue contains three direct checks, two conditional margin recoveries, four requests for clarification and two exclusions. These are **entry points** for analysis. Eligibility says nothing about whether a fit will succeed.
- Both fast exclusions were upheld. All five actionable assignments would have advanced. Two audited negatives and five actionable assignments are far too few to establish recall. The design says nothing about the rate of inconsistencies in the literature.

| Action | Candidate and linked evidence |
| --- | --- |
| Direct | [Treatment-resistant depression](https://bmjopen.bmj.com/content/bmjopen/14/11/e087006.full.pdf#page=6), Table 4 contains seven binary predictor blocks and their regression output. |
| Direct | [Perinatal depression](https://pmc.ncbi.nlm.nih.gov/articles/PMC10838999/), Table 3 gives outcome counts and crude ORs. Verify row totals and reference coding before considering adjustment. |
| Direct | [IBS and student housing](https://pmc.ncbi.nlm.nih.gov/articles/PMC11367496/), Tables 1, 2 and 4 allow the accommodation cells to be derived by subtraction for Table 3 if samples agree. |
| Recover | [Child nutrition](https://www.frontiersin.org/journals/nutrition/articles/10.3389/fnut.2024.1356931/full), Table 1 gives predictor totals, Figure 1 and Results give the event count, and Table 3 gives crude ORs and CIs. |
| Recover | [Postpartum depression](https://pmc.ncbi.nlm.nih.gov/articles/PMC11709066/), Tables 1–3 permit a conditional employment split if the depression threshold and shared sample are confirmed. |

### What changed after source review

The fast screen interpreted a yes/no outcome heading in the Gujarat postpartum study as actual counts. The table contains regression output. This distinction changes the task from direct calculation to conditional recovery. The revised [screen prompt](../SCREEN.md) requires row-level evidence. The survey on maternal employment was moved from exclude to clarify because the relevant weighted margins exist but the survey design is needed. The weighted nutrition analysis likewise requires variance information even where a point estimate might be checked. [Supplementary Table 1 of the bullying study](https://pmc-oa-opendata.s3.amazonaws.com/PMC10921817.1/12889_2024_18214_MOESM1_ESM.pdf) describes baseline characteristics without the follow-up outcome cross-tab or matched discordances. This supported exclusion. The [adjudication log](handoff.csv) records all routes.

## Cost decision

Compact inputs contained 41,994 characters in total. Detailed packets contained 231,644, including 32,669 in the two fast exclusions. Skipping those two would avoid **14.1% of detailed input text**. A fast pass would break even on input alone if its cost per character were below 32,669 / 41,994 ≈ 0.78 times the detailed model's. This is an illustration, not a bill. It excludes prompts, output, reasoning, supplementary reads and rejection audits. In the pilot all eleven received detailed review, so the first stage added cost. Measure actual total cost per useful assignment against a detailed-only arm before scaling.

## Two handoffs tested

Two cases were selected after review to exercise different mechanisms. These demonstrations are outside the screening performance counts.

1. [Direct calculation](../../studies/PMC11603831/README.md). Six predictor blocks give 171 outcomes marked Yes and the smoking block gives 173. Each block covers 412 people. The literal cells cannot describe one common binary outcome in the same 412 people. Reversing all outcome labels does not reconcile the totals. This is a reporting discrepancy and does not establish its cause.
2. [Integer recovery](../../studies/PMC11061431/README.md). Under the full-sample assumption, the family-size and dietary-diversity crude results cannot both match at ±0.02. Exploratory common-subset scenarios with 398 or 399 participants permit both to match at ±0.02, while ±0.005 remains unattained. The actual regression denominator and interval method are unconfirmed.

Neither case yielded a verified full adjusted reconstruction. To reproduce the queue and the two bounded checks from the project root, run

```sh
python3 screening/summarize.py screening/pilot
(cd studies/PMC11603831 && Rscript --vanilla check.R)
(cd studies/PMC11061431 && Rscript --vanilla missingness.R)
```
