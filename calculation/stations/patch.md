# A tail, but which tail?

At −8.8° slip with fixed air, a tail loss leaves less room at one second than every nose loss in all 2,000 paired draws **if the lower strut retains the assumed arc**. Yet even the upper bound for LT4 is 1,422. We can distinguish an end much more readily than a motor. The [independent review](../review/patch18.md) explains why the condition matters.

The [drawing](../review/surface/aft.png) marks a spherical surface on the part left at the tank. A whole sphere can reach farther than a piece of it. I went back to the same paths and asked whether the winning motor could change if part of that sphere were missing.

| Start | Air correction | Whole sphere, LT4 | LT4 with assumed arc, bounds | At least this many draws favour a tail |
|---|---|---:|---:|---:|
| +15° | fixed | 1,837 | 1,801 to 1,849 | 1,801 |
| +15° | scaled | 1,790 | 1,750 to 1,798 | 1,750 |
| −8.8° | fixed | 1,413 | 1,406 to 1,422 | 2,000 |
| −8.8° | scaled | 1,439 | 1,430 to 1,449 | 2,000 |

Each count is out of 2,000 at one second. The bounds require that thirteen points between 30° up and 30° down from horizontal, 5° apart, remain available on the strut end at the pivot station. That condition is a guess from the view in figure 5. The actual swept patch is unknown. When I require only the horizontal point, the +15° fixed-air bounds widen to 377 through 2,000. With no information on direction they widen to 0 through 2,000.

## How to read the bounds

Measure the pivot's distance to the booster axis segment and subtract the booster radius. Subtracting the strut radius gives a lower bound for any nonempty patch. Adding that radius gives an upper bound. Any point known to belong to the patch supplies another upper bound, its own distance to the segment minus the booster radius. Take the tightest upper bound, then include the other seven gaps in both minima.

Count a unique win only if the leading motor's upper gap is smaller than every rival's lower gap by over one micrometre. In the opposite comparison, reject a possible win if even the leading motor's lower gap fails to beat a rival's upper gap by that tolerance. The end test allows ties within an end. The trial bounds can be loose because the extremes may require different patches. They are independent of the percentile bands over trial inputs.

The [full table](planes/patch.csv) gives four snapshots. The sphere column chooses which motor to follow at each time. Lower and upper loss columns separately summarize the endpoints of the paired healthy gap minus the selected gap. At +15° with the assumed arc and fixed air, the median loss for LT4 lies between 29.5 and 29.8 cm. With this same rule at 0.60 s, the lower count for LT4 is 1,959. This check concerns single losses. It provides no new evidence on the minimum number of failures that cause contact.

[Code](../source/patch.py) runs through [planeRun.sh](../source/planeRun.sh) using the drawing parameters. It reconstructs the finite booster axis from the two ends and checks the full sphere against the original calculation to within a nanometre. The original model's one-inch strut radius variation is still an assumption.
