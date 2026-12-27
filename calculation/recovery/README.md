# What the traces can distinguish

I thought a good fit might determine whether the aft face burned. The same two pressure curves support both answers. The more useful question turned out to be which features could be recovered even when the answer was known.

## Rounding and the two end conditions

I held the rounding fixed at 13 values. For each I fitted the remaining quantities three times per end condition from different guesses, then evaluated each fit with the denser quadrature. This made 78 checks. I retained the original criteria of at most 40 psi RMS in each trace and at most 1% mass error for each test. The overlap margin also had to be nonnegative within 0.00001 in. These are numerical tests of a proposed family. They do not establish the actual contour.

| End condition | Best near-sharp hot, cold RMS | First passing rounding tested | Last passing rounding tested |
|---|---:|---:|---:|
| Protected | 31.8, 44.6 psi | 0.15 in | 0.58 in |
| Burning | 64.1, 76.4 psi | 0.45 in | 0.58 in |

Here “near-sharp” is the lower search limit, 0.001 in. “Best” minimizes the larger of the two RMS errors among the three starts. Only one of three attempts passed at 0.15 in for the protected case. The upper value of 0.58 in is the edge of the search. The interval between the first and last passing points has no coverage probability. See [every run](rounding.csv). The local refit percentiles in [bands.csv](../bands.csv) are considerably narrower because they answer a different question.

## Testing the intervals on known answers

The original refit missed slot width and both effective rates. I kept that failure and generated 1,196 more synthetic cases. Both rounds used the original model to generate and to fit the traces. Each inversion was given its exact weight and the correct end condition. Every trial used the same starting vector. Independent Gaussian errors have standard deviation 30 psi after 80 ms. The pressure fit compares 252 values. The real scan contains far fewer independent marks.

* [Round one](../review/recovery-plan.md) used 199 calibrations per family and the 190th ordered maximum normalized error to define a simultaneous interval. On 100 unseen cases per family, 97 protected and 96 burning cases had all eleven inputs inside. But these intervals were 1.49 and 1.41 times as wide as the entire sampling box. Simply returning the box would have covered all 100.
* [Round two](../review/recovery-followup.md) used all the earlier fits to estimate relative error scales. I froze them, then generated another 199 calibration and 100 evaluation cases per family. **95 of 100** new cases in each family had all eleven inputs inside. The old plant also lies inside under this rule. It was excluded from scoring. The original failed test remains failed.

The interval for the outer tip was 61% of the original box width with the end protected, 51% with it burning. The rounding widths were 68% and 50%. These were the only two shape coordinates that narrowed in both families. The length intervals still spanned 242% and 176% of the box. The data tell more about the cross-section than its extent. The calibrated intervals are centred on the synthetic estimates. No clipping to the box was used to improve these widths.

[First round](coverage.json) and [second round](weighted.json) contain all widths. The CSV files give every normalized signed error and the optimizer stop flag. Coordinate order is that of [bands.csv](../bands.csv), numbered from zero. A stopped fit stays in the test. The old plant used a different noise realization. Its inclusion is retrospective. The actual trace fits run up against constraints and outside parts of this synthetic distribution. It would be wrong to print 95% as the chance of having recovered the Shuttle shape.

## Repeat

After building the source directory, run recovery.py, recovery2.py, rounding.py and window.py in its Python environment with OPENBLAS_NUM_THREADS=1. reading.py transfers the residuals to the offline display. Each run uses the existing parameter hash and leaves the local blind files unchanged. [The clock check](clock.csv) tests sensitivity to action time and is explained [separately](../review/reconciliation.md).
