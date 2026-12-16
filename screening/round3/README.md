# Screening another 100 papers · 16 December 2026

**53 papers support a specific numerical check.** The [shortlist](shortlist.csv) starts with 13 adjusted models. Another 31 papers support direct crude comparisons and nine require recovery of integer counts. The [full queue](queue.csv) gives the proposed comparison or reason for holding each paper. Screening recorded eligibility before numerical testing. The [subsequent investigations](../../batch/round3/README.md) cover all 13 joint assignments.

| Search topic | Reviewed | Joint | Direct | Recover | Clarify | Exclude | Candidates |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Epidemiology | 25 | 5 | 9 | 2 | 3 | 6 | 16 |
| Nutrition | 25 | 3 | 11 | 1 | 6 | 4 | 15 |
| Social science | 25 | 2 | 4 | 4 | 7 | 8 | 10 |
| Psychology | 25 | 3 | 7 | 2 | 6 | 7 | 12 |
| **All** | **100** | **13** | **31** | **9** | **22** | **25** | **53** |

## The 13 adjusted-model assignments

The first two have small categorical adjustment sets and both outcome columns. The matched study and the robust-variance model require specific treatment of their designs. Each linked paper is counted once even if it contains more than one possible model. The [handoffs](handoff.csv) specify the initial model, reference coding and uncertainties to preserve.

