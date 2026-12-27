"""Read-only review of the saved histories. Run with Python and NumPy, from any directory."""
import os
for key in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[key]="1"
import numpy as np
import csv, hashlib, json, math, statistics, sys, time
from pathlib import Path
here=Path(__file__).resolve().parent
base=here.parents[1]
def read(path):
    return json.loads((base/path).read_text())
def table(path):
    with (base/path).open() as f:
        return list(csv.DictReader(f))
tag=hashlib.sha256((base/'source/parameters.json').read_bytes()).hexdigest()
p=read('source/parameters.json')
def rms(seq):
    return math.sqrt(statistics.mean(x*x for x in seq))
def case(aft):
    fits=read(f'fit{aft}.json')
    joint=fits[-1]
    assert joint['parameterHash']==tag
    display=read('source/display.json')
    assert display['hash']==tag
    summary=read('summary.json')
    def group(path):
        r=[x for x in table(path) if int(x['aft'])==aft]
        assert all(x['hash']==tag for x in r)
        return r
    residuals=group('residuals.csv')
    result={}
    for key in ['hot','cold']:
        reported=next(x for x in summary if x['aft']==aft and x['test']==key)
        assert reported['hash']==tag
        w=[r for r in residuals if r['test']==key]
        err=[float(x['model_psia'])-float(x['read_psia']) for x in w]
        assert math.isclose(rms(err),reported['rms'],abs_tol=1e-8)
        assert math.isclose(reported['massErrorPct'],100*(joint['mass']/p[key]['fuel']-1),abs_tol=1e-8)
        model=display[key+str(aft)]['model']
        assert all(model[int(x['ms'])//5]==round(float(x['model_psia'])) for x in w)
        marks=[(round(1000*t),val) for t,val in p[key]['trace']]
        assert [[round(float(x['time_s'])*1000),float(x['pressure_psia'])] for x in table('traces.csv') if x['case']==key]==[list(x) for x in marks]
        atmarks=[model[t//5]-v for t,v in marks if 100<=t<=1350]
        after=[model[t//5]-v for t,v in marks if t>1350]
        result[key]=dict(fitGridRms=rms(err),marks=len(atmarks),markRms=rms(atmarks),tailErrorsPsi=after,tailRms=rms(after),massErrorPct=reported['massErrorPct'],jointMassLb=joint['mass'],conditionalColdRms=reported['hotOnly'] if key=='cold' else None)
    training=group('recovery/coverage.csv')
    fresh=group('recovery/weighted.csv')
    scales=[rms([float(x[f'normalized_error_{i}']) for x in training]) for i in range(11)]
    def score(x):
        return max(abs(float(x[f'normalized_error_{i}']))/s for i,s in enumerate(scales))
    assert {int(x['index']) for x in training}==set(range(299))
    cal=[x for x in fresh if x['set']=='calibration']
    held=[x for x in fresh if x['set']=='evaluation']
    assert {int(x['index']) for x in cal}==set(range(299,498))
    assert {int(x['index']) for x in held}==set(range(498,598))
    cutoff=sorted(map(score,cal))[189]
    covered=sum(score(r)<=cutoff for r in held)
    ratio=[s*cutoff for s in scales]
    audit=read('recovery/weighted.json')[aft]
    assert audit['hash']==tag and covered==audit['covered']
    assert all(math.isclose(r,t) for r,t in zip(ratio,audit['relativeWidth']))
    # Compare with actual fits in units of synthetic half widths. No shape output.
    start=[3.32,.21,5.20,.37,19.5,.05,.4,.91,.83,1525,1516] # source/fit.py
    half=read('recovery/coverage.json')[aft]['boxHalfWidth']
    distance=[abs(u-v)/d for u,v,d in zip(joint['x'],start,half)]
    names=[x['quantity'] for x in group('bands.csv')]
    missed=[name for z,name in zip(distance,names) if z>1]
    disjoint=[name for z,q,name in zip(distance,ratio,names) if z>1+q]
    # Compare count of estimates outside the box using the reserved round-two cases.
    # Recreate only the normalized random draws and rejection mask. Never re-run the inversion.
    def normalized(row):
        rng=np.random.default_rng(np.random.SeedSequence([14357771,aft,int(row['index'])]))
        while True:
            z=rng.uniform(-1,1,11)
            a,b,c=[start[i]+z[i]*half[i] for i in (0,1,3)]
            if b+c<=(a+c)*math.sin(math.pi/p['slots']):
                return z
    trial=np.array([normalized(row) for row in held])
    assert np.allclose(np.median(abs(trial),axis=0),audit['medianCentreError'])
    offsets=np.array([[float(r[f'normalized_error_{i}']) for i in range(11)] for r in held])
    count=np.sum(abs(trial+offsets)>1,axis=1)
    result['outsideBoxCount']={'historicalEstimate':len(missed),'maxHeldoutEstimate':int(max(count)),'medianHeldoutEstimate':float(np.median(count)), 'heldoutHistogram':np.bincount(count,minlength=12).tolist()}
    both=sum(float(r['hot_rms'])<=result['hot']['fitGridRms'] and float(r['cold_rms'])<=result['cold']['fitGridRms'] for r in held)
    result['synthetic']=dict(covered=covered,threshold=cutoff,heldout=len(held),narrow={name:q for q,name in zip(ratio,names) if q<1},stopped=sum(int(x['optimizer_finished'])==0 for x in held),outsideTrainingBox=missed,intervalWouldMissBox=disjoint,heldoutFitsAsCloseBoth=both,heldoutMinHot=min(float(r['hot_rms']) for r in held),heldoutMinCold=min(float(r['cold_rms']) for r in held))
    return result
s=time.process_time()
one=case(0)
print('one family CPU seconds',time.process_time()-s)
if '--one' in sys.argv: sys.exit(0)
out={'parameterHash':tag,'protected':one,'burning':case(1)}
(here/'results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
