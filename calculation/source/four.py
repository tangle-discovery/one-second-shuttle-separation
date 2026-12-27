from replay import *
# Include a paired draw from the extended four-nose study.
def four(st):
    l=1-st;mask=15;d=design(st,5001)
    y,g=compute(st,mask,d);_,old=sim(d,mask)
    hits=np.where((g[:,2,l]>=0).any(1)&(old[:,2,l]<0).all(1))[0]
    h=int(hits[len(hits)//2]);hh,gg=compute(st,0,d)
    case=dict(side=l,mask=mask,draw=h,trial=ui(y,g,hh,l,h))
    c=d[[h]]
    hist=[]
    for scale in (0,1):
        z,test=one(c,l,mask,scale)
        refined=one(c,l,mask,scale,8)[1]
        assert np.allclose(test[2],refined[2],atol=.0021)
        times=np.where(test[2,l]<0,9,test[2,l]);contact=times.min()
        if scale:assert contact==case['trial']['contact'] or abs(contact-case['trial']['contact'])<1e-6
        print(st,scale,'draw',h,'side',l,'mask',mask,'times',test[2,l],'refined',refined[2,l])
        hist.append(dict(path=np.rint(z[:,:,:11]*1e5).astype(int).transpose(1,0,2).tolist(),where=int(times.argmin()),contact=contact))
    ref=one(c,l,0,0)[0]
    ix=int(round(contact/.002))
    case.update(records=hist,refPath=np.rint(ref[:,l,:11]*1e5).astype(int).tolist(),fixedGap=min(min(row[ix][7:]) for row in hist[0]['path'])/1e5)
    print('fixed gap when scaled touches',case['fixedGap']/.0254,'in',flush=True)
    return case
if __name__=='__main__':
    q=json.load(open('scaled.json'))
    for st in (0,1):q['states'][st]['example']=q['states'][st]['example'][:1]+[four(st)]
    json.dump(q,open('scaled.json','w'),separators=(',',':'))
