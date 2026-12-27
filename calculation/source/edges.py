"""Pointwise bands in a single midsection, grouped by the two end hypotheses."""
import numpy as np, json, hashlib, time, csv
from pathlib import Path
tag=hashlib.sha256(Path('parameters.json').read_bytes()).hexdigest()
p=json.load(open('parameters.json'))
R=p['grain']['R']
def trace(x,w,n):
    # Same branch order as front.cpp. Angle zero is the slot centre.
    r,h,u,f=[v[:,None,None] for v in x[:,:4].T]
    theta=np.linspace(0,np.pi/p['slots'],n+1)[None,None,:]
    co=np.cos(theta);si=np.sin(theta)
    cy=h+f;cx=np.sqrt((r+f)**2-cy**2);c=u-h
    H=h+w[:,:,None];cross=cy*co-cx*si;mid=cx*co+cy*si
    d=np.where(H*co>c*si,c*co+np.sqrt(np.maximum(0,H**2-(c*si)**2)),
       np.where((f>w[:,:,None])&(cross>=0)&(H*co<cx*si),mid-np.sqrt(np.maximum(0,(f-w[:,:,None])**2-cross**2)),
                np.maximum(H/np.maximum(si,1e-12),r+w[:,:,None])))
    left=1-np.minimum(1,d/R)
    area=left*(2-left)
    a=(.5*(area[:,:,0]+area[:,:,-1])+area[:,:,1:-1].sum(2))/n
    return left,a/a[:,0,None]
def main():
    out={'hash':tag};rows=[]
    start=time.process_time()
    for k in range(2):
        z=np.load('../samples%d.npz'%k)
        assert z['hash']==tag
        x=z['x'][z['ok']]
        for j,name in enumerate(['hot','cold']):
            w=z['y'][z['ok'],j,1,:141]
            if k+j==0:
                trace(x[:1],w[:1],96);print('one CPU',time.process_time()-start,flush=True)
            a,area=trace(x,w,96)
            assert np.all(np.diff(area,axis=1)<1.e-9)
            q=np.quantile(a,[.025,.5,.975],axis=0).transpose(1,0,2)
            v=np.quantile(area,[.025,.5,.975],axis=0).T
            rows.extend([[k,name,i*10,len(x),*row,tag] for i,row in enumerate(v)])
            out[name+str(k)]={'edges':np.rint(q*10000).astype(int).tolist(),'areas':np.rint(v*1000).astype(int).tolist(),'n':len(x)}
    with open('../recovery/section.csv','w') as f:
        c=csv.writer(f);c.writerow(['aft','test','ms','fits','area_fraction_low','median','high','hash']);c.writerows(rows)
    Path('edges.json').write_text(json.dumps(out,separators=(',',':')))
if __name__=='__main__':main()
