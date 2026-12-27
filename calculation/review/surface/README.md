# The fitting that missed

Independent agent review of the surface model. The only paper used was the keeper's open extract of [NASA 19760006102](https://ntrs.nasa.gov/citations/19760006102), section II C, printed pages 4 and 5 and figures 1, 3, 4 and 5. No result pages were used. These are checks on selected existing trajectories. They supply no estimate of flight risk.

**Figure 4 reads 1.88 inches.** Both digits after the point have two enclosed holes. The reviewed model used 1.39. On the selected right booster replay, fixing that transcription alone turns the apparent contact at 0.600 s into a gap of 12.22 mm. The closest the fitting gets in 1.4 seconds is 6.40 mm. That is a large enough change to withdraw this example as evidence of contact.

![Native scan of the two eights enlarged six times without smoothing](glyph.png)

## Which of the two inches?

![Figure 4. The upper arrowhead touches the outside of the hatch. The lower touches the booster fitting.](leader.png)

In the [wider view of figure 4](attachment.png), follow the leader to the right of the joint. The upper arrowhead touches the exposed side of the striped one-inch tank insulation. The lower touches the booster fitting. At column 2070 of the original 3600 by 2688 pixel scan, turned clockwise, the centre lines fall near rows 1308, 1332 and 1384. This makes the gap about twice the drawn insulation thickness. The dimension text carries more weight than the scale of this sketch.

* The strongest reading is 1.88 in to the exposed surface. Page 5 says the calculation omitted insulation, which would make a calculated distance to bare metal one inch larger. An insulated gap of 1.88 in corresponds to 2.88 in to bare metal. Subtracting another inch from the drawing risks counting it twice.
* As a stress test, read the 1.88 in as bare clearance and reduce it to 0.88 in. Keep the same tank capsule and vary only the initial offset of the moving fitting to isolate that choice. This does not model an extra layer on the whole tank.
* The other leader at the lower left of figure 4 marks 1.00 in between the tank fitting and booster skin. That distance is independent of tank skin insulation. Leave it alone. Page 4 explicitly describes the skin pair using the outside of the insulation. The reference surface of the separate 166.5 in model radius could not be verified from these pages.

## Replaying the four selected cases

The table gives the first affected-side contact within 1.4 s using each initial booster fitting gap. All four contact pairs on that side are checked at each 2 ms sample. The other three pair distances use the original records.

| Draw and air rule | Original 1.39 in | Drawing 1.88 in | Stress test 0.88 in |
|---|---:|---:|---:|
| Right 2767 fixed | Clear | Clear | 0.598 s |
| Right 2767 scaled | 0.600 s | Clear | 0.456 s |
| Left 3003 fixed | Clear | Clear | 0.510 s |
| Left 3003 scaled | 0.604 s | Clear | 0.404 s |
| Right 12 scaled | 0.888 s | Clear | 0.694 s |
| Right 153 scaled | 1.370 s | 1.370 s | 1.370 s |

Draws 12 and 153 stay clear with fixed air in all three branches. The contact on 153 is between skins. These examples were selected before this check. Recompute the full paired counts before inferring the least number of losses.

A different control keeps the 1.88 in mount fixed and supposes the entire tank lacks an inch of insulation in the model. Grow only the tank surface by one inch. Subtract 25.4 mm from the skin pair and moving fitting distances. Leave the tank fitting and stub alone. This shifts first touch on 2767 to 0.590 s fixed and 0.454 s scaled. The skin contact on 153 moves to 1.240 s. In motion.cpp changing tankRadius alone silently moves the fitting too, because its offset depends on that radius. A test of this control must decouple the offset from the surface.

Location also matters. The axial station 530 in is guessed. On scaled draw 2767 the moving fitting's minimum changes from 0.42 to 12.81 mm between stations 510 and 550 at the drawing gap. Local bisection puts first grazing at about station 508.5, or at 1.622 in clearance if held at 530. The ±20 in offsets are guessed stresses applied to the moving fitting alone. The drawing shows a face with finite length. A single point cannot test both edges. Obtain station and extent before claiming this contact is robust.

## Aft checks

The [figure 5 detail](aft.png) closes two independent dimension chains to the same horizontal distance in inches. 53.245 + 35.505 = 76.380 + 12.37 = 88.750. The lower pivot EB-7 lies 57.00 in down. Inboard means positive lateral offset on the left booster and negative on the right. The code has those signs. At zero radius perturbation the signed distance to the full spherical envelope at release is hypot(88.75, 57) − 75.10 − 15.31 = 15.068 in. Moving the booster one inch down alone reduces this to 14.531 in.

Page 5 calls for a section of a sphere. A full sphere at the same centre and radius supplies a lower bound on the gap to any such patch. If it touches, check whether the closest radial direction actually belongs to the patch. At release the direction toward the booster axis is 32.7° above horizontal. The scan gives no verified swivel limits. The aft station 1680 is guessed. The tank aft hemisphere agrees with the idealization in figure 3, whose actual tank profile is shorter. The capsule omits the ring, other stubs and bracket. Page 5 dismisses some of these based on the expected downward and rearward motion. A changed trajectory can break that assumption.

## Reproduce

Run `python review/surface/recheck.py` with the bundled [replay extract](original.json.gz). Compare [the recorded output](recheck.txt). Each included case retains its affected side's 701 poses and distances from the original source/scaled.json, along with the relevant flight fields from source/parameters.json. The script recovers the noseward axis from the two ends and reads the stored twist. The twist acts first in booster coordinates, followed by the shortest rotation of the axis into tank coordinates. It rotates a changed mount point with the booster and measures the shortest distance to the tank capsule. The largest reconstruction difference at the original gap was 0.0131 mm rounded up. The input pose and distance records are rounded. Any continuation below zero is only a mathematical extrapolation.

| Input reviewed | SHA-256 |
|---|---|
| open/R5.pdf | ad60cb089cac581d2dc3be8ad734610dd7043812ea50c695127e38a48ce8b3d8 |
| source/parameters.json | 52b4fe745a1974defa3e631599cd02165180d364d87e67cc15891ab264b9f21f |
| source/motion.cpp | c056d05ceeec0621c48ca51542963f044171fbe34523e62495ebc9b2148daf68 |
| source/scaled.json | db0d93defacec58970d3766bcecf50c99f9761af7dd9b688130d52cf7f30be78 |

Figure 4 crops use the native one-bit image on printed page 19, rotated clockwise. Pixel bounds in left, top, right, bottom order are (2242, 993, 2560, 1048) for the digits, (1920, 928, 2770, 1440) for the leader and (1190, 890, 2830, 1950) for the joint. Figure 5 uses (420, 1740, 2240, 3260) on page 20 without rotation.
