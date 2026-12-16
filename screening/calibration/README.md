# Screening 100 additional papers · 16 December 2026

**49 papers offer a numerical starting point.** Of these, 20 have a candidate adjusted model, 20 support a direct crude comparison and nine require recovery of possible cell counts first. A further 23 need specific information and 28 fell outside the checkable scope. The subsequent [joint investigations](../../batch/README.md) cover the 20 adjusted-model candidates. Those results were kept separate from screening.

The [shortlist](shortlist.csv) gives each candidate an article link, a table and model assignment, outstanding assumptions and the detailed reviewer's evidence. Start with the assignment. The reviewer's model and example estimate can refer to a wider comparison than the one approved for follow-up. The [full queue](queue.csv) also names blockers for the other 51 records.

| Search topic | Papers | Joint | Direct | Recover | Clarify | Exclude | Candidates |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Epidemiology | 25 | 7 | 10 | 1 | 6 | 1 | 18 |
| Nutrition | 25 | 5 | 2 | 3 | 4 | 11 | 10 |
| Social science | 25 | 1 | 3 | 3 | 8 | 10 | 7 |
| Psychology | 25 | 7 | 5 | 2 | 5 | 6 | 14 |
| **Total** | **100** | **20** | **20** | **9** | **23** | **28** | **49** |

## Suggested first joint assignments

These four cover the search topics, use relatively few categorical predictors and have identifiable outcome margins. The choice is based on what can be reconstructed. No case was selected because a result looked suspect.

