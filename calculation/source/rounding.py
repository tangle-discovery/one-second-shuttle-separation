from fit import *
from multiprocessing import Pool
import csv
out=Path('../recovery')
out.mkdir(exist_ok=True)
def profile(job):
    aft,j,fillet=job
    g=np.array(json.load(open('../fit%d.json'%aft))[1]['x'])
    x=[start.copy(),g,(g+start)*.5][j]
    x[3]=fillet
    a,opt=solve(x,aft,keep=[u for u in range(11) if u!=3])
    y,d=run(a,aft,spec=(720,300,27))
    errors=np.sqrt(np.mean((y[:,0,ix]-meas[:,ix])**2,axis=1))
    wt=max(abs(d[0,0]/p[k]['fuel']-1) for k in ['hot','cold'])
    margin=(a[0]+a[3])*np.sin(np.pi/p['slots'])-a[1]-a[3]
    valid=margin>=-1e-5 and max(errors)<=40 and wt<=.01
    return [aft,j,fillet,int(opt.success),*errors,100*wt,margin,int(valid),tag]
if __name__=='__main__':
    t=time.process_time()
    print(profile((0,0,.001)),'one CPU s',time.process_time()-t,flush=True)
    with Pool(2) as pool:r=pool.map(profile,[(k,j,f) for k in [0,1] for j in range(3) for f in [.001,.05,.1,.15,.2,.25,.3,.35,.4,.45,.5,.55,.58]])
    with (out/'rounding.csv').open('w') as f0:
        w=csv.writer(f0);w.writerow(['aft','initial_guess','round_in','optimizer_finished','hot_rms_psi','cold_rms_psi','max_weight_error_pct','nonoverlap_margin_in','within_limits','hash']);w.writerows(r)
