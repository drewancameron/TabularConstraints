# PMC11581861 · Urban antenatal depression in Gimbi

**The urban counts and Table 3 output are incompatible under ordinary binary logistic regression with log-Wald limits.** One adjusted estimate exceeds its printed upper limit by 1.19, and the interval for another education category is too narrow for its four cells.

## Inputs and population

See the [urban column of Tables 1–2 and Table 3, PDF pages 5–7](https://pmc-oa-opendata.s3.amazonaws.com/PMC11581861.1/PMC11581861.1.pdf#page=7) and [article XML](https://pmc.ncbi.nlm.nih.gov/articles/PMC11581861/). The [analysis plan](analysis.md) sets out the sampling, references and treatment of the unidentified fetal-sex category. Each [Table 3 block](inputs.csv) gives [56 events and 204 non-events](margins.csv), leaving no unrepresented group among the 260 urban participants. Available [linked counts](linked.csv) agree under that coding. The paper describes checking for missing responses, with no separate fitted N. Rural Table 4 is outside this assignment.

## Crude and adjusted comparisons

For complications during pregnancy the cells are 19/47 and 37/157 for Yes/No outcomes in exposed and reference participants. The unweighted OR is 19 × 157 / (47 × 37) = 1.71535. Its gap from 1.75 exceeds ±0.02 before any adjustment.

| Crude comparison | Printed OR (95% CI) | From counts | Calculated minus printed, OR and limits |
| --- | --- | --- | --- |
| Complication vs none | 1.75 (0.9–3.2) | 1.71535 (0.90266–3.25976) | −0.03465, +0.00266, +0.05976 |
| Husband drinks vs does not | 2.05 (1.01–3.82) | 2.04682 (1.09545–3.82442) | −0.00318, +0.08545, +0.00442 |

The one-decimal limits allow ±0.05 under both bands. Other numbers here allow ±0.005 at printing and ±0.02 in sensitivity. Seven of 11 [crude triples](crude.csv) fail at printing, with three still failing under sensitivity. Seven of 11 [adjusted triples](adjusted.csv) fail the necessary checks at printing, with five still failing under sensitivity.

- For primary school versus college or higher, Table 3 gives an adjusted OR of 3.61 (0.53–2.42). Even allowing ±0.02, the lowest estimate is 3.59 and the highest upper limit is 2.44.
- For can read and write versus college or higher, the paper gives 2.14 (1.05–4.67). The cells 5, 12, 15 and 58 imply a minimum log-OR SE of √(1/5 + 1/12 + 1/15 + 1/58) = 0.6060 for the ordinary model. The widest log-Wald interval within sensitivity permits at most log(4.69 / 1.03) / (2 × 1.959964) = 0.3867. This independently links the adjusted limits to the table. The fitted probabilities sum to the observed events within each level. By concavity, their total logistic information within that level cannot exceed the level-only information. Estimating additional nuisance terms cannot increase the conditional information for the contrast.

Dropping planned pregnancy from the adjustment set, as the urban candidate list might suggest, does not resolve the education constraints. No joint allocations remain in the named scenario. A design-based analysis or another interval construction would need its own inputs. Confirm weighting, actual fit rows and the original output for these terms before inferring a cause.

## Reproduction

Run `python3 batch/check.py PMC11581861` from the project root. The crude values were independently checked with R binomial GLMs. The explicit bounds eliminate the need for a stochastic search.
