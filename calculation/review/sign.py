# Author counterfactual to independent check. Reverse axial direction on tail jets only.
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
    directions=np.tile(axis,(8,1));directions[4:,0]*=-1
    active=np.delete(directions,off,0)
    tau=np.cross(live,active).sum(0)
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
    acc = ((F[:,None]*(B@active.sum(0))+lb*res*B[:,:,0])/p['spent']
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

