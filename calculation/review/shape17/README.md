# The test cases missed the region where the two fits landed

Independent agent review, 26 December 2026. This is an audit of saved results. I made no new fits and read no sealed records.

**Both recovery counts check out. The historical fits look unlike any of those trials.** I counted how many of the eleven estimated quantities lie outside the ranges from which the planted values were drawn. A fit can legitimately land outside those ranges even when the truth is inside. That is why I made the same count on the 100 held-out estimates per family.

| Aft end | Historical estimate outside | Held-out median | Held-out maximum | All eleven covered |
|---|---:|---:|---:|---:|
| Protected | 8 | 1 | 5 | 95/100 |
| Burning | 9 | 1 | 4 | 95/100 |

What changed my reading was the maximum. Even the most extreme synthetic estimate crossed fewer boundaries than either historical fit. The real contours are unknown. This comparison is a warning about applying those intervals to the Shuttle. It gives no probability that a contour is right. The synthetic trials knew the end condition and weight, and added independent errors to every fitted pressure. The scanned traces supply just 32 tabulated marks each in a window scored at 126 times.

## Does the unused tail separate the fits?

I compared the five pressure marks after the last fitted point at 1.35 s with the saved joint pressure histories. These marks were outside the score window but already public. The check is retrospective. Values in the last two columns give equal weight to each mark and use pressures rounded to the nearest psi in [display.json](../../source/display.json). All errors are RMS in psi.

| Aft end | Trace | Fitted grid | 32 marks in window | 5 later marks |
|---|---|---:|---:|---:|
| Protected | Hot | 17.61 | 19.9 | 12.6 |
| Burning | Hot | 16.73 | 19.5 | 11.9 |
| Protected | Cold | 23.93 | 22.3 | 21.6 |
| Burning | Cold | 25.22 | 24.0 | 21.4 |

At every later mark the two histories differ by at most 1 psi, against a 30 psi reading allowance. At 1.40 s both overstate cold pressure by 36 to 37 psi. At 2 s the hot histories fall to 6 and 7 psia, below their own 16 psia starting reading. The simple pressure calculation in [front.cpp](../../source/front.cpp) has no ambient back pressure term. Treat that last tail with caution. These points give no credible preference between the families.

The [conditional cold errors](../../summary.json) of 49.2 and 45.4 psi both exceed 40 psi. The cold rate used the cold trace. The smaller joint errors came after both traces entered the fit. The reported mass errors also reproduce, within 0.41% of both weights, but [fit.py](../../source/fit.py) penalizes deviations from 77 lb with a 0.045 lb scale. That target is the midpoint of the two observed weights. Agreement with those weights is largely built in.

## How to check

From the workspace root run `python review/shape17/check.py --one` then `python review/shape17/check.py`. The first protected-family check took 0.066 CPU seconds using NumPy 2.4.4 on one thread. [Results](results.json) include the parameter SHA-256. [Code](check.py) checks it against the source file and tests the reported RMS and mass errors.

I followed the saved [round two plan](../recovery-followup.md). I recomputed the scales from [299 prior rows per family](../../recovery/coverage.csv), then used the 190th of 199 calibration scores and checked the [100 evaluation rows](../../recovery/weighted.csv) including stopped fits. For the boundary counts I recovered the normalized random draws from the saved seed rule in [recovery.py](../../source/recovery.py), checked their median absolute offsets against [weighted.json](../../recovery/weighted.json) and added the saved signed errors. I counted coordinates outside the original rectangular ranges, omitting the extra overlap constraint. The boundary count was chosen after reading the results. No new blind test was conducted.
