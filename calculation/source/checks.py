"""Dimensionless verification problems. Each compares an independent numerical path to an exact solution."""
import json,hashlib,time,math
import numpy as np
from scipy.integrate import quad,solve_ivp
from scipy.optimize import brentq
from math import pi, sqrt, atan, erfc
tag=hashlib.sha256(open('parameters.json','rb').read()).hexdigest()
tests=[]
start=time.process_time()
def record(name,computed,expected,tol):
 global start
 now=time.process_time()
 err=abs(float(computed-expected))
 tests.append(dict(test=name,computed=float(computed),exact=float(expected),absoluteError=err,tolerance=tol,passed=err<tol,cpu_s=now-start,parameters=tag))
 start=now
# One unit advance, inhibited outside and both ends.
def volume(w): return pi*(25-(2+w)**2)*3
record('cylinder area',(volume(.9999)-volume(1.0001))/.0002,2*pi*3*3,1e-8)
# Dirichlet unit step on x=0, diffusivity 1, time .25
dx=.01; v=np.zeros(601);v[0]=1
for _ in range(6250):v[1:-1]+=.4*np.diff(v,2)
record('half space temperature',v[100],erfc(1),3e-5)
# Thick shell, internal pressure 1, outer 0, solve radial equilibrium
def stress(y,s):return [(s[1]-s[0])/y,(s[0]-s[1])/y]
def surface(h):return solve_ivp(stress,(1,2),[-1,h],rtol=1e-11,atol=1e-12).y[0,-1]
record('thick cylinder hoop',brentq(surface,0,5),5/3,1e-8)
g=1.22; k=sqrt((g+1)/(g-1))
def pm(m):return k*atan(sqrt(m*m-1)/k)-atan(sqrt(m*m-1))
record('lip turn radians',quad(lambda m:sqrt(m*m-1)/(m*(1+(g-1)*m*m/2)),3,12)[0],pm(12)-pm(3),1e-10)
I=np.array([1,1,2])
spin=solve_ivp(lambda t,w:-np.cross(w,I*w)/I,(0,2*pi),[1,0,1],rtol=1e-11,atol=1e-12)
record('torque free spin return',np.linalg.norm(spin.y[:,-1]-[1,0,1]),0.,1e-8)
def sphere_gap(t):return np.linalg.norm([5-2*t,3,0])-4
record('two spheres time of first contact',brentq(sphere_gap,0,2.5),(5-sqrt(7))/2,1e-10)
json.dump(tests,open('../checks.json','w'),indent=2)
assert all(t['passed'] for t in tests),tests
