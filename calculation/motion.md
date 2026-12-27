# The inch they all share

**First fitting estimate.** The [drawing comparison](stations/README.md) gives the current default and explains which numbers changed.

The skirt can move back toward the vehicle while the nearest fitting is already moving away. That was the point at which I stopped treating the skirt as the answer.

Switch off LT1 in **Silence** and choose **At 1 s**. Then put it back and switch off LN1. The cyan outline follows the healthy booster. The change is easier to see at the nose. The number beside the ghost is the difference in downward travel at the selected end. The number by the clock is the shortest distance between any of the eight pairs of model surfaces at that instant.

## The check without air

| Left motors missing | Nose down at 1 s | Skirt down at 1 s |
|---|---:|---:|
| None | 6.49 m | 1.48 m |
| First nose | 4.44 m | 2.08 m |
| First tail | 6.87 m | 0.55 m |
| First two tail | 7.26 m | −0.37 m |

These are new calculations in path-checks.json. The force and the turn compete. Lose a nose motor and the booster translates more slowly, yet the change of pitch carries the tail farther down. The end of the skirt hangs behind the external tank. Counting a reversal of travel as contact would give a false answer.

## Which distance

For each side the [1975 study](https://ntrs.nasa.gov/citations/19760006102), open section II C and figures 3 to 5, led to four tests. The two skins are capsules. A point on the tank fitting faces the booster skin. A point on the forward booster fitting faces the tank skin. A sphere around the bottom strut pivot faces the booster skin. The minimum over time includes the starting instant, when the tank fitting has just one inch of clearance. The other forward gap starts at 1.88 in, the [corrected reading of figure 4](review/surface/README.md). The arrow appears to start at the outer insulation surface. Subtracting the thickness again could count it twice. The model radius still has an uncertain reference surface.

The lower strut pivot is placed 88.75 inches inboard and 57 inches down from the booster axis. The 88.75 comes from 53.245 plus 35.505 in figure 5. Its radius to the separation plane is 15.31 inches. I approximate the spherical patch by a full sphere. The estimated stations 530 and 1680, centre spacing 251, rounded ends and a single 75.1 inch booster radius are simplifications. The tank radius uses [IA142](https://ntrs.nasa.gov/citations/19780072070) table III. The 45 m illustration adds surface details and a tapered nose that are absent from the distance calculation. The tank represents the central vehicle. No orbiter mesh, plumbing or insulation tolerances have been checked.

## How the paths were calculated

Three free rigid bodies use vehicle axes forward, right and down. Their initial rotation is shared, including the velocity due to angular rate at each displaced mass centre. Gravity cancels as a common acceleration. The solver advances translation with a centred acceleration and attitude with a normalized quaternion, at 0.5 ms. It revises the force inputs and computes signed distances every 2 ms. The browser interpolates 50 ms poses. The gap history in the browser is rounded to millimetres. Use the files for the minima. A negative minimum after first touch is an extrapolation without collision physics.

The two initial states use Table 1 of the 1975 study. Start 0 is design, with 15 degrees of slip. Start 1 is the no-malfunction extreme with −8.8 degrees. This second state is a sensitivity case when paired with faults. The study also specifies 30,000 lbf of residual thrust. Its linear decay over 0.65 s is guessed. Main acceleration is taken as 0.9 g. Central mass, inertias and location of the mass centre at the moment reference are assumptions. The central body follows the average air environment of a prescribed departure, so its response is shared by paired cases and does not follow the separation error. Both sides can therefore be evaluated together. A direct comparison with the other side healthy is in path-checks.json.

The force profile comes from the two stand readings, rescaled to each test's two impulse totals. Add 660 lbf in flight, reducing that addition linearly below 2,000 lbf as an assumption. Use one hot and cold mixture across a draw. The two shapes share the same measured thrust evidence, so they do not produce separate flight force estimates. Each silent unit retains 34.93 kg. Roll and pitch inertias are held constant. The 1975 comparison uses its separate thrust pulse, 125 ms delay, 19 and 42 degree directions and earlier station estimates. The linear tail gives about 4,667 lbf s per cluster, versus 4,000 in figure 2. This is a known approximation.

The pitch arm check from 64 balance rows is 192.90 inches and the median side to normal ratio is 0.34272. These check the tunnel transcription. They do not fix each motor's offset. The model uses the corrected stations, opposite axial components at the two ends and the approximate offsets in the open figure 1. The [2025 report](https://ntrs.nasa.gov/citations/20240016417), figures 8 and 9, confirms that an offset induces roll. The hardware that is closest on the newer rocket is different.

## What the air data can tell us

See the separate IA111 and IA142 notes for the scanned rows. The lookup uses downstream, outward and downward displacement, relative pitch and yaw. A grid blends the five nearest measured settings with inverse squared distance weights. Length scales of 180, 90 and 90 inches and angular scales of 6 and 5 degrees are estimates. Within a grid cell the code interpolates a simplex. The small-angle attitude coordinates come from the nose axis. Values outside the lookup domain stop at the edge.

On the left at 15 degrees, IA142 supplies the measured change in air loads. IA111 supplies the missing axial and roll terms and distant unpowered loads. The powered change beyond 200 inches is held at the boundary and fades with the reference thrust. On the right, add the unslipped change to IA111 with lateral signs reversed. For negative slip, the +5/+10 group is reflected, exchanging sides and reversing lateral coefficients. Central loads for the second start interpolate from the two available groups. The central reference path uses estimated movements of 4, 2 and 5 metres times seconds squared. Keeping the air increment when one motor goes out follows the brief. Extending that assumption to every motor out is a much larger extrapolation.

## What the bands mean

Each trial uses the same input draw with and without the loss. These ranges are assumptions, not measured flight probabilities. Draw uniformly over the 1270 to 1322 inch balance range and 13 to 15 million kg m² transverse inertia. [Table 3.14](https://ntrs.nasa.gov/citations/19900003335) gives 1314.84 inches for the motor alone. The whole booster balance remains unknown. Other uniform ranges are ±5% dynamic pressure, ±25 to 45% air scale depending on side and start, ±2 degrees air lookup angles, ±1 and ±2 degrees in the thrust direction, ±12 ms common delay, ±1 inch effective stub radius, ±20% residual and ±2% motor strength. The clock samples the central case separately. Mirrored motors share strength perturbations.

Read map.csv for the 16 silent or late trials per start with 2,000 draws. Bit zero in patterns.csv is nose 1, bits one through three the other nose units, and bits four through seven the tail. All 256 masks on each side and start have 200 draws. The path column holds 29 samples at 0.05 s spacing. Each row gives nose and tail movement in forward, outward and down order in mm, relative roll in mrad, then the four gaps in mm in the order above. A blank first contact means no contact in the central calculation. The contact count is separate. The 025, 500 and 975 columns give paired quantiles. Central values are an extra run at the midpoints. The late case delays a single thrust history and its mass change by 100 ms.

The unique-worst statistic counts a win only if no other motor is within a micrometre of that minimum. A tie counts for nobody. The sensitivity file uses the Jansen estimator with 512 pairs per start. Undefined means the output had effectively zero variance. The factors describe these input ranges only. No sign-off or confidence bound on Shuttle safety follows from this experiment.

## What changed in the second calculation

The first look-up assumed a booster followed one reference line. In the tunnel at 15 degrees of slip, changing only booster slip from 15 to 11 degrees changed the inward side coefficient magnitude from 0.09720 to 0.02528. I replaced the single line with a lookup that follows the booster. See IA111 runs 1515 and 1526. The second calculation confirms a tie, with no unique winner in 2,000 paired draws for either start. None of the 256 masks on either booster closed a modelled gap in 200 draws per mask at either start within 1.4 seconds. This includes the implausible case of eight motors missing. It exposes a limit of the calculation. The assumed air increment and the limited time span make that case especially uncertain.

For a first left nose loss at the design start, the median loss of downward nose travel at one second was 2.01 m, with a middle 95% range of 1.77 to 2.28 m. The skirt gained 0.59 m. The first left tail loss instead cost 0.92 m of skirt travel, range 0.82 to 1.04 m. Both had the same one-inch minimum as the healthy case. With all four left nose motors out the lower 2.5th percentile of the shortest gap fell to 16.7 mm. That is smaller than the starting 25.4 mm even though no single loss ranked first.

For the lower strut gap alone, the total sensitivity index of motor position is 0.73 in the design state. At the other start the largest index is 0.62 for the assumed stub radius. More drawings of the joint would do more for that answer than extra digits on the force trace. The total indices need not add to one.

## More draws changed the answer

The no-contact result above refers only to the original 200 draws per pattern. A separate, larger check found contacts with all four nose motors silent on one side, even with the original air rule. At the +15° start on the right, one draw in 5,000 touched. Reducing the air increment with the number of active motors raised that to two. See [the paired comparison](air-test/README.md) for how the two calculations differ and how the replay was chosen. The selected replays use the solver’s 2 ms records, rounded to 0.01 mm for distances. A separate check halved the integration step on each selected case. The screen's other paths remain at 50 ms intervals.

## A clue from recovery

A [recovery paper](https://ntrs.nasa.gov/citations/19850008599) suggests a whole booster balance point near station 1,272 at reentry. The [source review](review/balance/README.md) explains the event and the age of the data. I held the balance and the two inertias fixed in two additional populations. See [the original mass](air-test/balance2.csv) and [the later mass](air-test/balance3.csv). The dimensions of the outer surfaces stayed fixed. The loads, time step and random sequence stayed the same.

| Assumed mass and inertia | Right nose at +15°, fixed and scaled contacts | Left nose at −8.8°, fixed and scaled contacts |
|---|---:|---:|
| Original range, 79,406 kg | 1 and 2 | 0 and 5 |
| Station 1,271.86, 79,406 kg | 1 and 10 | 0 and 53 |
| Station 1,272.05, 87,090 kg | 1 and 7 | 0 and 16 |

Each cell uses all four nose losses and 5,000 paired draws per rule. Each alternative also tests healthy flight, all fore triples at 5,000 per triple and singles at 2,000 per motor. No fore triple touched. All singles tied over the whole interval. The two checks change several mass properties together. They show sensitivity without identifying its cause. See weight.py. The last four columns report nominal fixed-rule travel losses in metres and overall gaps in inches. The 0.402 s column linearly interpolates the minima at 0.40 and 0.45 s. The display instead interpolates each pair before taking a minimum.

The [instant-by-instant result](air-test/instant.md) explains why the answer changed with time. [Independent balance checks](conservation/README.md) test the motion integrator. The maximum relative error across their six loaded checks at the map's 0.5 ms integration step was 5.63 × 10⁻⁹.
