from pathlib import Path
import numpy as np, hashlib, csv,json
def load(f):
    z=list(csv.DictReader(open('../gas/'+f+'.csv')))
    assert all(r['hash']==tag for r in z)
    return z
tag=hashlib.sha256(Path('parameters.json').read_bytes()).hexdigest()
rows=load('comparison'); assert len(rows)==400
grid=load('grids')
def col(a,k):
    return np.array([float(r[k]) for r in a if r[k]])
def span(v):return [float(a) for a in np.quantile(v,[0,.5,.95,1])]
summary=dict(hash=tag,keys=['minimum','median','95th_sample_percentile','maximum'],conditions=[])
for aft in (0,1):
 for test in ('hot','cold'):
    a=[r for r in rows if r['test']==test and int(r['aft'])==aft]
    assert len(a)==100
    def x(k):return col(a,k)
    z=dict(test=test,aft=aft,baseline_high=100-len(x('high53')),cap_psi=x('cap_psi')[0],
           **{k:span(x(k)) for k in ['base_psi','LR53_psi','LR70_psi','LR53_mm_s','LR70_mm_s','wall_mm_s','peak_N','peak_N_rough','high53','high70']})
    for key in ('LR53','LR70','wall'):
        z[key+'_over']=int(sum(x(key+'_psi')>x('cap_psi')))
    summary['conditions'].append(z)
summary.update(max_continuity=max(col(rows,'peak_mass_resid')),max_grid_residual=max(abs(col(grid,'continuity_relative'))))
for k in ['head_psi','extra_mm_s']:
    a,b=[col([r for r in grid if int(r['cells'])==n and r['ms']=='100'],k) for n in (10,20)]
    summary['grid_change_100ms_'+k]=float(max(abs(a-b)))
for aft in (0,1):
 file=Path('../gas/port%d.npz'%aft)
 if file.exists():
    z=np.load(file);assert z['hash']==tag and z['data'].shape==(100,2,4,265,10)
    summary['whole%d'%aft]=dict(max_N=float(z['peaks'][:,:,3,0].max()),max_continuity=float(z['peaks'][:,:,:,2].max()),peak_additions=z['peaks'][:,:,:,1].max((0,1)).tolist())
Path('../gas/summary.json').write_text(json.dumps(summary,indent=2)+'\n')
for z in summary['conditions']:
 print(z['aft'],z['test'],z['cap_psi'],*[z[k] for k in ['baseline_high','LR53_over','LR70_over','wall_over','high53','high70','peak_N_rough']])
