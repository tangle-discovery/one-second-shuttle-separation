"""Cross-check two history fits without changing their parameters."""
from pathlib import Path
import os, time, hashlib, json, ctypes as ct, subprocess, tempfile
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
os.chdir(Path(__file__).resolve().parent)
folder=Path('../level')
folder.mkdir(exist_ok=True)
def hashfile(f):
    return hashlib.sha256(Path(f).read_bytes()).hexdigest()
tag=hashfile('parameters.json')
P=json.load(open('parameters.json'))
root=Path('..')
fits=[json.load(open(root/f'fit{i}.json'))[-1] for i in range(2)]
assert all(o['aft']==i and o['parameterHash']==tag for i,o in enumerate(fits))
mm=25.4
pitch=.25
bins=150
d=np.arange(bins+1)*pitch
slots=P['slots']
R=P['grain']['R']*mm
temp=tempfile.TemporaryDirectory(dir=folder)
libname=Path(temp.name).resolve()/'section.so'
subprocess.run(['g++','-O3','-std=c++17','-fPIC','-shared','level.cpp','front.cpp','-o',str(libname)], check=True)
lib=ct.CDLL(str(libname))
def ptr(a):
    assert a.dtype==np.float64 and a.flags.c_contiguous
    return ct.c_void_p(a.ctypes.data)
def slice_at(x,z):
    v=x.copy()
    v[2]+=x[5]*(2*z-1)-x[6]*max(0,1-7*z)**2
    v[5:7]=0.
    return v
def hj(x,h):
    out=np.zeros((bins+1,2))
    xx=x*mm
    lib.section(ptr(xx),slots,ct.c_double(R),ct.c_double(h),bins,ct.c_double(pitch),ptr(out))
    assert np.all(np.isfinite(out)) and np.all(np.diff(out[:,0])<1e-5)
    return out
def ref(x,aft,nz=1,nq=2048,n=3810):
    out=np.zeros(n+1)
    phys=np.array([R/mm,slots])
    lib.shape(ptr(x),ptr(phys),ptr(out),n,nq,nz,aft)
    q=1.5*mm/n
    ii=np.rint(d/q).astype(int)
    assert np.allclose(d,q*ii)
    return np.c_[out[ii]*mm**3,-np.gradient(out*mm**3,q,edge_order=2)[ii]]
def front(x,aft,o):
    L=x[4]*mm-d*aft
    return np.c_[o[:,0]*L,o[:,1]*L+aft*o[:,0]]
def stats(A,B):
    err=A[:,1]-B[:,1]
    return {'maxPeakPct':100*abs(err).max()/B[:,1].max(),
            'integratedAbsPct':100*np.trapezoid(abs(err),d)/np.trapezoid(B[:,1],d),
            'worstMm':d[abs(err).argmax()]}
if __name__=='__main__':
    x=slice_at(np.array(fits[0]['x']),.5)
    start=time.process_time()
    a=front(x,0,hj(x,1.))
    first=time.process_time()-start
    b=ref(x,0)
    result=dict(parameterHash=tag,section='middle',family=0,gridMm=1,solverSeconds=first,**stats(a,b))
    print(result)
    (folder/'first.json').write_text(json.dumps(result,indent=2))
def scores(A,B):
    s=stats(A,B)
    s['volumeMaxPct']=100*np.max(abs(A[:,0]-B[:,0]))/B[0,0]
    nz=B[:,1]>0
    diff=np.abs(A[:,1]-B[:,1])
    ratio=np.zeros_like(diff)
    ratio[nz]=100*diff[nz]/B[nz,1]
    s['positiveSamples']=int(nz.sum())
    s['samplesOverHalfPct']=int((ratio>.5).sum())
    s['maxRelativePct']=float(ratio.max())
    s['relativeWorstMm']=d[ratio.argmax()]
    s['referencePctOfPeakThere']=100*B[ratio.argmax(),1]/B[:,1].max()
    s['unmatchedPositiveSamples']=int(((~nz)&(A[:,1]>0)).sum())
    # Alternative exposed area from volume change. Compare on each interval
    # with trapezoidal integration of the contour estimate.
    s['coareaGapPeakPct']=100*max(abs(np.diff(A[:,0])/pitch+(A[:-1,1]+A[1:,1])/2))/B[:,1].max()
    s['integralClosurePct']=100*(np.trapezoid(A[:,1],d)-A[0,0])/A[0,0]
    return s
def check():
    from fractions import Fraction
    import csv
    t=time.process_time()
    runs=[]
    hashes={str(f):hashfile(f) for f in ('level.py','level.cpp','front.cpp','../fit0.json','../fit1.json')}
    results=dict(parameterHash=tag,hashes=hashes,units='mm',samples=len(d),pitch=pitch,runs=runs)
    meshes=(1.,.5,.25)
    cache={}
    with (folder/'areas.csv').open('w') as out:
        csvout=csv.writer(out)
        csvout.writerow(['parameterHash','aft','axialSlices','grid_mm','distance_mm','hj_volume_mm3','hj_area_mm2','distance_volume_mm3','distance_area_mm2'])
        for n in (1,3,9,27):
            for i,f in enumerate(fits):
                x=np.array(f['x'])
                # nz=1 examines a constant middle section over the length.
                if n==1:x=slice_at(x,.5)
                B=ref(x,i,n,2048)
                B2=ref(x,i,n,4096,7620)
                uncertainty=stats(B,B2)
                for h in meshes:
                    ys=[]
                    for k in range(n):
                        z=Fraction(2*k+1,2*n)
                        key=(i,h,z)
                        if key not in cache:cache[key]=hj(slice_at(x,float(z)),h)
                        ys.append(cache[key])
                    A=front(x,i,np.mean(ys,axis=0))
                    run=dict(aft=i,axialSlices=n,gridMm=h,referenceSensitivity=uncertainty,**scores(A,B2))
                    runs.append(run)
                    for dist,a,b in zip(d,A,B2):csvout.writerow([tag,i,n,h,dist,*a,*b])
                    print(i,n,h,*(round(run[s],5) for s in ('maxPeakPct','integratedAbsPct','maxRelativePct','coareaGapPeakPct')),round(time.process_time()-t,1),flush=True)
                    out.flush()
                    (folder/'summary.json').write_text(json.dumps(results,indent=2))
    print('cpu',time.process_time()-t,flush=True)
if __name__=='__main__':check()
