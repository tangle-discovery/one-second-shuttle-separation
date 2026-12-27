from port import *
from statistics import NormalDist
from multiprocessing import Pool
def test(job):
    aft,k,x=job
    sv=setup(x,aft);rows=[]
    for j,key in enumerate(('hot','cold')):
        t,y=np.array(P[key]['trace']).T
        obs=np.interp(.100,t,y)
        # Pointwise normal reading allowance. Take the maximum reading in the timing interval.
        cap=max(np.interp(np.linspace(.092,.108,17),t,y))+NormalDist().inv_cdf(.95)*P['readPsi']
        # Compare identical initial states. No choice of shape after examining this comparison.
        at=[simulate(x,j,sv,l,finish=160) for l in range(4)]
        a,b,c,d=[r[20] for r in at]
        wall=simulate(x,j,sv,3,finish=160,rough=.0004)
        assert max(r[:,8].max() for r in at)<1e-7
        row=[aft,k,key,obs,cap,a[0],b[0],c[0],d[0],b[4],c[4],d[4],d[2],d[3],d[5],at[3][-1,6],wall[-1,6],max(abs(r[:,8]).max() for r in at)]
        # Invert the 100 ms reading under each spatial profile independently.
        for law in [1,2]:
            if a[0]>cap:
                row+=['','',0,'baseline high'];continue
            lo=0.;hi=1.;last=a;top=at[law][20]
            while top[0]<=cap and hi<64:
                lo=hi;hi*=2;last=top;top=simulate(x,j,sv,law,strength=hi)[20]
            assert top[0]>cap
            for it in range(10):
                mid=(lo+hi)/2
                r=simulate(x,j,sv,law,strength=mid)[20]
                assert last[0]-.02<=r[0]<=top[0]+.02
                if r[0]>cap:hi=mid;top=r
                else:lo=mid;last=r
            row+=[last[4],top[4],hi,'bracketed']
        rows.append(row+[tag])
    return rows
def inputs():
    for aft in [0,1]:
        z=np.load('../samples%d.npz'%aft)
        assert str(z['hash'])==tag and z['ok'].all()
        for k,x in enumerate(z['x']):yield aft,k,x
if __name__=='__main__':
    tic=time.process_time();row=test(next(inputs()));print('one case',time.process_time()-tic,row,flush=True)
    hdr='aft draw test read_psi cap_psi base_psi LR53_psi LR70_psi wall_psi LR53_mm_s LR70_mm_s wall_mm_s G_kg_m2s u_over_a N peak_N peak_N_rough peak_mass_resid low53 high53 multiplier53 status53 low70 high70 multiplier70 status70 hash'.split()
    with (gas/'comparison.csv').open('w') as f:
        w=csv.writer(f);w.writerow(hdr)
        with Pool(2) as pool:
            for i,rows in enumerate(pool.imap(test,inputs())):
                w.writerows(rows)
                if i%20==0:print('passed',i,flush=True);f.flush()
