# A second, independent set of planted problems

The first single plant missed three of eleven local intervals. That failure stays in the record. I will test the inversion against a wider distribution, without changing the surface, solver or fits. This checks an inference procedure on synthetic data. It cannot measure actual Shuttle shape uncertainty.

Before running, for each end condition generate 199 calibration cases and 100 new evaluation cases from a fixed random sequence. Choose input vectors near the common starting estimate, independently in a box with half-widths 0.15, 0.055, 0.12, 0.15, 0.8, 0.045, 0.24, 0.05, 0.05, 12 and 12, using the existing units. Reject overlapping corners. Keep the existing 30 psi independent noise and time samples and reveal each synthetic weight to the inversion. Always start the optimizer at the original common start. Give it the true family, a considerable advantage. Scale each parameter error by the box half-width. Use the 190th of the 199 ordered maximum errors as a simultaneous threshold for a new draw. Keep 100 evaluation errors separate for each family. Report coverage and width even when the intervals are useless. Also record inclusion of the old plant, separately, without counting it as new.

For the actual pressures compare the two original families at fixed rounding values including effectively sharp, refitting the remaining original parameters without adding degrees of freedom. Use several initial guesses. Check each candidate on the denser quadrature before reporting. Keep the 40 psi and 1% gates. This is a sensitivity envelope, without a coverage interpretation. I expect the sharp hypothesis to be easier to dismiss than the aft boundary. Do not use these trials to change the local blind forecasts.
Sat Dec 26 13:36:17 UTC 2026
c525c6c9222d84acd56e5471b78735ea5b9ad9b08ca1b69df689984f1108db59  source/fit.py
dbb230af8caf253a20ecba20295fc661ec42812a266dbeca45e947f77bc6d722  source/front.cpp
52b4fe745a1974defa3e631599cd02165180d364d87e67cc15891ab264b9f21f  source/parameters.json
