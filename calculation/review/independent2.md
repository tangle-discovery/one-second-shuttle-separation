# A second calculation by an agent

Before running, I expect losing a tail motor to leave under one metre of downward travel at the skirt after one second. Losing a nose motor should give over two metres there. The sign follows from the long moment arm of the fore and aft groups about the booster mass centre. I expect each raw force integral to fall within 2% of the listed impulse and each web pressure to match within 30 psi. These are checks of transcription and dynamics, not blind tests against unexamined NASA records.

Input at the time of this forecast was source/parameters.json, SHA-256 `52b4fe745a1974defa3e631599cd02165180d364d87e67cc15891ab264b9f21f`. The forecast uses only this file, the task set for this check and the project brief, which includes rough travel estimates. I did not look at the maker's calculation.

## One second after release

These are downward displacements of the left booster centreline ends in the moving ship frame, in metres. Each point starts at zero down. They measure travel, which alone cannot establish a collision. Extra digits let another solver check the arithmetic.

| Silent motor, first in its group | Nose | Skirt | Nose with retained mass | Skirt with retained mass |
|---|---:|---:|---:|---:|
| Tail | 6.93302 | 0.56194 | 6.93175 | 0.56067 |
| Nose | 4.48991 | 2.10468 | 4.48863 | 2.10340 |

I integrated the two uncoupled bodies in inertial space using rotation matrices, angular momentum, position and velocity. For each step, angular velocity in body axes comes from rotating angular momentum into the body and dividing by principal inertia. Thrust and its moments rotate into inertial coordinates. At one second I transformed the two endpoints back to the moving ship frame. A second pass tightening the DOP853 tolerances from 1e-8 to 1e-11 changed each travel by less than 1e-12 m. Both passes split at every force sample and the end of residual thrust. The first tail case took 0.048 s on this machine, excluding imports.

The following choices came from the task and parameter file or are assumptions for this check.

* The bodies initially move together with the first row's angular rates. The booster mass centre has the velocity of that rotating assembly at its offset. Both mass centres start at the same height, assumed. No aerodynamic forces or differential gravity act. The other booster does not couple to these bodies in this test.
* The ship accelerates forward at 0.9 g along its moving body axis. The residual main booster force acts on axis and falls linearly from 30,000 lbf to zero at 0.65 s. No delay applies.
* Force is the unscaled pointwise mean of hot and cold samples joined by straight lines, plus 660 lbf per live motor from time zero. I used the three direction components as given, without normalizing. The left booster pushes to port and down. Axial force reverses between groups. Each moment uses the full cross product at the listed station and offsets. I used the file's 20° cant as the nose group azimuth as the task says. Its first two motors use station 285, the next two station 308, assumed from order.
* I used the midpoint mass centre and transverse inertia, fixed during travel. The first pair of columns uses the listed 79,406 kg. The second adds one retained 77 lb charge, the mean of the two masses. This tests only its translational effect. There is no rebalancing of moments of inertia or changing mass. Cover loads are absent.

## The total impulse misses my forecast

Every force area below is an integral of the sampled sea level force, in lbf s. Pressure in psi is evaluated at start plus web duration, 0.646 s hot and 0.790 s cold. The second method fits a shape preserving cubic to neighbouring samples and integrates those polynomials.

| Case | Force area to 2 s | Difference vs listed | Web only | End pressure | Pressure error |
|---|---:|---:|---:|---:|---:|
| Hot linear | 19,014.80 | +3.03% | 14,589.50 | 1,879.20 | -6.80 |
| Hot cubic | 19,004.91 | +2.98% | 14,598.32 | 1,880.23 | -5.77 |
| Cold linear | 19,126.56 | +3.86% | 14,839.78 | 1,620.80 | +3.80 |
| Cold cubic | 19,110.51 | +3.78% | 14,845.09 | 1,623.70 | +6.70 |

The web integrals agree with the listed 14,600 and 14,866 within 0.18%. The surprise was how little changing the interpolation helped the full area. Even ending at 1.4 s removes only 193.20 and 286.80 lbf s respectively. That leaves excesses of 366.60 and 424.76 over the listed totals of 18,455 and 18,415. The samples still have positive force at 2 s. I cannot identify the cause from these data alone. I left both curves unchanged.

Run `OPENBLAS_NUM_THREADS=1 python review/independent2.py` from the repository root. The run used NumPy 2.4.4 and SciPy 1.17.1. The script prints the input hash before the results. This is a numerical cross-check by an agent with no source access beyond the common inputs.
