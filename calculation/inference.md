# Two different ends fit the same second

When the aft end was allowed to burn, the hot fit carried over to the cold motor with a 45.4 psi error. With that end protected it missed by 49.2 psi. Only the cold rate moved. Both fits used the recorded rise through 80 ms and the handbook's separate cold gas constant estimate. This is a conditional prediction.

| Aft end | Hot RMS | Cold RMS | Joint mass | Hot fit alone, cold RMS |
|---|---:|---:|---:|---:|
| Protected | 17.6 psi | 23.9 psi | 77.00 lb | 49.2 psi |
| Burning | 16.7 psi | 25.2 psi | 76.99 lb | 45.4 psi |

The surprise was what had to change to get those low errors. Both fits ran against the lower limit on slot width. Both needed a fast effective rate. When I tried the published reference with the handbook temperature correction and fixed gas estimates, holding the trial taper and runout, the errors grew to 93 to 107 psi. That trial changes several assumptions. It cannot tell us which was responsible. Neither fitted family identifies the flown shape.

## Where to look for the miss
The planted trial came first. A wrong branch of the corner calculation made pressure jump when a vane disappeared. Fixing the side and arc test removed the jump. The local intervals still missed three planted quantities. The refit intervals missed three with the pinned wheels. On the system libraries they missed two. The largest change in RMS was 0.76 psi. The forecast files matched byte for byte. The noise statistic at the true shape is consistent with the measurement error. This does not rescue the recovery test. Narrow local bands near a constraint are particularly unreliable.

Readings are my visual estimates from NASA [19950018020](https://ntrs.nasa.gov/citations/19950018020), printed 5-4 to 5-7. Pressure marks overlap. Where the line is hidden, the nearest visible marks guide interpolation. The reading allowances of 30 psi, 300 lbf and 8 ms are estimates. The last sparse tails are approximate. Raw force to two seconds integrates to 19,015 and 19,127 lbf s, 3.0 and 3.9 percent above the printed action impulses. The action endpoint and scan baseline matter. Never count the normalized clock as an independent impulse check.

The computation uses distances to a rounded bore, slot and tip in 1/32 of each slice. The outside is inhibited. Axial quadrature changes depth near one end and allows taper. It approximates the distance across slices and treats aft recession as a length correction. It has no independent 3D level set yet. A volume balance with gas storage follows the recorded rise. The first 80 ms are imposed, with an unmeasured source. After that, mass conservation includes gas inventory. The residual in summary.json is a numerical accounting check only. RMS uses 0.10 through 1.35 s in 10 ms steps. The trace points have fewer independent readings than those steps.

Bands are 2.5 and 97.5 percentiles of 100 local refits per family. Perturbations are piecewise linear with 30 ms knots and one time shift per trace. Both end choices must remain visible. The local intervals omit model discrepancy. Columns in bands.csv are inches except rates in inches per second and characteristic velocities in metres per second. Aft 1 means burning. Results and code are tied to the SHA-256 of parameters.json.

## A second recovery study
The smallest passing rounding tested changed from 0.15 in to 0.45 in when the end condition changed. The almost sharp trial missed the cold limit under either assumption. New recovery intervals covered all eleven inputs in 95 of 100 fresh synthetic evaluations per family, but only the tip and the rounding had intervals narrower than their original sampling widths in both families. See [the separate sensitivity analysis](recovery/README.md). This does not validate the local bands on the scanned firings.

## Two teeth at the same instant

Open **Hold**, choose **Compare cuts** and drag through the bend in the hot pressure trace. At 0.65 s the protected case retains 21.6% of its original fuel area in the middle slice. With the aft face burning it retains 22.3%. The two intervals overlap. These area fractions differ from the remaining impulse and from the fraction of the entire fuel mass left.

For each of the 100 accepted refits per family, [the section calculation](source/edges.py) combines its own shape and recession at 10 ms intervals. Across a half sector I integrated area with 96 equal angular intervals and divided by its value at release. [Section history](recovery/section.csv) gives the median and the middle 95% of those ratios. The coloured edge separately reports the pointwise median and middle 95% at each angle. A median edge need not be the contour of any one fit.

An [independent agent](review/shape17/README.md) found eight and nine of eleven historical estimates outside the ranges used to generate the synthetic tests. No synthetic evaluation exceeded five. The traces give little reason to choose between the two families. The mass check uses a strong penalty centred between the two published weights. The calculation omits ambient back pressure in the late tail and falls below ambient by two seconds on the hot trace.
