# Instructions for agents assigned a paper

See the [project overview](README.md) for the two batches and their results. If a local `MEMORY.md` is present, consult it for prior decisions and handover notes.

For search and eligibility assignments, follow [the screening protocol](screening/README.md) and give each paper one [detailed eligibility review](screening/VET.md) with a capable model. Skip the historical fast screen. Keep numerical checks separate from selection. Only run a numerical analysis when assigned one.

For numerical checks, use [the analysis procedure](PROCEDURE.md). Answer only the assigned question of whether the tabulated sample and reported regression results can coexist, and what the compatible allocations imply for specified unreported comparisons.

- Read the assigned tables, regression output, and only the methods, notes, supplements or corrections needed to establish their samples, coding, missingness, models and uncertainty estimates. Do not audit other details of the paper, devise additional tests, evaluate causality, or introduce hypothetical confounders.
- Work in a separate `studies/<paper_id>/` folder. You may write and run your own code, adapt the [R tools](R/README.md), or use another solver to implement the same strategy. Match the paper's actual design. The [worked example](studies/akhtar_2025/README.md) illustrates one design.
- Record the inputs and source locations before fitting. Distinguish published quantities from inferred ones. Account for unknown missingness overlaps and model-specific denominators. Preserve every relevant table constraint.
- Set the numerical criteria in the analysis record before searching. Check every assigned point estimate and **both endpoints of each reported confidence interval** on the same allocation. Keep printed precision and wider numerical tolerance results separate.
- Explore non-uniqueness. Establish full ranges when possible. State exactly which quantities were ranged over, which values were attained and which remain unresolved. Save verifiable integer tables. A search failure or a stuck chain cannot establish incompatibility.
- Use [the report template](REPORT_TEMPLATE.md). Return the evidence, assumptions, reproducible code, seeds and limitations. Report synthetic quantities as conditional examples or bounds. Never attribute an unreported synthetic result to the authors.

If essential details are unavailable, identify the smallest missing piece and report the checks that remain possible. Stay within the assigned comparison.
