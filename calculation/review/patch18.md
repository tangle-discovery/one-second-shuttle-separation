# What the lower strut drawing can settle

Independent agent review of [patch.py](../source/patch.py), the [existing table](../stations/planes/patch.csv) and the keeper’s [figure 5 crop](surface/aft.png). No simulations or sealed pages opened.

**Keep the bounds. Call the 30° arc an assumption.** The drawing places EB-7 at 88.750 in inboard and 57.00 in down. Both horizontal chains close. The 15.31 REF dimension runs from the near edge to the pivot line. The leader identifies a spherical surface. The outline is consistent with a horizontal strut and an arc spanning ±30° in projection. I cannot verify that all thirteen directions at the pivot station remain available after release. The 15.31 ±1 in variation is a guessed stress. Station 1515 locates the [frame](mount/README.md), with pivot offset still unknown.

The mirrored signs, finite booster axis, left/right motor ordering and paired minima check out by inspection. Distance to the axis segment changes by at most the displacement. Subtracting and adding the radius at the pivot therefore brackets every nonempty patch on that sphere. Taking the closest of thirteen included points tightens the upper bound even with 5° spacing. This requires those points in the tank frame at the time tested. It does not follow from their appearance at release. Change “known subset” in the code to “assumed subset”.

**The consequential distinction is group versus motor.** At −8.8°, fixed air and 1 s, assuming that arc, a tail loss beats all nose losses in all 2,000 draws. LT4 alone can win at most 1,422. At +15° fixed air its upper bound is 1,849. Neither reaches 1,900. Counts apply to the full-sphere leader at each instant. The group test permits a tie within the group. The upper counts can overstate what a single shared geometry permits since each comparison takes separate extremes. Zero guaranteed wins says the bound is inconclusive.

These four snapshots test sensitivity of single losses. They cannot establish a contact count or safe number of losses. Run the copy under `stations/planes/source` to use the drawing stations. The root copy reads the earlier stations if run from `source`.

Reviewed script SHA-256 `aee8f22ee6f59970c41e3240b0441458b0877d8fe53eb46b38df1e43435028e2`. Drawing inputs `f6970c9b2ffd0a3f83b217d786c333428de64de2830e76bc38cdaaf621b4dd67`.
