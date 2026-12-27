import sys
from erosion import *
# Repeat the three laws for the whole interval after the imposed rise.
def history(job):
    aft,k,x=job
    sv=setup(x,aft);series=[]
    for j in (0,1):
        series.append([simulate(x,j,sv,l,finish=1400) for l in (0,1,2,3)])
    a=np.array(series)
    return a[:,:,::5],np.stack([a[:,:,:,6].max(2),a[:,:,:,7].max(2),abs(a[:,:,:,8]).max(2)],axis=-1)
if __name__=='__main__':
    aft=int(sys.argv[1]);jobs=[r for r in inputs() if r[0]==aft]
    tic=time.process_time();history(jobs[0]);print('one',time.process_time()-tic,flush=True)
    with Pool(2) as pool:
        batch=[]
        for i,r in enumerate(pool.imap(history,jobs)):
            batch.append(r)
            if i%10==9:print(i,flush=True)
    data,peaks=map(np.array,zip(*batch))
    np.savez_compressed(gas/f'port{aft}.npz',data=data.astype('f'),peaks=peaks,fields=fields,law=laws,t_ms=np.arange(80,1401,5),hash=tag)
