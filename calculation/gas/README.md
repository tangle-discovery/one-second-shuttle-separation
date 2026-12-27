# The bump cannot pick one law

The hot pressure reading at 100 milliseconds looked like a way to tell whether flowing gas sped up the burn. The answer changed with the end of the grain. The larger of the two Lenoir–Robillard estimates would put pressure above the allowance in every hot trial with a burning aft face. With that face protected, it crossed the same limit only once.

**The largest conditional upper endpoint at 100 ms was 4.09 mm/s**, rounded upward over the 200 retained shapes, two tests and two assumed Lenoir–Robillard profiles. This uses a pointwise, one-sided 95% reading allowance. It is neither a simultaneous confidence limit nor a measured erosion rate. The two assumed profiles spread the effect differently along the port. A more localized effect could give the same pressure for a larger local rate. There is no defensible model-independent 95% upper bound here. Neither law is excluded for both families.

| Aft face | Test | LR53 above cap, of 100 | LR70 above cap, of 100 | Largest limit, LR53 | Largest limit, LR70 |
|---|---|---:|---:|---:|---:|
| Protected | Hot | 1 | 0 | 3.61 | 4.09 |
| Protected | Cold | 0 | 0 | 3.41 | 3.86 |
| Burning | Hot | 100 | 42 | 1.27 | 1.47 |
| Burning | Cold | 95 | 2 | 1.47 | 1.70 |

The last two columns give outer endpoints in mm/s rounded upward. The baseline and blowing-wall estimates never crossed the cap. The largest New McDonald number between 80 ms and 1.4 s was 0.081, below the 0.4928 threshold. Doubling the assumed roughness through 160 ms left it below 0.099. The [original article](https://ntrs.nasa.gov/citations/20140012534), equations 1 to 5 and its final discussion, explicitly leaves transfer to noncircular ports open. A result below the threshold tests the proposed law only.

## The test

Use both [test traces](../traces.csv), the same 100 local refits for each end condition as in the section study, and the two correlations in [the historical brief, section 7](https://github.com/tangle-discovery/rocket-handbook/blob/5be7fa5/bsm/lead.md). Keep the fitted quantities fixed. The first 80 ms supply the measured starting pressure and the depth from the earlier fit with the imposed rise. The starter remains closed. A nearly steady linear velocity and an approximate pressure drop initialize the acoustic calculation. No erosion claim covers the rise.

From 80 ms solve for mass and axial momentum along a tube. Each cell has changing volume, no axial momentum in the mass source and a fixed share of the assumed free volume. Pressure is density times the fixed thermal constant from the original model. Use a first-order Rusanov flux, reflective head and an acoustic outlet whose discharge follows the local pressure. This is a reduced isothermal model. There is no independent energy equation. The stored speed ratio uses isothermal sound speed. It is not the flight Mach number.

At each step recover the mean open area and total active area from the 27-section arc calculation. Distribute the loss of fuel in proportion to local regression. Collapse the result back to one mean depth. Smearing the aft contribution and using the mean hydraulic diameter are assumptions. They omit local changes to the shape. The Lenoir–Robillard cases use the two guessed attenuation coefficients in the brief, solving implicitly for the added rate. The blowing-wall check assumes 0.2 mm equivalent roughness, with 0.4 mm as a sensitivity test. Neither is a measurement of the Shuttle material.

At 100 ms take the greatest pressure reading within the assumed ±8 ms clock error and add 1.645 times the assumed 30 psi reading deviation. This gives 1,956.55 psia hot and 1,677.35 cold. Vary only a multiplier on each empirical added-rate law, keeping the full pressure feedback. Bracket the multiplier where the calculation reaches the cap and bisect ten times. The aft rate at the high end of the bracket gives the tabulated endpoint. Each test is separate. The same trace helped fit the shapes. Errors in the starting state, the effective rate, thermal closure and the reading distribution are outside this allowance. A different model for residual gas could consume much of it.

## Numerical checks and files

Five, ten and twenty cells for both central fits are in [grids.csv](grids.csv). At 100 ms the greatest change between ten and twenty was 1.91 psi at the head and 0.00158 mm/s in added rate. The ensemble uses ten. Across the ensemble, the maximum continuity error divided by initial stored mass was below 7 × 10⁻¹². This checks numerical accounting after the imposed rise. It does not independently check expelled mass against the scale.

[Every bracket](comparison.csv) records both tests and [summary.json](summary.json) gives the sample extrema and medians. Files port0.npz and port1.npz contain float32 histories in order of refit, test (hot then cold), law, time in 5 ms samples, and field. Read the law, t_ms and fields arrays. The peaks array holds maxima over native steps for the New McDonald number, added rate and absolute relative continuity residual. Only the wall case evaluates the New McDonald number. Other laws store zero in that column. Timed first history about 0.12 CPU seconds, one refit's eight histories about 0.64. From source/ run the port.py, erosion.py, histories.py and limit.py commands in reproduce.sh. The comparison does not change the page's fitted traces or the locked forecasts.
