# PMC10836403 · Depressive and anxiety symptoms

**The depressive symptom table cannot describe one sample of 380 people as printed.** The anxiety table has consistent count totals, but one crude interval has reversed endpoints. Five adjusted anxiety triples also fail a necessary log-Wald condition at the wider tolerance.

## Inputs and population

[Tables 1–4, PDF pages 2 and 4–6](https://pmc-oa-opendata.s3.amazonaws.com/PMC10836403.1/PMC10836403.1.pdf#page=4) and [the corresponding XML](https://pmc.ncbi.nlm.nih.gov/articles/PMC10836403/) agree on the disputed cells. The [analysis plan](analysis.md) gives the source sections, outcome definitions, coding and assumptions. [Inputs](inputs.csv) retain all 13 crude and 12 adjusted contrasts per outcome, including living conditions for crude checks only. [Linked level totals](linked.csv) pool single with widowed per Methods. No distinct fit denominator is supplied.

## Literal check

Table 2 identifies 156 cases and 224 noncases. The age block gives 179 and 224. The income block gives 264 and 224. These translate to **403 and 488 participants** for the two blocks, respectively. Age 65–70 alone has 64 + 77 = 141 people against 118 in Table 1. Missing rows could reduce an observed total but cannot make these mutually exclusive levels exceed the sample. Reversing the event cannot change those totals.

Table 3 gives 149 cases and 231 noncases consistently. For the no income, social support or savings category versus retirement or private employment, the four cells are 32, 23, 49 and 128. Its printed lower endpoint exceeds the upper endpoint. Simply transposing the endpoints still fails to recover the lower limit.

| Outcome and crude contrast | Printed OR (95% CI) | From the counts | Calculated minus reported, OR and limits |
| --- | --- | --- | --- |
| Depression, age 65–70 vs 60–64 | 0.69 (0.42–1.34) | 1.0779 (0.6771–1.7161) | +0.3879, +0.2571, +0.3761 |
| Anxiety, no income group vs retirement or private employment | 3.63 (6.81–3.52) | 3.6344 (1.9379–6.8163) | +0.0044, −4.8721, +3.2963 |

The rows above use ±0.005 for printing and ±0.02 for sensitivity. For the complete comparison see [crude results](crude.csv), [margins](margins.csv) and [necessary adjusted conditions](adjusted.csv). For depression, 8 crude and 8 adjusted triples fail at printing, falling to 3 and 1 under sensitivity. For anxiety, the counts are 3 and 10 at printing, then 1 and 5 at sensitivity.

For any log-Wald interval, OR = √(lower × upper). In Table 4 the rural depression estimate 2.63 (1.72–4.20) can reach at most 2.65 in sensitivity. Its limits imply a center of at least √(1.70 × 4.18) = 2.6657. The female anxiety estimate 1.31 (0.77–2.87) can reach 1.33 while the minimum center is 1.4620. These conditions are independent of how the covariates are coupled.

## Alternative readings and limits

[Subtraction and direction checks](alternatives.csv) are separate from the literal test. Keeping Table 1 age totals and the Table 2 No column would imply 41 cases aged 65–70. That gives 0.6905 (0.4189–1.1384), recovering the OR but missing the published upper endpoint. Reconstructing the two disputed income counts the same way gives 37 and 47 cases and still fails the no-income contrast. Reversing the event fails every complete crude triple at the wider tolerance.

The necessary contradictions leave no joint allocation under the literal assumptions, so no numerical search or range estimation is needed. Clarification requires the original age and income entries, anxiety event coding, crude interval endpoints and adjusted interval method. Non-Wald methods would require a different adjusted check but would leave the count conflict unchanged.

## Reproduction

Run from the project root with standard Python. The direct crude calculations were independently checked with binomial GLMs in R.

```sh
python3 batch/check.py PMC10836403
python3 studies/PMC10836403/alternatives.py
```
