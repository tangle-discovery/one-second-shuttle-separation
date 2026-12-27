# The departing mass carries momentum

An independent agent checked the numerical motion of each rigid body. At the 2 ms sampling interval with one step per sample, the worst relative linear momentum error was 0.00204 when we omitted the momentum carried away by lost mass. Counting that transfer reduced it to 3.48 × 10⁻⁹. The largest remaining error across all six balances was 9.01 × 10⁻⁸. This clears the 10⁻⁶ numerical balance threshold on these examples.

| Peak relative residual over 1.4 s | Free spin, 2 ms | Loaded, 2 ms | Loaded, 1 ms | Loaded, 0.5 ms |
|---|---:|---:|---:|---:|
| Linear momentum | 0 | 3.48e-9 | 8.69e-10 | 2.17e-10 |
| Angular momentum about mass centre | 9.00e-10 | 6.49e-8 | 1.62e-8 | 4.06e-9 |
| Angular momentum about fixed origin | 5.99e-10 | 9.01e-8 | 2.25e-8 | 5.63e-9 |
| Translational kinetic energy | 0 | 4.11e-9 | 1.03e-9 | 2.56e-10 |
| Rotational kinetic energy | 1.45e-13 | 7.20e-8 | 1.80e-8 | 4.50e-9 |
| Total kinetic energy | 6.14e-14 | 2.87e-8 | 7.19e-9 | 1.80e-9 |

The biggest relative error occurred at 1.4 s on the left booster at the first start, with its first tail motor silent. The angular impulse and momentum change differed by 0.241 N m s on a scale of 2.67 million N m s. The scale is the maximum magnitude of the change from the initial value over the trajectory. For free motion it is the magnitude of the initial invariant. Each residual takes the peak across all steps, then the worst body and case.

## What the check covers

The unforced test calls the solver's Body.advance with zero loads and fixed spent mass for a moving, spinning left booster at both sets of starting rates. The loaded test uses both nominal starts, all three bodies and four masks chosen for this check. Mask 0 is healthy. Masks 1, 16 and 4096 silence the first left nose, left tail or right tail motor respectively. Refinement subdivides the integration step. The solver retains its 2 ms air and separation thrust sampling.

The copied solver records forces, torques and states before each advance. An independent Python calculation rotates loads into inertial axes using the normalized average of endpoint quaternions. Linear impulse integrates force. Angular impulse includes torque at the mass centre and the moment of force at the mean endpoint position. Translational work sums force dotted with displacement. Rotational work sums body torque dotted with mean endpoint angular rate times step duration. Spin is rotated into inertial axes for comparison.

The ship has fixed mass. Each booster begins at the specified spent mass plus eight times the solver's assumed 34.93 kg. The solver uses a new mass before each kick. For signed mass change dm, the momentum, angular momentum and kinetic energy transfers are v dm, (x × v) dm and ½ |v|² dm, using the pre-kick position and velocity. This reproduces the model's assumption that the mass leaves with the centre's velocity and that thrust accounts for relative motion. All three inertia tensors remain fixed in body axes. The model omits changes in spin inertia, the exhaust energy budget and moving centres of mass. The audit checks consistency under the supplied loads. It cannot establish whether those loads, the geometry or any predicted clearance are physically accurate.

## Repeat

Use the project's Python environment with NumPy, SciPy and the C++ compiler, from this directory.

```sh
python -B audit.py --pilot && python -B audit.py
```

The pilot times one unmodified trajectory before the batch and fingerprints the native trajectory and gap arrays. The second pass adds observe.h to a temporary copy of motion.cpp. All 24 output pairs agreed byte for byte with the uninstrumented code on this run. Each compilation runs through the original path.py in a private temporary directory, limited to one OpenMP thread. The script exits unsuccessfully on changed inputs, changed trajectories or a missed tolerance.

[Balance results](balance.json) include peak absolute errors, times, work, masses and normalization for each case. [Pilot](pilot.json) contains the latest timing and fingerprints. The only inputs are the project's motion.cpp, path.py, parameters.json and existing IA111 and IA142 tables, identified in both files by SHA-256. Parameter SHA-256 for the table above is `f237a36493989d455df713b5bb555a4e42cf8658078e8b2e914d3c1fdf43c61f`.

The main map uses four 0.5 ms integration steps per 2 ms sample. The largest relative residual for those loaded cases is 5.63 × 10⁻⁹. The 2 ms column tests the coarser, single-step calculation.
