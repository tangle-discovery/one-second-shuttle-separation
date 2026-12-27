# The check that failed twice

The [independent agent](independent-check.md) took the input file alone. Its straight-line force integral over the full scan exceeded the reported action impulse by **3.03% hot and 3.86% cold**. Both miss the 2% allowance. A second agent who knew the directions also missed those totals. Reading the pressure at the specified web endpoint gave 1,879.2 and 1,620.8 psia, within 0.4% of the published 1,886 and 1,617. This verifies interpolation at a supplied time, not the ability to predict that time.

## Which interval is being integrated?

[The open qualification report](https://ntrs.nasa.gov/citations/19950018020), extract pages 3 and 4, shows the action interval starting at the beginning of web action and ending down the pressure tail. The printed total time ends at half the pressure at web end. The action interval continues beyond it. The numeric end threshold for action is not printed in that diagram. A two-second integral counts both the initial rise and the long tail.

The raw integral restricted to the specified web interval alone misses by just −10.5 lbf s hot and −26.2 cold. To test how the larger discrepancy might arise, I moved the assumed end down the falling pressure curve from 15% to 5% of peak. The calculated error ranges from −2.34% to +0.48% hot and −1.32% to +1.24% cold. At 10% the misses are −0.83% and −0.09%. This is an after-the-fact interval sensitivity test. It cannot make the independent gate pass. No adjustment to the curves or the forecasts. See [all integration windows](../recovery/clock.csv).

## Why the first travel estimate disagreed

The original parameter file listed unsigned direction components. The analyst interpreted all eight thrusts as pointing aft. The brief, as later corrected, specifies that the four tail motors push forward. Repeating the analyst's own calculation with only that axial sign changed produced the middle column below. I made that correction, so the middle column is not independent. The last column is the original maker calculation.

| One left motor lost | Agent, original | Sign change alone | Original path solver |
|---|---:|---:|---:|
| LT1, nose down | 6.180 m | 7.027 m | 6.871 m |
| LT1, skirt down | 1.132 m | 0.579 m | 0.553 m |
| LN1, nose down | 3.400 m | 4.523 m | 4.444 m |
| LN1, skirt down | 2.920 m | 2.122 m | 2.084 m |

All four values are at 1.0 s with no air loads. Keeping the fore and aft couple explains most of the discrepancy. Force normalization, offsets, residual thrust, mass history and direction conventions still differ. Use `python review/check1.py source/parameters.json` for the original agent code and `python review/sign.py source/parameters.json` for the sign change. The crew question concerns surface clearance. No travel-only check verifies contact.

A [second independent agent](independent2.md) received the direction convention before computing. LT1 yielded 6.933 m and 0.562 m, LN1 gave 4.490 m and 2.105 m. All four differ from the original path solver by less than 2%, inside the 5% travel allowance. The whole-impulse requirement remains open.
