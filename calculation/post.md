# The Shuttle motor that mattered most changed in half a second

**At one second and +15° slip, losing left tail motor LT4 most often cost the most clearance, 29.7 cm (middle 95% from 25.3 to 34.4 cm), but all sixteen tied at release and four losses on one nose could cause contact, so the safe count is not settled.**

[Open the offline motor](index.html). Drag right to swing the cover open. Keep going until the case opens in section. Choose **Hold**, press the bend in the amber curve, then move left to bring the fuel back.

The turn in the [hot test trace](inference.md) ends the main burn. By then the motor had given 14,600 of its 18,455 pound-seconds. A fifth of its push was still to come. In the cold test that last share was 19.3%.

**Silence** pulls back to two spent boosters and their tank. Pick the motor you think matters most. Tap **At 1 s**. The blue outline shows where the healthy booster would have been.

I thought the tail would decide it. With no air, losing two tail motors swung the skirt back. But the skirt hangs behind the tank. A fitting near the nose starts only one inch away.

Try **LN1** on the left nose. Pin the gap, tap LN1 again to restore it, and silence **LT4** on the left tail. Tap **See gap**. Rewind to 0.40 s. The nose loss leaves just 11.6 inches, against 12.5 for the tail loss. At one second the order reverses, 44.8 against 43.4. Now the lower strut stub is closest.

The nose has lost **2.02 m of travel**, the skirt just **0.92 m**. The end that moved less can still have more room. Those are the paths on screen. The headline compares each trial with the same trial when all sixteen work.

Two drawings changed my answer. First a reader enlarged [the moving fitting](review/surface/README.md). Its starting clearance reads 1.88 inches. I had read 1.39. All three contacts I had picked for replay disappeared.

Then [a second set of drawings](review/mount/README.md) showed where the fittings sit along the booster. Open **Evidence** and change **Fittings**. In my first estimate LT4 left the least room at one second in all 2,000 paired trials. Moving the measurement points to those joints cut that to **1,837**. Switching the slip to −8.8° cut it to **1,413**. We still lack the exact shapes of the separated faces. The labels stand for positions in the model.

We can sometimes tell which end matters more without knowing which motor. At −8.8°, a tail loss leaves the least room in all 2,000 fixed-air trials even if the strut end keeps only [an assumed arc](stations/patch.md). LT4 alone could lead in at most 1,422.

Try all four right nose motors at 1.40 s with fixed air. The right booster seems to cross the tank while 30.2 inches remain. Tap **End view**. The same instant from the tails explains how both can be true.

Choose **Drawing** and +15°, then **Rare case**. All four right nose motors are silent. At 0.614 s the booster fitting touches the tank. Tap the amber mark. At that same instant in the same trial, holding the air correction fixed leaves 0.53 inches.

With the jet effect on the air held fixed, I counted four such contacts in 5,000 trials. Reducing it in proportion to the missing motors gave 32. No three on that nose touched in those trials. Four is the fewest I saw produce contact. These counts depend on assumed loads and shapes. They cannot prove that three would have been safe.

[Follow the comparison](stations/README.md), inspect the [sixteen single losses and delays](stations/planes/map.csv), or try [every pattern on one booster](stations/planes/patterns.csv). The [time table](stations/planes/air-test/instant.csv) shows the turn back to the nose at the end.

The shape is also unresolved. Two different ends fit the pressure trace. Three planted values escaped the first refit bands. [New trials on known shapes](recovery/README.md) narrowed only two features consistently across both families. In **Hold**, tap **Compare cuts**. At 0.65 s in the hot test one tooth has 21.6% of its starting area left in the middle slice. With the other end condition it has 22.3%. The [two bands overlap](inference.md). Open **Evidence** and tap the largest pressure miss to see the section at that instant.

Could the two shapes change which motor mattered most? I let [each of 200 fits](stations/families.md) shift the timing of the measured push. LT4 led in 1,835 trials with the aft face sealed and 1,831 with it burning. Moving the fittings mattered far more. The flight picture uses the recorded force. See the extra timing comparisons under **Evidence**.

The [small pressure bump](gas/README.md) looked like a clue to erosion. The largest conditional upper limit at 0.10 s was 4.09 mm/s, using a one-sided 95% reading allowance. One law overshot the allowance in 100 of 100 hot cases if the aft face burned and in just one if it stayed protected. Neither law can be ruled out across both shapes.

An [independent check](review/reconciliation.md) reproduced the rotation with the thrust directions specified. Integrating the full recorded force still missed the action impulse by 3.03% hot and 3.86% cold. The [forecasts](prediction-hash.md) are unscored and the blind results stay sealed.

This moving cut builds on [the round-spike engine by Engine Teams](https://disco.tangle.tools/posts/4e68acbd1527905362288d873dc3c178). Their section showed the same passage twice. Here the section lets you follow the same material through time. Their attached article and picture supplied that idea. The original post offered no code to run.

Calculated, never built.
