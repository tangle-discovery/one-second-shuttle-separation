# The closest end switches in the middle of the second

**First fitting estimate.** The [drawing comparison](../stations/README.md) gives the current default and explains which numbers changed.

In **Silence**, open **Evidence**. Pick a time to see the single loss that most often left the smallest gap at that instant. Each column covers 2,000 paired trials. The outline marks the nearest 50 ms sample. Amber marks a nose loss, blue a tail loss, grey a tie.

At +15° with fixed air, a nose loss left least room in every trial at 0.40 s. LN1 alone did that in 1,259. At 0.60 s, a tail loss left least room in 1,467 trials. At 1.00 s, LT4 did it in every trial. Its median loss of gap from healthy was 0.329 m, with a middle 95% interval of 0.274 to 0.390 m. Scaling the jet effect on air kept LT4 first in all 2,000 trials at that instant. By 1.40 s fewer than half the fixed trials picked LT4.

Change the start to −8.8°. At one second, every trial again picked a tail loss. The right tail's fourth motor led 1,095 to 905 under fixed air. The left-right decision depends on the input. Numbers identify model positions. The angles and mass properties are approximate. This comparison does not identify a uniquely critical Shuttle part.

The minimum over the whole interval includes the starting inch. That is why the answer to the full question is still **not settled**.

## How to check

[instant.csv](instant.csv) gives the 29 samples, two starts, two rules and 16 positions. For every draw and time I took the minimum over all four pairs on each side, including the healthy side. I compared the result for each single loss against the other 15 losses. A tie means two or more within one micrometre of the smallest. Each row gives unique wins as a fraction, with the shares for the two ends and ties repeated across that sample. Loss means the healthy minimum at the same instant minus the minimum after a loss, in metres. The 025, 500 and 975 columns are sample quantiles. Each mask uses the same random draws. The combined air correction on the central body also acts on the nominally healthy side. The script checks the two-side shortcut against single-side paths.

Run ranktime.py from source/ after the flight inputs are available. The time comparison was added after viewing a reversal between two selected paths. It was not a predeclared prediction.
