# Where the push goes

At the same sting pressure on four [IA142](https://ntrs.nasa.gov/citations/19780072070) plots, the left balance carries eight jets. At zero roll I read about 37.6 lbf normal, −13.9 lbf side and 6.50 lbf per jet. Divide the two loads by eight times the last reading. The normal fraction is 0.72 and the absolute side fraction is 0.27. The side to normal ratio is about 0.37. The correction in the brief gives 0.34. The difference matters for a side gap. At this resolution three pixels on the line and on the zero change the side fraction by about 0.02. These are calibration readings, separate from air loads.

The horizontal coordinate uses a 1.65× PDF rendering with the first 256 pixels removed from the left and 122 from the top. Axes in the scans are skewed. Tick spacing and zero were estimated on the reading column. The moment plot uses a different reference location. Its units and transfer remain unverified. The orthogonal remainder from the two loads is only a length check. No moment validation can yet be claimed. Table IV on PDF page 94 lists prototype expansion 5.826 and lip 8°, versus model 3.00 and 13°. Flight plume area there is a simulation target.

This table contains only the calibration rows used here. It contains no on and off aerodynamic differences. No gap or wind load can be inferred from these rows alone.

## A second way to read the moment

The [64 powered rows](air/arm.csv) give the total and aerodynamic columns on the same line. Subtract the latter. The ratio of the two force differences is 0.34272 at the median. Multiplying by the plot's 0.72334 normal fraction gives 0.24790 outward. The separate side plot gives 0.26821. Their difference is about as large as our pixel allowance.

Take the pitch difference divided by the normal difference times the reference length. The effective arm is 192.90 inches. The mean physical station puts the jets 165.25 inches ahead of the reference. Why is the measured arm longer? The axial forces cancel in translation, but the rear jets are farther from the centreline.

In forward, right, down axes the pitch torque is z times forward force minus x times down force. If all eight thrust magnitudes and inclinations match, the extra arm is (mean fore z minus mean aft z) times the axial fraction divided by twice the normal fraction. The [open drawing](https://ntrs.nasa.gov/citations/19760006102), figure 1, and the estimated angles in parameters.json give mean heights of 31.95 and 98.45 inches above the axis. The implied axial fraction is **0.601**, within 0.039 of 0.64. Varying the difference in heights by five inches, an assumed stress test, gives 0.559 to 0.650. This is a consistency check. The figure, station corrections and tunnel are from different sources. No axial balance was measured. The separate plot 2s still lacks a verified transfer.

From source/ run `python tare.py && python arm.py`. [Results](air/arm.json) include the sensitivity and row extrema. These are correlated checks on a common calibration.
