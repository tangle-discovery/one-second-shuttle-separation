# Independent agent check | Shuttle separation

I used the force and pressure samples in `parameters.json` directly. I used no maker code or results. Only after calculating each estimate did I subtract the record fields `impulse`, `endP` and `webImpulse`. Positive differences mean my estimate is higher.

## Two historical records

|Record|End of web (s)|Pressure (psia)|Difference (psi)|Whole trace (lbf s)|Difference (lbf s)|Difference (%)|
|---|---:|---:|---:|---:|---:|---:|
|Hot|0.646|1879.2|−6.8|19014.80|+559.80|+3.03|
|Cold|0.790|1620.8|+3.8|19126.56|+711.56|+3.86|

I joined adjacent points by straight lines. The clock starts at the first sample. Web runs from `start` to `start + web`. The two pressure readings fall between 0.625 and 0.650 s for hot and between 0.775 and 0.800 s for cold. Both differences fit within the file's `readPsi` of 30 psi. This checks the reading at a supplied time. It cannot predict when the web ends.

**Splitting the area at both ends of web changed the diagnosis.** The web areas alone miss by just −10.50 and −26.22 lbf s. The excess in the full integral lies outside that interval in the accounting. The tables do not identify a cause.

|Area in lbf s|Before web|During web|After web through 2 s|
|---|---:|---:|---:|
|Hot|129.49|14589.50|4295.80|
|Cold|186.05|14839.78|4100.74|

The last forces are still 168 and 240 lbf. I included every recorded interval from 0 to 2 s and added nothing beyond it. A positive continuation would increase the excess. Dropping every other interior point, keeping both ends, changes the areas by +54.04 and +59.16 lbf s and pressures by −10.08 and −13.20 psi. This tests sensitivity to spacing. It cannot bound systematic error. The original integration limits, zero correction and raw instrument data are not on file here. The traces support an approximate check of whole impulse, with no independent verification of the exact totals, the physical pressure model or the interior shape.

## Left booster | Downward travel after 1.0 second

The nose and skirt here are points on the centreline at stations 200 and 1981 inches. I measure down along the ship's own down axis at one second, from the initial ship-relative position. The main calculation starts the force clock at release. The delay check below matters if a different clock was intended.

|One silent motor|Nose|Skirt|Mass centre|Down component of forward unit vector|
|---|---:|---:|---:|---:|
|Left tail, first listed|6.18 m (20.27 ft)|1.13 m (3.71 ft)|3.074 m|0.11158|
|Left nose, first listed|3.40 m (11.16 ft)|2.92 m (9.58 ft)|3.105 m|0.01061|

**The mass centres are only 3 cm apart in down travel. The skirts differ by 1.79 m.** Losing a tail motor leaves more of the turning effect of the nose motors unopposed. The nose moves farther down and the skirt lags. For another centreline station X in inches, add `0.0254 × (1296 − X) × last column` metres to the mass centre travel. For a direct check of turning, subtract skirt from nose. The common translation cancels, leaving **5.05 m** with the tail loss and **0.48 m** with the nose loss. A disagreement in this difference points first to the station span, turning moment or attitude calculation.

### Method and checks

I integrated acceleration multiplied by the time left until one second. Early force has longer to move the booster. Each active motor contributes a scalar force moment K of 45,218 N s². With directions frozen, seven motors give 2.884 m down at the mass centre. The small-angle estimate adds the station arm times −K times the summed pitch moment per unit force divided by pitch inertia. It gives nose/skirt pairs of 5.92/0.98 m and 3.16/2.71 m.

The table allows the forces and reference frame to turn. I repeatedly integrated Euler's angular momentum equation and the rows of each rotation matrix over the whole interval, starting with constant initial rates and identity matrices. Each pass uses the previous pass's rates and orientations. I applied the time weight to the difference of the two bodies' accelerations and added the initial velocity from their shared rotation. The closing projection uses the final ship axes. Doubling 2,000 intervals or raising 10 passes to 16 separately moved each reported end by less than 0.000001 m. That checks the numerical calculation only.

* **Timing is the weakest assumption.** The file gives `delay` without identifying its endpoints. If the profiles begin 0.125 s after release, with 0.875 s of force by the reading, the same calculation gives **4.79/0.89 m** and **2.64/2.27 m**. Both clocks preserve the ordering.
* **Which one matters less here.** Repeating the loss at each listed tail site gives nose 6.18 to 6.21 m and skirt 1.13 to 1.15 m. Each nose loss gives nose 3.40 to 3.45 m and skirt 2.89 to 2.92 m. Putting every site on the centreline instead changes the skirt by −0.40 and −0.48 m. Omitting residual thrust changes either end by less than 0.02 m.
* **Travel alone cannot settle contact.** The calculation follows centreline points. It has no surface search, fitting or stub envelope, air loads, flex, measurement of actual flight motion or uncertainty distribution. It cannot establish a safe count of missing motors or a closest gap.

### Input record and assumptions

The file has no unit or axis legend. The following interpretations are guesses where the file gives only numbers.

