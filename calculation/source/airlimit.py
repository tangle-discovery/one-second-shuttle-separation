"""One-side failure sensitivity. Keep the primary lookup, blind files and mask definitions intact."""
from maps import *
from collections import Counter
import os
out=Path('../air-test')
out.mkdir(exist_ok=True)
fields=['start','side','mask','silent_count','draws','contact_count','earliest_s','first_pair','central_min_m','central_pair','central_s','central_gap_1s_m','min_m_025','min_m_500','min_m_975','less_than_half_inch','hash']
def compute(start,mask,d,full=False):
    # In the single-side calculation the opposite booster has all eight.
    # The central load follows the count across both boosters. Its trajectory
    # does not use the state of either booster, so two sides can be batched.
    count=mask.bit_count();a=airs[start].copy()
    a[:2,:,6:]*=1-count/8
    a[2,:,6:]*=1-count/16
    c=d.copy();c[:,1]=mask*257
    if full:
        b=c.copy();b[:,1]=mask
        a1=a.copy();a1[1]=airs[start][1]
        sy,sg=solve(b,a1,sub=4)
    y,g=solve(c,a,sub=4)
    if full:
        err=float(np.max(np.abs(sy[:,:,0]-y[:,:,0])))
        assert err<1e-10
        print('one side validation',err,flush=True)
    return y,g
def stats(st,mask,l,y,g):
    v=g[:,:,l];m=v[:,0].min(1);loc=v[0,0].argmin()
    first=np.where(v[1:,2]>=0,v[1:,2],9);earliest=first.min()
    return [st,'LR'[l],mask,mask.bit_count(),len(y)-1,int((first.min(1)<9).sum()),earliest if earliest<9 else '',names[first.argmin()%4] if earliest<9 else '',m[0],names[loc],v[0,1,loc],y[0,20,l,7:11].min(),*quant(m[1:]),int((m[1:]<.0127).sum()),tag]
if __name__=='__main__':
    tic=time.process_time()
    y,g=compute(0,255,design(0,1))
    print('one case CPU',time.process_time()-tic,flush=True)
    for st in (0,1):
        d=design(st,2001)
        y,g=compute(st,15,d[:2],True)
        hy,hg=compute(st,0,d[:201])
        app=[{},{}];plate=[];solo=[];hist=[];best=None
        with (out/f'cases{st}.csv').open('w') as fp:
            writer=csv.writer(fp);writer.writerow(fields)
            for n,mask in enumerate(sorted(range(256),key=lambda m:(m.bit_count() if m!=255 else -1,m))):
                single=mask.bit_count()==1
                y,g=compute(st,mask,d if single else d[:201])
                for l in range(2):
                    row=stats(st,mask,l,y,g);writer.writerow(row)
                    if single:solo.append(g[1:,0,l,:].min(1))
                    if row[5] or mask in (0,1,15,16,240,255):print('case',row[:-1],flush=True)
                    if row[5]:
                        j=np.where((g[:,2,l]>=0).any(1))[0]; key=(mask.bit_count(),-len(j),mask,l)
                        if best is None or best[0]>key:
                            h=int(j[len(j)//2])
                            hh,gg=compute(st,0,d[:len(y)])
                            best=(key,dict(side=l,mask=mask,draw=h,trial=ui(y,g,hh,l,h),healthy=ui(hh,gg,hh,l,h)))
                    app[l][str(mask)]=ui(y[:201],g[:201],hy,l)
                if n%16==0:fp.flush();print('passed',n,flush=True)
        unique,ties=winner(np.array(solo).T)
        report=dict(hash=tag,unique=unique.tolist(),ties=ties,case=best[1] if best else None)
        json.dump(report,(out/f'start{st}.json').open('w'),indent=2)
        json.dump(app,(out/f'paths{st}.json').open('w'),separators=(',',':'))
