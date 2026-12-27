"""Store both sides of the same draw and compare two extensions of the tunnel loads."""
from airlimit import *
src=Path('motion.cpp').read_text()
for a1,b1 in [('cols*29','cols*701'),('ix/25*cols','ix*cols'),('ix%25==0','true'),('k%(25*nsub)','k%nsub')]:
    assert a1 in src
    src=src.replace(a1,b1)
subprocess.run('g++ -x c++ -std=c++17 -O3 -fno-math-errno -fopenmp -shared -fPIC - -o detail.so'.split(),input=src.encode(),check=True)
full=ct.CDLL('./detail.so')
def one(d,l,mask,scaled,sub=4):
    st=int(d[0,0]);a=airs[st].copy()
    a[l,:,6:]*=1-scaled*mask.bit_count()/8
    a[2,:,6:]*=1-scaled*mask.bit_count()/16
    c=d.copy();c[0,1]=mask<<(l*8)
    frames=np.zeros((701*26+24))
    full.simulate(1,sub,ptr(a),ptr(curves),ptr(c),ptr(frames))
    return frames[:-24].reshape(701,2,13),frames[-24:].reshape(3,2,4)
def anchors(st,mask):
    # Opposite side when exactly one side loses this many.
    a=airs[st].copy();a[2,:,6:]*=1-mask/16
    y,g=solve(design(st,1),a,sub=4)
    return [dict(path=np.rint(y[0,:,l,:11]*1000).astype(int).tolist(),contact=9) for l in [0,1]]
def detail(st):
    t=json.load((out/f'start{st}.json').open());assert t['hash']==tag
    example=t['case'];l=example['side'];i=example['draw'];mask=example['mask']
    d=design(st,i+1)[i:i+1];C=[]
    frame0,g0=one(d,l,0,0)
    for scaled in [0,1]:
        y,g=one(d,l,mask,scaled);v,w=one(d,l,mask,scaled,8)
        ind=g[2,l].copy();ind[ind<0]=9
        contact=ind.min()
        win=int(ind.argmin());stop=min(700,int(round(contact/.002)))
        C.append(dict(name=['Fixed','Scaled'][scaled],path=np.rint(y[:,:,[*range(11)]]*1e5).astype(int).transpose(1,0,2).tolist(),where=win,contact=contact))
        print(st,scaled,'draw',i,'side',l,'mask',mask,'closest',g[0,l],'when',g[1,l],'touch',g[2,l],'refined',w[2,l],flush=True)
        if scaled:assert abs(example['trial']['contact']-contact)<1e-7
    ix=int(round(C[1]['contact']/.002))
    example.update(records=C,refPath=np.rint(frame0[:,l,:11]*1e5).astype(int).tolist(),fixedGap=min(min(row[ix][7:]) for row in C[0]['path'])/1e5)
    print('fixed gap at scaled touch',example['fixedGap'],'m')
    joint=dict(groups=json.load((out/f'paths{st}.json').open()),other=[anchors(st,n) for n in range(9)],unique=max(t['unique']),ties=t['ties'],example=[example])
    return joint
if __name__=='__main__':
    result=dict(hash=tag,states=[detail(st) for st in [0,1]])
    json.dump(result,open('scaled.json','w'),separators=(',',':'))
