# Four nose motors can change the answer

**First fitting estimate.** The [drawing comparison](../stations/README.md) gives the current default and explains which numbers changed.

The [drawing correction](../correction.md) removed three earlier contacts. All counts below use 1.88 inches for the moving fitting.

The first 200 paired draws with the original air correction gave no contact in any mask. I thought this might be a consequence of assuming the jets changed the air in exactly the same way even if all eight were silent. I repeated the tests with a second rule. Then I found a second problem. Even the original rule produced contact once I looked at more draws.

## A comparison at the same instant

In **Silence** choose **Rare case**. At +15° the model stops at 0.622 s with the right booster fitting against the tank. Tap the amber circle. Under the original air assumption the same draw has 0.55 inches left. The paired pictures use the same magnification. The marker locates the approximate midpoint in the oblique view. The separate section shows the shortest line in the simplified model.

Under **Air fixed** the tunnel air increment follows the nominal schedule. Under **Air scaled** I multiply that increment by the active fraction on the affected side and the active fraction across both boosters for the central body. Four losses on one side leave 4/8 of that side's increment and 12/16 of the central increment. This changes only the aerodynamic increment. The direct push and fuel accounting are identical in each pair. Both rules extrapolate beyond [the tunnel measurements](../air/README.md). They do not bound all possible air loads. The page allows failures on one side at a time for the scaled comparison.

## Contacts with all four nose motors on one side silent

Each cell counts contacts in 5,000 paired draws. The extended sample includes the first 200. The same inputs are shared across masks and rules. Do not add the counts as independent observations.

| Start | Side | Fixed | Scaled |
|---|---|---:|---:|
| +15° | Left | 0 | 0 |
| +15° | Right | 1 | 2 |
| −8.8° | Left | 0 | 5 |
| −8.8° | Right | 0 | 0 |

None of the four possible triples of nose losses produced contact in 5,000 draws per triple, side, rule and start. This larger check was targeted. Mixed nose and tail triples only have the original 200 draws per mask and the 200-draw sensitivity sweep. **Four is the smallest loss count observed with contact here.** It establishes no safe allowance. Insulation uncertainty alone could change the one-inch starting clearance. The simulated frequencies are sensitive to the assumed ranges and are not estimated flight failure probabilities.

## What was selected

All sixteen single losses still tie at release under both rules and both starts, over 2,000 pairs each. In the scaled sweep of 256 masks per side and start, the first contact by loss count at +15° took six silent units on the right, RN1 through RN4 plus RT1 and RT2. At −8.8° only eight out on the right produced contact. The corresponding 200-draw counts were 1 and 4. The full cases0.csv and cases1.csv include every pattern. The single losses have 2,000 draws, the rest have 200. Definitions follow [motion.md](../motion.md). Earliest time and first pair describe the earliest contact across the draws. Each row reports its affected side. The page also evaluates the other side at the same central load.

The selected four-loss replay uses the middle index in the list of scaled contacts that missed under fixed, on the right at +15° and on the left at −8.8°. Those are draws 3845 and 2521 counting the central case as zero. For the shorter sweep I selected the smallest loss count with contact, then the most contacts, then the middle recorded draw among contacts. Those are draws 12 and 153. The replay advances to the first nonpositive 2 ms sample and stops. Repeating the four cases at half the integration step left all four contact times unchanged at that resolution. Post-contact motion has no physical interpretation.

Reproduce after the base run from source/ with the same Python environment and the commands for airlimit.py, replay.py, aircheck.py, three.py and four.py in reproduce.sh. The latter two large comparisons are nose.csv and three.csv. The diagnostics are in review/replay.log and review/four.log. No blind outcome or forecast was changed. Open assumptions, source stations and model omissions are in [motion.md](../motion.md).
