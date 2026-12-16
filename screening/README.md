# Finding papers with checkable regression results

Use code to retrieve papers and **one capable model to review every eligible source**. The review must identify a specific regression and tabular information on linked observations. Selection ends with a proposed comparison. A numerical conflict is a reason to retain a checkable paper. Never select on a surprising claim, expected discrepancy or direction of effect.

Start with the [latest 100-paper review](round3/README.md), [53 candidates](round3/shortlist.csv) or [all decisions](round3/queue.csv). The [first 100-paper review](calibration/README.md) yielded [49 candidates](calibration/shortlist.csv). The [original pilot](pilot/README.md) and the fast-screen comparison are historical experiments. Future runs do not need fast-screen decisions.

## Workflow

1. **Retrieve and deduplicate.** Freeze the database, search terms, dates, retrieval time, hit IDs, seed and sampling rule. Check PMCID, DOI, title and repeated versions. Record overlapping cohorts. Separate retractions, notices, abstracts and preprints. Log each replacement and keep failed retrievals unresolved. Retain a paper when its relevance is uncertain.
2. **Review each paper with the [detailed prompt](VET.md).** Use full tables, model descriptions, relevant methods and missingness sections. Inspect original XML or PDF for merged rows, images and footnotes. Follow relevant supplementary tables and corrections. A paper can support several checks. Identify the most informative starting point and record separate outcomes or subsamples explicitly.
3. **Resolve the assignment from source evidence.** Confirm the event, predictor and reference level, linked analysis population, reported interval endpoints, adjustment set and design. Distinguish actual counts, rounded percentages, weighted estimates and inferred complements. Record methodological assumptions and unknown missingness overlaps. Preserve the reviewer's preliminary route alongside the final decision and the evidence behind any change.
4. **Assign numerical work separately.** Verify the current publisher version and corrections before analysis. Give the agent the exact table, model, allowed scenarios and [analysis procedure](../PROCEDURE.md). Preserve all relevant margins and compare every assigned point and both CI limits on the same allocation. Check literal constraints before searching. Require explicit tolerances, reproducible code and saved examples or bounds. Investigate a potential discrepancy independently before making an external claim.

| Action | Starting point |
| --- | --- |
| joint | Outcome-specific margins for the categorical adjusted model and linked estimates with confidence limits. Verify the sample, coding and variance method first. |
| direct | Crude OR and interval with cells given or determined by subtraction. Resolve remaining adjusted-model questions separately. |
| recover | Enumerate possible integer margins using counts, rounded percentages or event totals with crude ORs and CIs. Keep all feasible splits. Confirm exclusions before any joint fit. |
| clarify | A specific missing fact could change eligibility. Examples include unknown fit subsets, survey variance, outcome thresholds and missing intervals. Record what is needed. |
| exclude | No checkable comparison within the specified design. Record the missing link. |

The first three actions count as candidates. These are starting points conditional on the documented assumptions. They do not indicate compatibility or inconsistency. The last two actions stay in the audit trail.

## Retrieval

The current focus is published binary logistic analyses in epidemiology, nutrition, social science and psychology. The [frozen PMC queries](calibration/search.json) use topic words in titles, “logistic regression” in titles or abstracts and a publication year. The enriched group also requires “AOR”, “bivariable” or “crude odds ratio” in the title or abstract. The broad group samples the complement. Prioritize the enriched group for joint reconstruction while retaining a sample from the broad group to monitor what the search misses.

These searches cover [open-access PubMed Central](https://pmc.ncbi.nlm.nih.gov/tools/openftlist/). Topics overlap and keyword matches can be incidental. Field comparisons require broader sources, independent topic classification and a sampling design that accounts for selection probabilities. A high candidate yield cannot establish the frequency of inconsistencies.

## Running a batch

Use Python 3.10+ from the project root. The scripts use the standard library and public NCBI services. They do not call a model API.

```sh
# Rebuild the latest detailed-only batch offline
python3 screening/next_batch.py

# Rebuild the original 100-paper comparison offline and validate the draw and coverage
python3 screening/evaluate.py
python3 tests/test_screening.py

# Optional, restore the 100 selected source files and check their recorded hashes
python3 screening/calibrate.py

# Example fresh search, up to 40 papers
python3 screening/collect.py screening/new_batch --year 2023 --seed tc03 --enriched 5 --broad 5
python3 screening/packets.py screening/new_batch

# After detailed review and recording the handoffs
python3 screening/summarize.py screening/new_batch
```

The collector rejects truncated searches. Narrow an oversized query. It ranks by SHA-256 of seed, topic, arm and PMCID and skips earlier selections in the batch. For repeated searches, also remove earlier batches before sampling. The [latest draw](next_batch.py) shows how to exclude earlier attempts, log replacements and validate all topic assignments. The 2024 enriched social science query has no unused hits after this draw. Packet generation retrieves [PMC JATS XML from AWS](https://pmc.ncbi.nlm.nih.gov/tools/pmcaws/) and checks SHA-256 against any existing manifest. Version 1 is the starting copy. Reconcile changes before using new cells.

For each retrieved record give the reviewer `.cache/vet/<PMCID>.txt` and `.cache/xml/<PMCID>.xml`. The compact excerpts retained for reproducibility require no review. Write one or more `vet_*.csv` files using the [prompt schema](VET.md) and one [handoff.csv](calibration/handoff.csv). The summarizer checks coverage and writes all decisions to `queue.csv`, the candidates and evidence to `shortlist.csv`, and overall, topic and search-group counts to `metrics.csv`. When an archived `screen.csv` exists it also reports the comparison. Neither preliminary label filters the shortlist. Numerical reports belong under `studies/<PMCID>/`.
