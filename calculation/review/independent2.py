"""Agent cross-check. Run from repository root with Python, NumPy and SciPy."""
import json, hashlib
from pathlib import Path
from time import perf_counter
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import PchipInterpolator, make_interp_spline

raw = Path("source/parameters.json").read_bytes()
print(hashlib.sha256(raw).hexdigest())
d = json.loads(raw)
f = d["flight"]
inch, gravity = .0254, 9.80665
lbf = .45359237 * gravity
def profile(row, key, pchip=False):
    x, y = np.array(row[key]).T
    return PchipInterpolator(x,y) if pchip else make_interp_spline(x,y,k=1)

hot, cold = d["hot"], d["cold"]
curves = [profile(row,"force") for row in (hot,cold)]
cg = np.mean(f["cg"])
initial_rates = np.radians(f["starts"][0][3:])
initial = inch*np.array([f["shipStation"]-cg, -f["halfSpacing"], 0])
unit = np.eye(3)[0]
ends = np.array([cg-f["boosterNose"],cg-f["boosterNose"]-f["boosterLength"]])*inch
a = np.radians(d["cant"])
s, c = np.sin(a), np.cos(a)
arms = [[cg-d["stations"][i//2],r*s-u*c,-r*c-u*s]
        for i,(r,u) in enumerate(f["noseOffsets"])]
arms += [[cg-d["stations"][2],f["aftRadius"]*np.sin(b),-f["aftRadius"]*np.cos(b)]
         for b in np.radians(f["aftAngles"])]
forces = np.tile(d["axis"],(8,1))
forces[:4,0] *= -1
forces[:,1] *= -1
moments = np.cross(inch*np.array(arms),forces)

def solve(dead, tol, retained=0):
    # State of each body = rotation, position, velocity, inertial angular momentum.
    booster_I = np.array([f["rollInertia"], np.mean(f["I"]), np.mean(f["I"])])
    ship_I = np.array(f["shipInertia"])
    def state(x,I):
        return np.r_[np.eye(3).ravel(),x,np.cross(initial_rates,x),I*initial_rates]
    net = forces.sum(0)-forces[dead]
    torque = moments.sum(0)-moments[dead]
    def rates(y,I,F_over_m,M):
        R = y[:9].reshape(3,3)
        p,q,r = (R.T @ y[15:18])/I
        Rdot = R @ [[0,-r,q],[r,0,-p],[-q,p,0]]
        return np.concatenate((Rdot.ravel(), y[12:15], R@F_over_m, R@M))
    def rhs(t,y):
        pull = lbf*(sum(curve(t) for curve in curves)*.5 + d["altitude"])
        boost = net*pull + unit*lbf*f["residual"]*max(1-t/.65,0)
        return np.concatenate((
            rates(y[:18],booster_I,boost/(d["spent"]+retained),torque*pull),
            rates(y[18:],ship_I,unit*gravity*f["mainG"],np.zeros(3))))
    y = np.r_[state(initial,booster_I),state(np.zeros(3),ship_I)]
    # Split at all corners of the linear input so the high-order step sees smooth forces.
    knots = sorted({0.,.65,1.}|{t for row in (hot,cold) for t,F in row["force"] if t<1})
    for a,b in zip(knots,knots[1:]):
        out = solve_ivp(rhs,(a,b),y,rtol=tol,atol=tol,method="DOP853")
        assert out.success
        y = out.y[:,-1]
    Rb,Rs = y[:9].reshape(3,3),y[18:27].reshape(3,3)
    assert max(np.linalg.norm(R.T@R-np.eye(3)) for R in (Rb,Rs)) < 1.e-10
    points = y[9:12]-y[27:30]+ends[:,None]*Rb[:,0]
    return (points@Rs)[:,2]-initial[2]

if __name__ == "__main__":
    for row in (hot,cold):
        for smooth in (False,True):
            F,P = [profile(row,key,smooth) for key in ("force","trace")]
            start = row["start"]
            end = start+row["web"]
            total = F.integrate(0,row["force"][-1][0])
            if not smooth:
                print("outside web",F.integrate(0,start),F.integrate(end,d["duration"]),
                      F.integrate(d["duration"],row["force"][-1][0]))
            print(row["F"],"PCHIP" if smooth else "linear",total,
                  100*(total/row["impulse"]-1),F.integrate(start,end),P(end),P(end)-row["endP"])
    for dead in (4,0):
        t0 = perf_counter()
        base = solve(dead,1.e-8)
        print("dead",dead,base,"elapsed",perf_counter()-t0)
        print("change with tolerance",solve(dead,1.e-11)-base)
        print("with retained mass",solve(dead,1.e-11,.45359237*(hot["fuel"]+cold["fuel"])/2))
