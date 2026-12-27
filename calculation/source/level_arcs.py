"""Audit the very last sectional slivers by arc length and Green's theorem.

Valid for these fitted families only. Each assertion below protects a geometric
assumption of the exposed path. No propagation, rays or grid in the cross-section.
"""
from level import *
import csv
from numpy import arctan2, arcsin, arccos, cos, sin, sqrt, maximum as hi, minimum as lo

def closed(x,aft,n,depth=d,fixed_end=False):
    # Chord endpoints for the original tip fillet.
    r,h,tip,f,L,taper,runout=x[:7]*mm
    t=np.pi/slots
    z=(np.arange(n)[:,None]+.5)/n
    if fixed_end:
        z=np.vstack((z,[[1.]]))*(1-depth/L)
    c=tip-h+taper*(2*z-1)-runout*hi(0,1-7*z)**2
    cy=h+f
    cx=sqrt((r+f)**2-cy**2)
    t0=arctan2(cy,cx)
    assert t0<t and np.all(cx<c) and np.all(c+h<R)
    H=h+depth
    bore=r+depth
    assert np.all(bore<R) and np.all(H<bore)
    # The outer arc starts at the wall once the tip has reached it. Its
    # other end lies either at the straight or on the angular symmetry plane.
    b0=arccos(np.clip((R**2-c**2-H**2)/(2*c*H),-1,1))
    b1=lo(np.pi/2,t+arcsin(lo(1,c*sin(t)/H)))
    ok=b0<b1
    assert np.all(~ok | (c**2+H**2>bore**2))  # active cap beyond the bore
    wall=arctan2(H*sin(b0),c+H*cos(b0))
    arc=H*(b1-b0)
    twice=R**2*wall+H*arc+c*H*(sin(b1)-sin(b0))
    # Straight and central bore. The inflated tip reaches the symmetry plane
    # before the straight can intersect the wall for either of these families.
    end=hi(H/np.tan(t),np.where(depth<f,cx,sqrt(bore**2-H**2)))
    line=hi(0,c-end)
    assert np.all((line==0)|(c**2+H**2<R**2))
    bore_arc=bore*hi(0,t-np.where(depth<f,t0,arcsin(H/bore)))
    # The concave arc shrinks and eventually disappears.
    u=hi(0,f-depth)
    beta=np.pi/2-t0
    fillet=u*beta
    twice+=H*line+bore*bore_arc+u*(cx*(1-cos(beta))+cy*sin(beta)-fillet)
    area=slots*np.where(ok,R*R*t-twice,0)
    length=2*slots*np.where(ok,arc+line+fillet+bore_arc,0)
    assert area.min()>-1e-6 and length.min()>=0
    remain=L-aft*depth
    base=area[-1] if fixed_end else area.mean(axis=0)
    return np.c_[area[:n].mean(axis=0)*remain,length[:n].mean(axis=0)*remain+aft*base]

def pressure_sensitivity(x,tab,exact):
    # Same pressure integrator and fixed parameters as fit.py. Change only the
    # volume table, then sample exactly the pressure times used in the fit.
    phys=np.array([R/mm,slots,P['density'],np.pi*P['throat']**2/4,P['flowRT'],P['freeExtra'],P['psia'],P['exponent']])
    out={}
    for i,key in enumerate(['hot','cold']):
        t,y=np.array(P[key]['trace']).T
        rise=np.interp(np.arange(2001)*.001,t,y)
        def march(v):
            res=np.zeros((2,len(rise)))
            info=np.zeros(4)
            c=ct.c_double
            lib.march(ptr(v),len(v)-1,ptr(phys),c(x[4]),c(x[7+i]),c(x[9+i]/.0254),ptr(rise),ptr(res),len(rise),ptr(info))
            return res[0]
        pred= march(tab)
        corrected=march(exact)
        rms=lambda y:np.sqrt(np.mean(y[100:1360:10]**2))
        out[key]=dict(rmsChangePsi=rms(pred-corrected),peakChangePsi=max(abs(pred-corrected)),
                      raysRmsPsi=rms(pred-rise),arcsRmsPsi=rms(corrected-rise))
    return out

def native(x,aft,n,nq,nz):
    # Compare the piecewise-constant area in the fit, on the actual volume bins.
    volumes=np.zeros(n+1)
    phys=np.array([R/mm,slots])
    lib.shape(ptr(x),ptr(phys),ptr(volumes),n,nq,nz,aft)
    edges=np.linspace(0,1.5*mm,n+1)
    a=-np.diff(volumes*mm**3)/(edges[1]-edges[0])
    exact=closed(x,aft,nz,edges)[:,0]
    b=-np.diff(exact)/(edges[1]-edges[0])
    err=abs(a-b)
    active=b>0
    return dict(aft=aft,distanceBins=n,angularRays=nq,axialSlices=nz,
                peakPct=100*err.max()/b.max(),integratedAbsPct=100*err.sum()/b.sum(),
                binsOverHalfPct=int((err>.005*b).sum()),activeBins=int(active.sum()),
                maxRelativePct=100*max(err[active]/b[active]),
                gaps=int(((b>0)&(a==0)).sum()),
                pressure=pressure_sensitivity(x,volumes,exact/mm**3))

def audit():
    raw=list(csv.DictReader((folder/'areas.csv').open()))
    assert all(row['parameterHash']==tag for row in raw)
    tests=[]
    native_runs=[]
    path=folder/'arcs.csv'
    with path.open('w') as out:
        writer=csv.writer(out)
        writer.writerow(['parameterHash','aft','axialSlices','distance_mm','volume_mm3','area_mm2'])
        for i,f in enumerate(fits):
            x=np.array(f['x'])
            dense=closed(x,i,4096)
            if i:
                fixed=closed(x,i,4096,fixed_end=True)
                effect=scores(dense,fixed)
            for mesh in [(240,80,9),(720,300,27)]:
                native_runs.append(native(x,i,*mesh))
            for n in (1,3,9,27):
                section_x=slice_at(x,.5) if n==1 else x
                B=closed(section_x,i,n)
                for dist,(volume,area) in zip(d,B):writer.writerow([tag,i,n,dist,volume,area])
                for h in (1.,.5,.25):
                    rows=[r for r in raw if int(r['aft'])==i and int(r['axialSlices'])==n and float(r['grid_mm'])==h]
                    assert len(rows)==len(d)
                    assert all(float(r['distance_mm'])==dist for r,dist in zip(rows,d))
                    def extract(method):
                        return np.array([[float(r[method+'_volume_mm3']),float(r[method+'_area_mm2'])] for r in rows])
                    A=extract('hj')
                    C=extract('distance')
                    item=dict(aft=i,axialSlices=n,gridMm=h,
                              hjAgainstArcs=scores(A,B),distanceAgainstArcs=scores(C,B),
                              axialSensitivity=scores(B,dense),hjAgainstDense=scores(A,dense))
                    tests.append(item)
                    print(i,n,h,*[tuple(round(item[method][q],5) for q in ('maxPeakPct','maxRelativePct')) for method in ['hjAgainstArcs','distanceAgainstArcs','axialSensitivity','hjAgainstDense']])
    files=['level_arcs.py','level.py','level.cpp','front.cpp','../fit0.json','../fit1.json','../level/areas.csv','../level/arcs.csv']
    res=dict(parameterHash=tag, movingEndSensitivity=effect, nativeRuns=native_runs,hashes={f:hashfile(f) for f in files},runs=tests)
    (folder/'arc-check.json').write_text(json.dumps(res,indent=2))
if __name__=='__main__':audit()
