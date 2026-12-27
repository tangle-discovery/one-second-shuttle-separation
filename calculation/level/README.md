# The last sliver changes the answer

A check on the two fitted histories. It tests the same sectional approximation in three ways. All three inherit the same outline. A match here cannot establish that the outline was the one flown.

## The result

The two solvers agree within 0.5% at every positive sample on the finest matched 27-section grid. **The full area test remains open.** A separate calculation finds a last sliver missed by both in the burning-aft family. The area at that sample was 0.000269% of peak when evaluated at 4,096 axial midpoints.

| Aft face | Grid in mm | Worst local % | Worst as % of peak | Integrated % |
|---|---:|---:|---:|---:|
| Inactive | 1 | 16.997 | 0.482 | 0.289 |
| Inactive | 0.5 | 2.548 | 0.226 | 0.108 |
| Inactive | 0.25 | 0.4325 | 0.113 | 0.049 |
| Active | 1 | 15.127 | 0.495 | 0.192 |
| Active | 0.5 | 2.209 | 0.254 | 0.057 |
| Active | 0.25 | 0.384 | 0.116 | 0.024 |

These are 27-section comparisons to the refined ray calculation. The worst local error in each fine row occurs at the final positive sample. My prediction of individual misses was wrong on that matched grid. The largest difference between contour area and volume loss over an interval was 0.185% of peak for the inactive family and 0.161% for the active one. In the active family, retaining fixed positions along the axis as the end recedes changes area by up to 0.188% of peak.

The reported pressure histories use a different table, with 300 angles and 720 distance bins. Against exact changes in enclosed area for the same sections, 6 of 618 positive intervals exceeded 0.5% locally for the inactive family and 12 of 614 for the active family. Largest errors reached 0.431% and 0.656% of peak respectively. Substituting exact volumes with the same pressure code, time samples and fitted parameters changed pressure by 0.069 and 0.097 psi RMS hot and cold in the first family, 0.041 and 0.064 psi in the second. The coarser optimization tables reached 2.96 psi RMS change. These are numerical sensitivities, separate from misses against measurements.

## What to compare

The closest two curves to the eye can still disagree about the last sliver. The test keeps three scores. Local error divides each absolute difference by the area at that sample and takes the worst. Peak error divides the largest absolute difference by the highest area anywhere on the reference curve. Integrated error adds absolute misses with the trapezoid rule and divides by the reference integral. All three are percentages. The files count positive only on one side separately when the reference has vanished.

## How to repeat the check

After the two fits, in the source folder with the pinned environment, run

```sh
.venv/bin/python level.py
.venv/bin/python level_arcs.py
```

The only C++ dependency is a C++17 compiler. The temporary library is built beside the results and deleted after the run. The sweep took 200.3 CPU seconds on one core. The parameter hash must match both fits. Input dimensions and family labels come from parameters.json and the last joint fit in each of fit0.json and fit1.json. The method and mesh request come from [section 5 of the historical reconstruction brief](https://github.com/tangle-discovery/rocket-handbook/blob/5be7fa5/bsm/lead.md#5-the-fuel-shape-an-inverse-problem-with-a-weighed-answer). The numerical choices below are our own.

1. In level.cpp, start with signed distance to the tangent lines and arcs. Advance the Hamilton-Jacobi equation at unit normal speed, using distance as the independent variable. Use fifth-order Jiang-Shu WENO differences, a Godunov flux, and third-order TVD Runge-Kutta. The sum of the radial and angular Courant numbers stays at or below 0.8. Each sector has reflected side values and three radial ghost layers with extrapolated slopes. The outer wall supplies no advancing front. Cut triangles in polar coordinates give the remaining area and the length of the zero contour. A second check compares contour integrals with the change of remaining volume between samples.
2. In front.cpp use the existing ray method, with 4,096 angles per half-slot and a 0.005 mm distance step, halving both resolutions as a sensitivity check. Differentiate remaining volume by centered differences, one-sided at the start. Compare every 0.25 mm from zero through extinction. In both methods average equally spaced midsections along the axis, first one and then 3, 9 and 27. In family 1 both methods use a shortening length times the mean section, with the mean remaining section contributing the aft area.
3. In level_arcs.py sum the exact lengths of the exposed arcs and straight portions in each plane. Use Green's theorem around the boundary for remaining area. The inert wall contributes to enclosed area only. Check 4,096 axial midpoints separately to see what 27 miss. In the burning-aft family test a second convention, keeping the sections fixed and removing the end interval as the aft face recedes. Also check the actual distance bins and angular resolutions used by fit.py, comparing changes in volume over identical intervals.

No axial component of the local speed was solved. The calculation uses a full two-dimensional grid, no reinitialization and no three-dimensional marching cubes or delta integral. The contour check is a separate finite-volume diagnostic. It does not establish the requested 3D tolerance. Neither family was refitted. Only the representative joint fits were propagated.

## Files

- prediction.md records the expectation before the first calculation. first.json times the first 1 mm run using the coarser reference.
- areas.csv and summary.json give raw curves and errors against front.cpp. The summary includes checksums and counts of local misses above 0.5%.
- arcs.csv and arc-check.json give the analytic comparison. The latter also reports the original volume-table errors and how much the moving end assumption matters.