| Source | Scope for a later check |
| --- | --- |
| [Metabolic syndrome in Hargeisa](https://pmc.ncbi.nlm.nih.gov/articles/PMC11676556/) | Table 6 gives outcome counts, crude estimates and five adjusted predictors. Verify the final term set and exercise coding. |
| [Food security and anxiety](https://pmc.ncbi.nlm.nih.gov/articles/PMC10820830/) | Tables 1, 2 and 4 give denominators, outcome totals and anxiety cases by level. Verify the common sample before subtraction. Keep the other outcomes separate. |
| [Unhealthy eating and food advertising](https://pmc.ncbi.nlm.nih.gov/articles/PMC11054689/) | Link the seven predictors in Table 5 to Tables 1, 2 and 4, retaining the distinctions between exposure, likes and appetite response. |
| [Antenatal depression in Afghanistan](https://pmc.ncbi.nlm.nih.gov/articles/PMC11069254/) | Tables 2 and 3 identify seven predictors and state the sample size. Check the line breaks in category labels against the original tables. |

For every assignment, confirm the publisher version, corrections, event and reference coding, sample, missingness and interval method. Use the [procedure](../../PROCEDURE.md). All relevant counts and all assigned estimates with both confidence limits must hold simultaneously. Preserve alternative allocations. Inability to find a fit by search alone is inconclusive.

## Search and review

The [search snapshot](search.json) contains 4,428 unique PMCIDs from the same eight 2024 open-access PMC queries as the [pilot](../pilot/README.md). The 12 pilot selections were held out. Within each topic the draw took 17 articles from the reporting-term search and eight from its complement. The [draw log](draw.csv) records 110 attempts in deterministic hash order within queries. Replacements covered two retractions, four abstract-only records, three preprints and one incidental nutrition match in a survey name. These filters were refined during collection. All 100 final records have distinct PMCIDs, DOIs and titles.

Counts refer to papers. For example, two excluded papers use the same Shenzhen survey for [maternal uptake](https://pmc.ncbi.nlm.nih.gov/articles/PMC11320960/) and [refusal for daughters](https://pmc.ncbi.nlm.nih.gov/articles/PMC10968318/). Search topics can overlap, and this biomedical open-access sample does not represent entire fields. It cannot estimate inconsistency rates.

Each final paper received one [compact review](SCREEN.md) by a `gpt-6-luna` agent and one [independent detailed review](VET.md) by a `gpt-6.2-sol` agent who did not see the fast decision. The four `fast_*.csv` files and [combined labels](screen.csv) preserve the first stage. The [epidemiology](vet_epidemiology.csv), [nutrition](vet_nutrition.csv), [social science](vet_social_science.csv) and [psychology](vet_psychology.csv) reviews gave 21 full, 21 conditional, 17 partial, 12 unresolved and 29 excluded. The [handoffs](handoff.csv) record the final scope after source review. Eligibility is a judgement based on available evidence, with no independent numerical verification at this stage.

The [manifest](manifest.csv) records the source XML, checksums and packet lengths. The [supplement log](supplements.csv) records additional files retrieved for targeted checks. It covers selected attachments, table images and a correction. Current publisher versions and all attachments have yet to be confirmed for individual analyses.

- [Food security and child diet](https://pmc.ncbi.nlm.nih.gov/articles/PMC11226061/) moved from unresolved to recover. [Supplement S4](https://pmc-oa-opendata.s3.amazonaws.com/PMC11226061.1/pone.0306648.s004.docx) adds the crude estimate and both limits to Table 2 totals and Figure 1 prevalence.
- [Low back pain](https://pmc.ncbi.nlm.nih.gov/articles/PMC11070853/) moved from full to direct pending verification of the printed confidence limits for two adjusted terms. Survey-based crude points also remain on hold where the design information required to check the limits is missing.
- The [police burnout correction](https://pmc.ncbi.nlm.nih.gov/articles/PMC12199277/) concerns stress definitions. The [migration study corrigendum](https://pmc.ncbi.nlm.nih.gov/articles/PMC12747174/) is flagged for review before any cell recovery.

## What the two stages added

| Search group | Papers | Joint | Direct | Recover | Candidates |
| --- | ---: | ---: | ---: | ---: | ---: |
| AOR, bivariable or crude odds ratio in title or abstract | 68 | 20 | 12 | 8 | 40 |
| Other matches | 32 | 0 | 8 | 1 | 9 |

All 20 candidate joint models came from the enriched group. The broader group still supplied nine narrower checks. Keep both groups visible in future batches.

| Fast decision | Joint | Direct | Recover | Clarify | Exclude | Papers |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Forward | 19 | 18 | 5 | 12 | 18 | 72 |
| Unsure | 1 | 2 | 4 | 10 | 9 | 26 |
| Exclude | 0 | 0 | 0 | 1 | 1 | 2 |

Advancing uncertain papers retained 49/49 candidates and 20/20 joint models while forwarding 98/100 records. Forwarding only confident positives would have lost seven candidates, including one joint model. Only one of 28 final exclusions was caught by the fast screen. Its other rejection, [job strain and sitting](https://pmc.ncbi.nlm.nih.gov/articles/PMC11551119/), needs clarification because a supplementary cross-tab exists and the effect scale is uncertain. Two rejections offer little evidence about future missed cases.

**Use a single detailed review for future papers.** The [metrics](metrics.csv) show 2,092,030 detailed packet characters, about 42,694 per candidate. Reviewing compact packets added 392,526 characters. Skipping both fast rejects would have avoided 38,712 detailed characters, just 1.85%. Even with no rejection audit, the fast model would have to cost under 9.86% as much per input character to save on input alone. These are text volumes. Billing, actual token use, outputs, reasoning, supplementary reading and tool costs were unavailable. All 100 received both reviews.

## Reproduction

From the project root, run `python3 screening/evaluate.py` offline. It replays the ranking against the frozen pilot queries, checks the selection log and prior exclusions, verifies coverage by topic and stage, and rebuilds the combined labels, queue, shortlist and metrics. Run `python3 tests/test_screening.py` to check that removing the historical fast labels preserves all 49 assignments, that incomplete detailed coverage fails validation and that the pilot queue reproduces. For the original XML and derived packets run `python3 screening/calibrate.py`. Existing source hashes are checked. See the [current workflow](../README.md) for new batches.