| Paper | Starting point | Main condition to verify |
| --- | --- | --- |
| [Social isolation among rural older adults](https://pmc.ncbi.nlm.nih.gov/articles/PMC11518758/) | Tables 1–2, 82 people. Residence duration, resource barriers and interest in intergenerational activities. | Confirm the final backward selection and common sample. Keep loneliness separate. |
| [Exclusive breastfeeding and workplace support](https://pmc.ncbi.nlm.nih.gov/articles/PMC11574394/) | Tables 3–4, 327 mothers. Policy, flexible schedule, breaks and expression room. | Confirm eligibility and final terms. Preserve reported omissions in other variables. |
| [Orthostatic hypotension](https://pmc.ncbi.nlm.nih.gov/articles/PMC11552219/) | Tables 2, 3 and 5, 240 respondents. Two medication indicators, goiter and blood pressure control. | Keep the drug-combination counts linked and check the stated absence of missingness. |
| [Initial TB treatment](https://pmc.ncbi.nlm.nih.gov/articles/PMC10920864/) | Tables 1 and 3, 50 matched pairs. Eye disease, liver disease and gout or hyperuricemia. | Conditional assignment. Resolve the HR heading versus the logistic methods and determine whether matching entered the likelihood. |
| [Resident physician burnout](https://pmc.ncbi.nlm.nih.gov/articles/PMC11524500/) | Table 1 and S1 Model 4, 288 medical error respondents. Four error indicators. | Use the complete-case version and Huber–White variance. Separate imputed fits and the summary score. |
| [Community pharmacist burnout](https://pmc.ncbi.nlm.nih.gov/articles/PMC11430934/) | Tables 1–4 and S2, 226 pharmacists. Five factors for work-related burnout. | Verify grouping of mixed schedules and which exclusions apply to this model. |
| [Underweight in adults with TB](https://pmc.ncbi.nlm.nih.gov/articles/PMC11368320/) | Tables 1–4, 80 adults. Seven binary factors. | Keep the displayed morbidity totals and outcome cells together when checking the literal table. |
| [Delayed healthcare seeking](https://pmc.ncbi.nlm.nih.gov/articles/PMC11260697/) | Tables 1–4, 507 respondents. Seven factors. | Confirm the seven-day boundary and final forward selection. |
| [Heart failure self-care](https://pmc.ncbi.nlm.nih.gov/articles/PMC10805850/) | Tables 1–4, 343 respondents. Eight factors. | Follow the outcome column order and check NYHA category labels and limits. |
| [Functional disability](https://pmc.ncbi.nlm.nih.gov/articles/PMC11499910/) | Tables 1–2, 598 older adults. Eight factors. | Align opposite outcome column orders and confirm any adjustment for multistage recruitment. |
| [Acute malnutrition relapse](https://pmc.ncbi.nlm.nih.gov/articles/PMC10801196/) | Tables 1–4 and Figures 1 and 3, 318 children. Nine factors. | Verify discharge categories, the relapse definition and follow-up exclusions. |
| [Older adults’ dietary practices](https://pmc.ncbi.nlm.nih.gov/articles/PMC11349100/) | Tables 1–4, 422 participants. Ten factors. | Link functional ability and food security counts. Retain each estimate's precision. |
| [Prenatal depression](https://pmc.ncbi.nlm.nih.gov/articles/PMC11075266/) | Tables 1–3, 329 attendees. Eleven factors. | Verify the backward selection step and reference coding, including previous depression. |

For future investigations follow the [analysis procedure](../../PROCEDURE.md). Check the current article and correction status, then retain every relevant count, each assigned odds ratio and both confidence limits on a common allocation with the appropriate sample masks. The direct assignments include narrower checks conditional on the documented analysis sample. For example, the [PNG survey](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0306807) has design variables in S1. The [teacher study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10809994/) has separate descriptive and regression files and mentions imputation. If the survey or pooling procedure cannot be recovered, the corresponding limits remain unresolved.

## Selection and review record

The [draw](draw.csv) reused the [frozen queries](search.json) for 2024 open-access PMC articles. These contained 4,428 unique hits. Before sampling we removed all 122 previously attempted records from the [pilot](../pilot/manifest.csv) and the [previous draw](../calibration/draw.csv), including replacements. We checked identifiers, lowercased DOIs and normalized titles. All 100 selected records have distinct PMCIDs, DOIs and titles.

The draw used SHA-256 of seed `tabular-constraints-03`, topic, search group and PMCID. It filled social science first because only 17 unused enriched hits remained, then nutrition, psychology and epidemiology. Each topic supplied 17 papers mentioning AOR, bivariable or crude odds ratio in the title or abstract and eight from the broader complement. The five replacements comprised four abstract-only records and one nutrition match confined to a survey name. No fallback or retrieval substitutions were needed.

| Search group | Papers | Joint | Direct | Recover | Candidates |
| --- | ---: | ---: | ---: | ---: | ---: |
| Enriched | 68 | 13 | 23 | 8 | 44 |
| Broader complement | 32 | 0 | 8 | 1 | 9 |

The [metrics](metrics.csv) count papers. Reporting terms helped find adjusted models, as in the [previous 100](../calibration/README.md). Topic searches overlap and the enriched social science pool is now exhausted for these queries. A further balanced draw will need an expanded search frame or a change to the group quotas.

One capable reviewer read each paper under the [detailed protocol](../VET.md), without a fast-model filter. Three agents reviewed [social science](vet_social_science.csv), [nutrition](vet_nutrition.csv) and [psychology](vet_psychology.csv). The lead reviewer handled [epidemiology](vet_epidemiology.csv) and assembled the four sets of decisions. Initial routes were 12 full, 23 conditional, 21 partial, 19 unresolved and 25 excluded. Of the 23 conditional reviews, one supports a design-specific joint check, 11 a direct check, eight recovery and three further clarification. One partial review requires rounded-count recovery.

### Sources and possible sample overlap

- The [manifest](manifest.csv) records XML sources and SHA-256 hashes from the [PMC archive](https://pmc.ncbi.nlm.nih.gov/tools/pmcaws/). The [version listings](versions.csv) showed one archived XML version per selected paper. The [source log](supplements.csv) records 80 targeted supplementary files, figures and notices across 43 papers. The review did not retrieve every attachment.
- [PubMed and XML notices](notices.csv) identified two corrections. The [dietary adherence correction](https://pmc.ncbi.nlm.nih.gov/articles/PMC12974791/) revises abstract and reference material, leaving Table 3 available for a crude check. The [accelerometry correction](https://pmc.ncbi.nlm.nih.gov/articles/PMC11223040/) addresses L5 and M10 labels. The latter article lacks a linked categorical comparison for this design.
- The [overlap notes](overlaps.csv) flag shared sampling frames, including two Tigray papers with the same field dates and location, repeated NHANES cycles and multi-country DHS samples. These are potential overlaps. No individual linkage was attempted. The candidate count cannot be used to estimate the prevalence of inconsistencies.

## Reproduction

Run from the project root with Python 3.10+ and the standard library. The offline commands replay the draw, validate 25 detailed reviews and assignments per topic, check coverage of source records and rebuild the queue, shortlist, metrics and combined source log.

```sh
python3 screening/next_batch.py
python3 tests/test_screening.py
```

To restore the selected article XML and review packets, run `python3 screening/next_batch.py --retrieve`. The [notice lookup](notices.py) and [version lookup](versions.py) use cached responses when present. Rerun them in a working copy with the restored XML to check for updates. Screening decisions are recorded judgments and cannot be regenerated from the search terms alone.
