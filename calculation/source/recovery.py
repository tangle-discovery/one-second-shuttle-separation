"""Independent calibration and check of synthetic interval coverage. No forecast refits."""
from fit import *
from multiprocessing import Pool
import csv
width=np.array([.15,.055,.12,.15,.8,.045,.24,.05,.05,12,12])
out=Path('../recovery')
out.mkdir(exist_ok=True)
def plant(arg):
    aft,i=arg
    rng=np.random.default_rng(np.random.SeedSequence([14357771,aft,i]))
    while True:
        x=start+rng.uniform(-1,1,11)*width
        if x[1]+x[3]<=(x[0]+x[3])*np.sin(np.pi/p['slots']):break
    y,info=run(x,aft)
    ref=y[:,0].copy()
    ref[:,81:]+=rng.normal(0,p['readPsi'],ref[:,81:].shape)
    est,opt=solve(start,aft,ref,weight=info[0,0])
    y2,_=run(est,aft)
    err=(est-x)/width
    return [aft,i,'calibration' if i<199 else 'evaluation',int(opt.success),opt.nfev,*np.sqrt(np.mean((y2[:,0,ix]-ref[:,ix])**2,axis=1)),*err,np.max(abs(err)),tag]
def validate():
    t=time.process_time()
    plant((0,0));print('one pair cpu s',time.process_time()-t,flush=True)
    with Pool(2) as pool:ans=pool.map(plant,[(a,i) for a in [0,1] for i in range(299)],chunksize=5)
    rec=json.load(open('../planted.json'))
    summary=[]
    for aft in [0,1]:
        group=[r for r in ans if r[0]==aft]
        radius=sorted(r[-2] for r in group[:199])[189]
        v=group[199:]
        z=np.array([r[7:18] for r in v])
        old=abs(np.asarray(rec['x'])-np.asarray(rec['planted']))/width
        record=dict(hash=tag,aft=aft,calibration=199,heldout=len(v),successes=sum(int(r[-2]<=radius) for r in v),threshold=radius,boxHalfWidth=width.tolist(),calibratedHalfWidth=(radius*width).tolist(),medianAbsError=(np.median(abs(z),axis=0)*width).tolist(),stoppedAtLimit=sum(r[3]==0 for r in group),previousPlantInside=bool(max(old)<=radius) if aft else None)
        print(record,flush=True);summary.append(record)
    with (out/'coverage.csv').open('w') as f0:
        w=csv.writer(f0);w.writerow(['aft','index','set','optimizer_finished','evaluations','hot_rms','cold_rms',*['normalized_error_'+str(j) for j in range(11)],'maximum_absolute','hash']);w.writerows(ans)
    json.dump(summary,(out/'coverage.json').open('w'),indent=2)
if __name__=='__main__':validate()
