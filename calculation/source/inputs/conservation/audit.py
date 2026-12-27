"""Numerical balance checks for the production separation integrator."""
from pathlib import Path
import hashlib, os, sys, tempfile, shutil, time, json, runpy, ctypes as ct
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent if (HERE.parent/"source/motion.cpp").is_file() else HERE.parent.parent
os.environ["TMPDIR"]=str(HERE)
CASES=[("healthy",0),("left_nose",1),("left_tail",16),("right_tail",4096)]
for k in ('OMP_THREAD_LIMIT','OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[k]='1'
import numpy as np
from scipy.spatial.transform import Rotation
files=['source/parameters.json','source/motion.cpp','source/path.py','data/ia111.csv','data/ia142.csv']
hashes={name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in files}
def stage(folder,instrument):
    d=Path(folder); (d/'source').mkdir(); (d/'data').mkdir()
    for fn in files: shutil.copyfile(ROOT/fn,d/fn)
    os.chdir(d/'source')
    if instrument:
        src=Path("motion.cpp").read_text()
        def add(pattern,new):
            nonlocal src
            assert src.count(pattern)==1
            src=src.replace(pattern,new+'\n'+pattern)
        add('struct Jet',Path(HERE/'observe.h').read_text())
        add('u.advance(', 'record(k,l,u,spent+unspent*34.93,f+af+main,m);')
        add('ship.advance(', 'record(k,2,ship,shipMass,sf+V{mainG*9.80665*shipMass,0,0},sm);')
        Path("motion.cpp").write_text(src)
    mod=runpy.run_path('path.py')
    assert mod['tag']==hashes[files[0]]
    return mod

def output_hash(y,g):
    return hashlib.sha256(y.tobytes()+g.tobytes()).hexdigest()

def pilot(mod):
    rows=mod['design'](0,1)
    t=time.process_time()
    y,g=mod['solve'](rows)
    elapsed=time.process_time()-t
    print('CPU s per flight',elapsed,'left tail at 1 s',y[0,20,0,5])
    fingerprints={}
    for sub in (1,2,4):
        for start in (0,1):
            for mode,mask in CASES:
                rows=mod["design"](start,1)
                rows[0,1]=mask
                fingerprints[f"{sub}-{start}-{mask}"]=output_hash(*mod["solve"](rows,sub=sub))
    return dict(cpu_s=elapsed,left_tail_down_m=float(y[0,20,0,5]),parameters_sha256=mod['tag'],
                hashes=hashes,trajectory_sha256=fingerprints)

def main():
    with tempfile.TemporaryDirectory(dir=HERE) as work:
        try:
            if '--pilot' in sys.argv:
                result=pilot(stage(work,False))
                (HERE/'pilot.json').write_text(json.dumps(result,indent=2)+'\n')
            else: audit(stage(work,True))
        finally: os.chdir(HERE)
def norm(a):
    return np.linalg.norm(a,axis=1)

def dot(a,b):
    return np.einsum('ij,ij->i',a,b)[:,None]

def midpoint(a):
    return (a[:-1]+a[1:])*.5

def integral(a):
    return np.vstack((np.zeros((1,a.shape[1])),np.cumsum(a,axis=0)))

def balance(z,dt,m0,free):
    mass=z[:-1,:1]
    dm=np.diff(np.vstack(([[m0]],mass)),axis=0)
    m=np.vstack(([[m0]],mass))
    q=z[:,1:5]
    x=z[:,5:8]; v=z[:,8:11]; w=z[:,11:14]; inertia=z[:,14:17]
    rotation=Rotation.from_quat(q,scalar_first=True)
    # Independent endpoint interpolation, without the solver's gyroscopic predictor.
    midrotation=Rotation.from_quat(midpoint(q),scalar_first=True)
    F=midrotation.apply(z[:-1,17:20])
    M=z[:-1,20:23]
    assert (inertia==inertia[0]).all()
    momentum=m*v
    spin=rotation.apply(inertia*w)
    angular=spin+np.cross(x,momentum)
    kinetic=.5*m*dot(v,v)
    rot=.5*dot(w,inertia*w)
    pflow=dm*v[:-1]
    lflow=np.cross(x[:-1],pflow)
    eflow=.5*dm*dot(v[:-1],v[:-1])
    torque=midrotation.apply(M)
    forceWork=dot(F,np.diff(x,axis=0))
    torqueWork=dot(M,midpoint(w))*dt
    def test(value,impulse,transport=0):
        change=value-value[:1]
        err=change-integral(impulse+transport)
        worst=norm(err).argmax()
        scale=norm(value[:1])[0] if free else max(norm(change))
        assert scale>0
        return dict(relative=float(norm(err)[worst]/scale),peak_abs=float(norm(err)[worst]),
                    peak_time_s=float(worst*dt),scale=float(scale),
                    ignoring_mass_loss=float(max(norm(change-integral(impulse)))/scale))
    return dict(mass_start_kg=m0,mass_end_kg=float(m[-1,0]),max_q_norm_drift=float(max(abs(norm(q)-1))),
      force_work_J=float(forceWork.sum()),torque_work_J=float(torqueWork.sum()),
      mass_energy_J=float(eflow.sum()),kinetic_change_J=float(((kinetic+rot)[-1]-(kinetic+rot)[0])[0]),
      balances={
        'linear_Ns':test(momentum,F*dt,pflow),
        'spin_Nms':test(spin,torque*dt),
        'angular_Nms':test(angular,(torque+np.cross(midpoint(x),F))*dt,lflow),
        'translation_J':test(kinetic,forceWork,eflow),
        'rotation_J':test(rot,torqueWork),
        'total_J':test(kinetic+rot,forceWork+torqueWork,eflow)})

def audit(mod):
    lib=mod['lib']; p=mod['p']; h=p['flight']['step']
    states=np.ctypeslib.as_array((ct.c_double*(2801*3*23)).in_dll(lib,'states')).reshape(-1,3,23)
    results=[]
    check=json.loads((HERE/'pilot.json').read_text())
    assert check['hashes']==hashes,'Inputs changed, repeat the --pilot run first'
    matched=0
    for sub in (1,2,4):
        n=700*sub+1
        for start in (0,1):
            lib.free_body(sub,start)
            results.append(dict(start=start,mode='free',body='left',dt_s=h/sub,
                           **balance(states[:n,0],h/sub,p['spent'],True)))
            for mode,mask in CASES:
                rows=mod['design'](start,1)
                rows[0,1]=mask
                y,g=mod['solve'](rows,sub=sub)
                assert output_hash(y,g)==check["trajectory_sha256"][f"{sub}-{start}-{mask}"]
                matched+=1
                for j,body in enumerate(('left','right','ship')):
                    m0=p['flight']['shipMass'] if j==2 else p['spent']+8*34.93
                    results.append(dict(start=start,mode=mode,mask=mask,body=body,dt_s=h/sub,
                                   **balance(states[:n,j],h/sub,m0,False)))
    summary=[]
    for free in [True,False]:
        for sub in (1,2,4):
            rows=[x for x in results if (x['mode']=='free')==free and x['dt_s']==h/sub]
            worst={key:max(x['balances'][key]['relative'] for x in rows) for key in rows[0]['balances']}
            missing={key:max(x['balances'][key]['ignoring_mass_loss'] for x in rows) for key in rows[0]['balances']}
            summary.append(dict(mode='free' if free else 'forced',dt_s=h/sub,rows=len(rows),
                                peak_relative=worst,ignoring_mass_loss=missing,below_1e_6=max(worst.values())<1.e-6))
            print(summary[-1])
    (HERE/'balance.json').write_text(json.dumps(dict(parameters_sha256=mod['tag'],hashes=hashes,
                       matched_native_outputs=matched,summary=summary,results=results),indent=2)+'\n')
    if not all(row['below_1e_6'] for row in summary):
        sys.exit("Relative balance tolerance missed. Inspect balance.json")
if __name__=='__main__':main()
