"""At the drawing stations, bound the effect of using part of the lower spherical surface."""
from airlimit import *
ticks=[8,12,20,28]
inch=.0254
def limits(y,d):
    t=y[:,ticks];tip=f['boosterNose']
    radius=(f['stub'][2]+d[:,None,None,13])*inch
    # Work in a mirrored frame, origin at the original nose centre, outward positive.
    n=t[...,:3];axis=(n-t[...,3:6])/f['boosterLength']/inch
    axis[...,0]+=1
    assert np.max(abs(np.linalg.norm(axis,axis=-1)-1))<1e-10
    point=np.array([tip-f['aft'],-f['stub'][0],f['stub'][1]])*inch
    def distance(v):
        rel=v-n
        along=np.clip(np.sum(rel*axis,axis=-1),(tip-f['skinEnd'])*inch,(tip-f['skinStart'])*inch)
        return np.linalg.norm(rel-along[...,None]*axis,axis=-1)-f['bodyRadius']*inch
    full=distance(point)-radius
    assert np.max(abs(full-t[...,10]))<1e-9
    rest=t[...,7:10].min(-1)
    # Upper bounds: unrestricted patch, centre of the projected arc, and assumed subset of arc.
    def ray(deg):
        a=np.deg2rad(deg)
        return distance(point+radius[...,None]*np.array([0,np.cos(a),np.sin(a)]))
    centre=ray(0)
    arc=np.minimum.reduce([ray(a) for a in range(-30,31,5)])
    low=np.minimum(rest,full)
    high=np.minimum(rest,full+2*radius)
    result=np.stack([low,high,np.minimum(rest,centre),np.minimum(rest,arc)])
    assert np.min(result[1:]-low)>-1e-9
    return result
def sweep(st,scaled,n):
    d=design(st,n+1)[1:]
    healthy=limits(solve(d,sub=4)[0],d).min(-1)
    a=airs[st].copy();a[2,:,6:]*=1-scaled/16
    opposite=limits(solve(d,a,sub=4)[0],d)
    a[:2,:,6:]*=1-scaled/8
    m=[]
    for j in range(8):
        c=d.copy();c[:,1]=257*(1<<j)
        l=limits(solve(c,a,sub=4)[0],d)
        for side in (0,1):m.append(np.minimum(l[...,side],opposite[...,1-side]))
    return healthy,np.stack(m,axis=-1)
def emit(st,scale,w):
    h,m=sweep(st,scale,2000)
    for k,tick in enumerate(ticks):
        lo=m[0,:,k]
        baseline=winner(lo)[0];j=baseline.argmax()
        for b,label in enumerate(['sphere','any','horizontal','arc30']):
            hi=m[b,:,k];op=np.delete(lo,j,axis=1).min(1)
            locked=(hi[:,j]+1e-6<op).sum()
            possible=(lo[:,j]+1e-6<np.delete(hi,j,axis=1).min(1)).sum()
            nose=list(range(8));tail=list(range(8,16))
            def robust(a,c):return (hi[:,a].min(1)+1e-6<lo[:,c].min(1)).sum()
            lossLo=quant(h[0,:,k]-hi[:,j]);lossHi=quant(h[b,:,k]-lo[:,j])
            w.writerow([st,scale,tick/20,label,ids(j%2,j//2),2000,round(baseline[j]*2000),locked,possible,robust(nose,tail),robust(tail,nose),*lossLo,*lossHi,tag])
            if tick==20:print(st,scale,label,ids(j%2,j//2),round(baseline[j]*2000),locked,possible,robust(tail,nose),lossLo,lossHi,flush=True)
if __name__=='__main__':
    start=time.process_time();limits(solve(design(0,1),sub=4)[0],design(0,1))
    print('one CPU',time.process_time()-start,flush=True)
    with open('../patch.csv','w') as fp:
        w=csv.writer(fp);w.writerow('start,scaled,time_s,required_surface,leader,draws,nominal_unique,guaranteed_unique,possible_upper,guaranteed_nose,guaranteed_tail,loss_lower_025_m,loss_lower_500_m,loss_lower_975_m,loss_upper_025_m,loss_upper_500_m,loss_upper_975_m,hash'.split(','))
        for j in range(4):
            emit(j//2,j%2,w);fp.flush()
