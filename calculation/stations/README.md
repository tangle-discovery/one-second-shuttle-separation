# A drawing changed the answer

I moved the places where I measured clearance and left the forces alone. At one second in the +15° case, the fourth left tail motor went from the worst loss in all 2,000 draws to the worst in 1,837. That falls short of the required 95%. The [drawing check](../review/mount/README.md) gives the evidence and links to the originals.

Open [Silence](../index.html), tap **Evidence**, then **1.00 s**. Reopen the chart and change **Fittings**. The first estimate measured at booster stations 530 and 1680, in inches. The default uses 442.675 at the forward joint, 1515 at the aft tank frame, and a cylinder starting at 395 instead of 460. These are reference planes. The edges of the separated fittings and the strut pivot remain estimates. The original [clearances](../review/surface/README.md) are the same in both cases.

## Which motor?

For each draw take the smallest of the eight gaps on both sides. Subtract that gap from the healthy minimum **at the same time**. The band is the middle 95% of these paired differences. A negative value means more room. The motor count credits only a unique smallest gap. Ties stay in the denominator. The columns below refer to the same motor, LT4, at one second.

| Slip | Jet effect on air | Least room out of 2,000 | Median lost cm | Middle 95% cm |
|---|---|---:|---:|---:|
| +15° | fixed | 1,837 | 29.7 | 25.3 to 34.4 |
| +15° | scaled | 1,790 | 31.5 | 26.9 to 36.4 |
| −8.8° | fixed | 1,413 | 31.9 | 17.2 to 37.7 |
| −8.8° | scaled | 1,439 | 33.6 | 19.9 to 39.8 |

The [instant table](planes/air-test/instant.csv) repeats this every 50 ms. At +15° with fixed air and 0.40 s elapsed, 1,333 draws picked a nose and 667 tied. LN1 just edged LN2. At 0.60 s, LT4 led in 1,969 trials. By 1.40 s, every draw picked a nose again. These are labels for approximate nozzle positions. The actual order is **not settled**.

Now take the minimum over the **whole** trajectory. All sixteen single losses tie in every draw at one inch at release. No sole worst. Median gap lost 0 cm, middle 95% 0 to 0. [Silent and delayed](planes/map.csv) gives the closest pair and time on the central path, counts by surface, and travel and minimum bands. [Checks](planes/path-checks.json) include reflection and a shorter step. [Sensitivity](planes/sensitivity.csv) concerns the specific output named there.

The [partial strut test](patch.md) asks how much of this ranking survives if the true surface covers only part of a sphere.

The [timing test](families.md) follows both surviving fuel families into the same comparison.

## How many?

The [fixed sweep](planes/patterns.csv) held the air correction fixed. No contacts in 200 trials for each of 256 patterns, each start and side. With a smaller jet correction as motors go silent, [start 0](planes/air-test/cases0.csv) and [start 1](planes/air-test/cases1.csv) both have two contacts in 200 for mask 15 on one side. Mask 15 means the four nose motors. See [methods](../motion.md) for mask and path units and [air comparison](../air-test/README.md) for the two rules. Start 0 is +15°.

I then checked [all four nose losses](planes/air-test/nose.csv) against [every three of those four](planes/air-test/three.csv). Each cell below counts contacts in 5,000 draws of the four. Every triple gave zero. Other triples had only the shorter sweep.

| Slip | Side | Fixed | Scaled |
|---|---|---:|---:|
| +15° | left | 3 | 5 |
| +15° | right | 4 | 32 |
| −8.8° | left | 13 | 146 |
| −8.8° | right | 0 | 0 |

Four on the same nose is the fewest I found that could touch. It does not establish that three are safe. The frequencies depend on assumed input ranges and two uncertain air rules. In **Rare case**, the [longer check](planes/four.log) plays draw 2482 on the right or 2687 on the left. **Other draw** shows [examples from the sweep](planes/replay.log). Sections stop at the first sampled contact, 2 ms spacing.

## How much do the offsets matter?

I also tried the load points 447 and 1511 with the cylindrical surface extended to 410 for the tank fitting only. The [nominal result](nominal00-rank.csv) gives LT4 1,720 times. Adding independent uniform shifts of up to 20 and 50 inches at the two stations, shared across losses, gives [1,412](stress00-rank.csv). Those widths are guesses. In these filenames the first digit is the start and the second is 0 for fixed air or 1 for scaled. These checks use the first input hash plus the changes in [stations.py](../source/stations.py).

The default [parameter file](planes/source/parameters.json) comes from [placements.py](../source/placements.py) changing only three numbers in the [first estimate](../source/parameters.json). The respective hashes start f6970c9b and f237a364. No blind outcome was opened. A dimensioned view of the actual freed faces and a measured change in loads for a lost cluster could change both answers.
