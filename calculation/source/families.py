"""Transfer only pressure history discrepancies into the measured force profile.
The official web and total impulses stay fixed. This is a timing sensitivity check.
Run after placements.py from stations/planes/source. No fitted or blind files changed.
"""
from airlimit import *
import path as solver
import hashlib
root=Path('../../..')
base=hashlib.sha256((root/'source/parameters.json').read_bytes()).hexdigest()
t=np.arange(1000)*.002+.001
def shape_series(aft):
    z=np.load(root/f'samples{aft}.npz')
    assert z['hash']==base and sum(z['ok'])==100
    histories=z['y'][z['ok']]
    pairs=[]
    for j,key in enumerate(('hot','cold')):
        item=p[key]
        pressure=np.interp(t,*np.array(item['trace']).T)
        raw=np.interp(t,*np.array(item['force']).T)
        # Slope of the open measured main record only, through its origin.
        main=(t>.1)&(t<item['start']+item['web'])
        k=pressure[main]@raw[main]/(pressure[main]@pressure[main])
        window=np.interp(t,[0,.08,.10,1.3,1.35,2],[0,0,1,1,0,0])
        values=[]
        for row in histories:
            du=np.interp(t,np.arange(201)*.01,row[j,0])-pressure
            candidate=np.maximum(0,raw+window*k*du)
            knee=t<item['web']+item['start'];target=item['webImpulse']
            candidate[knee]*=target/(sum(candidate[knee])*.002)
            candidate[~knee]*=(item['impulse']-target)/(sum(candidate[~knee])*.002)
            assert abs(candidate.sum()*.002-item['impulse'])<1e-8
            values.append(np.c_[candidate+p['altitude']*np.clip(candidate/2000,0,1),np.cumsum(candidate)*.002/item['impulse']])
        pairs.append(np.array(values))
        print(aft,key,'slope',k,flush=True)
    return np.ascontiguousarray(np.concatenate(pairs,axis=2)[:,:,[0,2,1,3]])
def switch():
    src=Path('motion.cpp').read_text()
    assert src.count('const double* curves,')==1
    src=src.replace('const double* curves,','const double* bank,').replace('const double* c=cases+run*32;','const double* c=cases+run*32; const double* curves=bank+int(c[31])*4000;')
    subprocess.run('g++ -x c++ -std=c++17 -O3 -fno-math-errno -fopenmp -shared -fPIC - -o timing.so'.split(),input=src.encode(),check=True)
    solver.lib=ct.CDLL('./timing.so')
def check(aft,st,s,w,touch):
    c=design(st,5001)[1:].copy()
    # Balance all 100 histories within each block of 100 draws. Same assignment in every comparison.
    rand=np.random.default_rng(482519)
    c[:,31]=1+np.concatenate([rand.permutation(100) for _ in range(50)])
    d=c[:2000].copy()
    hy,hg=solve(d,sub=4)
    h=hy[:,:,:,7:11].min((2,3))
    a=airs[st].copy();a[2,:,6:]*=1-s/16
    other=solve(d,a,sub=4)[0][:,:,:,7:11].min(3)
    a[:2,:,6:]*=1-s/8
    m=np.empty((2000,29,16));mins=[]
    for j in range(8):
        u=d.copy();u[:,1]=257*(1<<j)
        y,g=solve(u,a,sub=4)
        for l in range(2):
            m[:,:,8*l+j]=np.minimum(y[:,:,l,7:11].min(2),other[:,:,1-l])
            mins.append(g[:,0,l].min(1))
    assert winner(np.array(mins).T)[1]==1
    for k in range(29):
        u=m[:,k];wins,ties=winner(u)
        ng=sum(wins[j] for j in range(16) if j%8<4)
        for j in range(16):
            w.writerow([aft,st,s,k/20,ids(j//8,j%8),2000,round(2000*wins[j]),round(2000*ng),round(2000*ties),*quant(h[:,k]-u[:,j]),base,tag])
    for mask in [15]:
        y,g=compute(st,mask,c) if s else sim(c,mask)
        for l in range(2):
            contact=np.any(g[:,2,l]>=0,axis=1)
            touch.writerow([aft,st,s,'LR'[l],mask,len(c),sum(contact),*quant(g[:,0,l].min(1)),base,tag])
    print(aft,st,s,'complete',flush=True)
if __name__=='__main__':
    aft=int(sys.argv[1]);ref=design(0,1);start=time.process_time()
    original=solve(ref,sub=4)[0]
    print('pilot CPU',time.process_time()-start,flush=True)
    switch()
    solver.curves=np.concatenate([curves[None],shape_series(aft)])
    assert np.array_equal(original,solve(ref,sub=4)[0])
    ref[:,31]=1
    begin=time.process_time()
    assert not np.array_equal(original,solve(ref,sub=4)[0])
    print('one case CPU',time.process_time()-begin,flush=True)
    with open(f'../family{aft}.csv','w') as a,open(f'../contacts{aft}.csv','w') as b:
        w=csv.writer(a);wr=csv.writer(b)
        w.writerow('aft,start,scaled,time_s,motor,draws,unique,nose_unique,ties,loss_025_m,loss_500_m,loss_975_m,base,hash'.split(','))
        wr.writerow('aft,start,scaled,side,mask,draws,contacts,min_025_m,min_500_m,min_975_m,base,hash'.split(','))
        for i in range(4):
            check(aft,i//2,i%2,w,wr);a.flush();b.flush()
