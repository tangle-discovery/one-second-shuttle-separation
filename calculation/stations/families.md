# The uncertain tooth and the one-inch gap

In the hot case at 0.65 seconds the two best sections have nearly the same amount of fuel left. I wanted to know whether a small shift in **when** the motor pushes might still rearrange the sixteen.

With the fittings on the drawing planes, I compared three versions on the same 2,000 trials. The first follows the stand record. The others shift its timing according to the two possible families of pressure history. Here is how often LT4 alone left the smallest gap at one second.

| Slip | Air correction | Stand | Aft sealed | Aft burns |
|---|---|---:|---:|---:|
| +15° | fixed | 1,837 | 1,835 | 1,831 |
| +15° | scaled | 1,790 | 1,785 | 1,784 |
| −8.8° | fixed | 1,413 | 1,414 | 1,416 |
| −8.8° | scaled | 1,439 | 1,442 | 1,442 |

At +15° with fixed air the median loss was 29.7 cm in the original run, 29.6 cm with the aft face sealed and 29.7 cm with it burning. The ranges overlap. The longer check of **all four right nose motors silent** gave 4 contacts in 5,000 with fixed air under all three timings. With scaled air it gave 32, 31 and 34. Choosing where to measure the gap changed the answer much more than these timing shifts. Extending that conclusion to a different total impulse would require new evidence.

Try [Silence](../index.html). Choose a single motor, tap **At 1 s**, then **Evidence**. Scroll below the ranking chart. Change the instant or the motor to repeat the comparison. The two estimates in Hold change the tooth and the pressure fit. The flight picture keeps the recorded force. The extra comparisons appear only for the drawing stations.

## What changed in the calculation

* I used 100 locally retained fits per end condition. Within each block of 100 flight trials I assigned each fit once in a shuffled order. Healthy and failed runs share that assignment, as do both end assumptions and the air comparisons. The same fit supplies the paired hot and cold histories of every operating unit in a draw. The [synthetic checks](../review/shape17/README.md) warn against interpreting the spread as the true uncertainty of the motor.
* I estimated one slope per test between the open pressure and force records over the main portion from 0.10 s to the end of the web. A least-squares line through zero gives 12.46 lbf/psi hot and 12.24 cold. The pressure difference from the fitted history times this slope shifts the measured force. The change blends in from 80 to 100 ms and out from 1.30 to 1.35 s. It leaves the uncertain final tail alone.
* I kept the same two impulse constraints, timing and altitude conventions as the [original comparison](../motion.md). The fuel accounting still follows cumulative impulse. This is a conditional sensitivity test. It has no independent prediction of thrust, rise, end time, exhaust or total impulse.
* All eight gaps enter the instantaneous comparison every 50 ms. The minimum over time at 2 ms spacing still gives a complete tie between single losses. The four-nose contact counts use 5,000 draws per side and condition. I did not repeat every other combination with this timing change.

[Protected history](planes/family0.csv) and [burning history](planes/family1.csv) report counts, with loss bands in metres. The contact tables cover [protected](planes/contacts0.csv) and [burning](planes/contacts1.csv) runs. The base column identifies the fit input, the hash column the drawing input. [Code](../source/families.py) first checks that the new table lookup reproduces the unmodified motion exactly on a pilot trajectory. [The original rankings](planes/air-test/instant.csv) give proportions instead of counts.
