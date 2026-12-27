# IA142 air loads at Mach 4.5

These are readings from J. J. Daileda and J. Marroquin, [NASA CR-151385, volume 1](https://ntrs.nasa.gov/citations/19780072070), the 1% Shuttle in AEDC Tunnel A. I read the scans by eye. The 131 selected points each pair a left booster (L) with the combined orbiter and tank (OET) at the same run and nominal axial station. Page numbers count from the PDF cover as 1. Subtract 124 for the printed page in the data section. Run numbers and station select individual lines. I kept the printed coefficient precision as integers in raw.txt, one unit equal to 0.00001. Run `python air/convert.py` from the project root to regenerate ia142.csv and attach the current parameter file's SHA-256.

## Where the thrust went

The key distinction is between two columns on the **same line**. PDF pp. 8, 20 and 786 show that the plain columns give air loads even with jets on. A final T means air plus thrust. For example, in run 559 near the origin, CN is −0.04117 and CNT is −0.90358. Using CNT alongside a separate motor would count the push twice. Subtract plain off from plain on at matching nominal positions to estimate the effect of the plumes on the air loads.

At the nominal origin, run 487 with jets off gives CN = −0.01611 and CY = +0.00149. Run 559 with both sets on gives CN = −0.04117 and CY = −0.02470. The air changes are −0.02506 and −0.02619. Their ratio differs substantially from the thrust ratio. In the earlier sweep, runs 372 and 376 give changes of −0.02087 and −0.01768, a warning against treating one difference as exact.

All 64 powered left booster rows have negative total less air in normal force, side force, pitch and yaw. Median side divided by normal for that difference is 0.34272, range 0.34260 to 0.34299. Median pitch divided by normal times 1290.3 in gives a thrust arm 192.90 in ahead of the reference. I used these ratios to flag suspect digits and inspected the scans again. They check transcription and signs, with no independent check on the OET balance.

## How to use the numbers

- Nomenclature and drawings are on PDF pp. 8 to 12 and 95 to 96. Lowercase x, y, z in the CSV are **nominal left booster nose travel** from mated, in full scale inches. Positive is downstream, port and down respectively. Angles in degrees are nominal attack and sideslip for OET (alpha, beta) and left booster (alphab, betab).
- Use body axes forward, starboard and down for the force vector. With dynamic pressure q in lbf/ft² and S = 2690 ft², force in lbf is q S times (−CA, CY, −CN). Roll, pitch and yaw in lbf in are q S times 1290.3 in times (CBL, CLM, CYN). The left booster lacks axial and roll measurements. Empty fields mean unavailable.
- PDF p. 20 gives reference stations 1258.5 in on the booster and 1097 in on the tank, both at lateral zero in their respective frames. OET vertical reference is 450 in. The booster tables use local ZB zero while p. 20 lists Zs 400 in. Keep the booster reference on its axis. Translate moments to the chosen mass centres before integration.
- jets = both or left records which booster sets were powered. At 0° attack and slip the main paired grid has x = 0, 100, 200, y = 0, 50 and z = 0, 50, 100, 200 in, with extra rows at y = 100. For repeated points use the main sweeps on PDF pp. 622 to 624 and 786, 789, 792. The earlier repeats on pp. 604, 605 and 762 illustrate sensitivity to test conditions.
- The 10° attack, zero slip subset is sparse. At 15° attack and 15° slip only the left set was powered in the on sample. I omitted clipped lines including the near-origin powered line on p. 999. There is no opposite slip or powered right booster balance in this subset. Any transfer of a plume increment to another angle or side is an assumption.

## Reading limits

Nominal positions group nearby lines and do not preserve the balance deflections. The 10° attack group near the centre is binned at y zero by choice. Run 2193 has a measured 18.885 in offset. At nominal 15° the actual booster attack can differ by about a degree between on and off. Five printed decimal places do not establish accuracy. PDF p. 20 reports no base or cavity pressure corrections. Page 22 describes debris and inconsistent thrust calibrations. Page 23 says the authors already adjusted OET for balance zero shifts. No numerical uncertainty for those effects is assigned here.

To inspect the original tables, put the NASA PDF at `ref/19780072070.pdf` and use `python air/ia142_view.py 622 786` with PyMuPDF installed. The files go to `air/work/`.