* I took `spent` as 79,406 kg, the midpoints of `flight.cg` and `I` as station 1296 in and 14,000,000 kg m² on both transverse axes, and used `rollInertia` and `shipInertia` in kg m². Constant masses and rigid bodies. Nose and skirt use `boosterNose` and `boosterLength`.
* Axes point forward, right and down. Stations increase aft. The left booster's centre starts left by `halfSpacing`, at the height of the ship centre. I used `shipStation` for the ship origin. I read the +15° row of `starts` as air conditions followed by roll, pitch and yaw rates of +5, −2 and −2 degrees/s shared at release. The two +15° air angles and dynamic pressure give no force in this no-air, no-wind calculation. Common gravity cancels.
* I normalized `axis` with signs aft, left and down. I read `noseOffsets` as up and right in inches, two entries per forward station in order. I read `aftAngles` from up towards right on `aftRadius` at the final station. The first tail loss is the 5° site at 1890 in. The first nose loss is the [32, −6.3] site at 285 in.
* Each live profile is the pointwise mean of the two unscaled `force` series plus `altitude` of 660 lbf for the active interval. I treated `residual` as a constant 30,000 lbf forward at the booster centre and `mainG` as 0.9 standard gravity forward on the ship. Time histories for these terms are not on file. The conversions use 0.0254 m/in, 12 in/ft, 4.4482216152605 N/lbf and standard gravity 9.80665 m/s² by definition.

The code prints the hot and cold records in order, then each loss. The base array gives K, centre travel, down component, nose travel, skirt travel, frozen centre travel and small-angle slope. Shifted and group results are nose/skirt pairs in metres.

## Reproduce with Python 3 and NumPy 2

Save the block as `check.py` and run `python3 check.py parameters.json`.

```python
import numpy as np, json, sys
p = json.load(open(sys.argv[1]))
profiles = [p[k] for k in ('hot','cold')]
for d in profiles:
    t,y = np.array(d['force']).T
    s = d['start']
    w = s+d['web']
    def area(a,b):
        x = np.r_[a,t[(a<t)&(t<b)],b]
        return np.trapezoid(np.interp(x,t,y),x)
    J,W = area(0,2),area(s,w)
    P = np.interp(w,*zip(*d['trace']))
    print(w,J,P,area(0,s),W,area(w,2))
    print('differences',J-d['impulse'],100*(J/d['impulse']-1),
          P-d['endP'],W-d['webImpulse'])
    print('thinned',np.trapezoid(y[::2],t[::2]),np.interp(w,*zip(*d['trace'][::2])))
f = p['flight']
inch, lb = .0254, 4.4482216152605
cg, I = np.mean(f['cg']), np.mean(f['I'])
omega = np.radians(f['starts'][0][3:])
axis = np.array(p['axis'])*[-1,-1,1]
axis = axis/np.linalg.norm(axis)
nose,skirt = f['boosterNose'],f['boosterNose']+f['boosterLength']
s,b,c = p['stations']
sites = [[cg-x,y,-h] for x,(h,y) in zip([s,s,b,b],f['noseOffsets'])]
sites += [[cg-c,f['aftRadius']*np.sin(a),-f['aftRadius']*np.cos(a)]
          for a in np.radians(f['aftAngles'])]
sites = inch*np.array(sites)
def run(off,delay=0,n=2000,loops=10,arms=sites,alt=p['altitude'],res=f['residual']):
    t = np.linspace(0,1,n+1)
    u = np.maximum(t-delay,0)
    gain = 1 if delay==0 else np.heaviside(t-delay,0.5)
    F = lb*(sum(np.interp(u,*zip(*d['force'])) for d in profiles)/2
            +alt*gain)
    live = np.delete(arms,off,0)
    tau = np.cross(live.sum(0),axis)
    def integ(v):
        return np.concatenate([np.zeros_like(v[:1]),
                          np.cumsum((v[1:]+v[:-1])/(2*n),axis=0)])
    def attitude(J,torque):
        w = np.tile(omega,(n+1,1))
        R = np.tile(np.eye(3),(n+1,1,1))
        for _ in range(loops):
            R = np.eye(3)+integ(np.cross(R,w[:,None,:]))
            w = omega+integ((F[:,None]*torque-np.cross(w,w*J))/J)
        return R
    B = attitude([f['rollInertia'],I,I],tau)
    S = attitude(f['shipInertia'],0)
    acc = ((7*F[:,None]*(B@axis)+lb*res*B[:,:,0])/p['spent']
           -f['mainG']*9.80665*S[:,:,0])
    r = inch*np.array([f['shipStation']-cg,-f['halfSpacing'],0])
    D = S[-1,:,2]
    dz = (r+np.cross(omega,r)+integ((1-t[:,None])*acc)[-1])@D
    tilt = B[-1,:,0]@D
    K = integ((1-t)*F)[-1]
    return np.array([K,dz,tilt,dz+tilt*(cg-nose)*inch,dz+tilt*(cg-skirt)*inch,
                     7*K*axis[2]/p['spent'],-K*tau[1]/I])
for i in [4,0]:
    base = run(i)
    print('off',i,base,'shifted',run(i,f['delay'])[3:5])
    for options in [dict(n=4000),dict(loops=16),dict(arms=sites*[1,0,0]),dict(res=0)]:
        print(list(options), (run(i,**options)-base)[3:5])
    print('linear',base[5]+base[6]*(cg-np.array([nose,skirt]))*inch)
    print('group',[run(j)[3:5] for j in range(i,i+4)])
```

## Source record

This check uses only the supplied `/path/to/page/parameters.json`, SHA-256 `52b4fe745a1974defa3e631599cd02165180d364d87e67cc15891ab264b9f21f`. Samples and timings come from `hot` and `cold`. Units are inferred from the field names and scales. All differences and areas are calculated. Printed digits allow arithmetic checks.

The calculations above stand on the supplied JSON and the stated assumptions.
