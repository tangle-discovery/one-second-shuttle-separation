from path import *
from itertools import product
import os
N=int(os.environ.get('DRAWS','2000'));M=max(20,N//10);sub=4
np.set_printoptions(precision=4,suppress=True)
names=['skins','tank_lug','booster_lug','lower_stub']
def ids(l,j):return 'LR'[l]+('N' if j<4 else 'T')+str(j%4+1)
def sim(base,mask=0,late=False,legacy=False,ns=sub):
 d=base.copy();d[:,2 if late else 1]=mask*257;d[:,3]=legacy
 return solve(d,sub=ns)
def quant(a):return [round(float(i),6) for i in np.quantile(a,[.025,.5,.975])]
def winner(v):
 low=v.min(1);keep=(v<=low[:,None]+1e-6)
 return np.mean(keep&(keep.sum(1)[:,None]==1),axis=0),np.mean(keep.sum(1)>1)
def describe(y,g,hy,hg,l):
 v=g[:,:,l];ind=v[:,0].argmin(1);mins=v[:,0].min(1)
 loc=ind[0];hit=(v[:,2]>=0);times=np.where(hit,v[:,2],10.)
 loss=(hy[:,20,l,:]-y[:,20,l,:])
 return [names[loc],round(float(v[0,1,loc]),4),*quant(mins[1:]),*quant((hg[:,0,l,:].min(1)-mins)[1:]),*quant(loss[1:,2]),*quant(loss[1:,5]),int(hit[1:].any(1).sum()),names[times[0].argmin()] if hit[0].any() else '',times[0].min() if hit[0].any() else '',*np.bincount(ind[1:],minlength=4).tolist(),*np.bincount(times.argmin(1)[1:][hit[1:].any(1)],minlength=4).tolist(),*np.round(v[0,0],6),*v[0,1]]
header=['central_min_at','central_min_s']+[k+'_'+q for k in ['min_m','lost_min_m','lost_nose_down_1s_m','lost_skirt_down_1s_m'] for q in ['025','500','975']]+['contact_count','central_first','central_first_s']+[k+n for k in ['min_count_','first_count_','central_min_m_','central_time_s_'] for n in names]
def ui(y,g,healthy,l,draw=0):
 v=g[draw,:,l]
 loss=healthy[:,:,l,[2,5]]-y[:,:,l,[2,5]]
 # 29 poses in 50 millisecond intervals, SI to mm, radians to mrad.
 pos=y[draw,:,l,:11]
 first=np.where(v[2]>=0,v[2],9)
 return dict(path=np.rint(pos*1000).astype(int).tolist(),band=np.rint(np.quantile(loss[1:],[.025,.975],axis=0)*1000).astype(int).tolist(),contact=round(float(first.min()),4),where=int(first.argmin()),hits=int((g[1:,2,l]>=0).any(1).sum()),size=len(y)-1)
def small_tests():
 c=design(0,1);a=time.process_time();y,g=sim(c,16);print('one case CPU',time.process_time()-a,flush=True)
 yy,gg=sim(c,16,ns=8);c[:,16]=-1;c[:,1]=16*257
 rev=airs[0][[1,0,2]]*np.tile(mirror,2)
 z,k=solve(c,rev,sub=4)
 tests=dict(hash=tag,halfStepMaxPositionM=float(np.max(abs(y[:,:,:,:6]-yy[:,:,:,:6]))),mirrorMaxGapM=float(np.max(abs(g[:,0]-k[:,0,::-1]))))
 assert tests['mirrorMaxGapM']<1e-8
 c=design(0,1);c[:,1]=16;single,gs=solve(c,sub=4)
 tests['simultaneousVsSingle']=float(abs(single[:,:,0]-y[:,:,0]).max())
 c=design(0,1);c[0,7]=0
 for mask in [0,1,16,48]:
  u,d=sim(c,mask)
  tests['noAirMask'+str(mask)]=dict(noseDown=u[0,20,0,2],skirtDown=u[0,20,0,5],minimum=d[0,0,0].min())
 json.dump(tests,open('../path-checks.json','w'),indent=2);print(tests,flush=True)
def main():
 Path("../recalculated").mkdir(exist_ok=True)
 small_tests();tic=time.monotonic()
 single=[];patterns=[];blind=[];app={'hash':tag,'states':[]};rank=[]
 for start in range(2):
  draws=design(start,N+1);base=draws[:M+1]
  hy,hg=sim(draws)
  result=[[],[]];samples=[]
  for late in [False,True]:
   allmins=[];rows=[]
   for j in range(8):
    y,g=sim(draws,1<<j,late)
    for l in [0,1]:
     allmins.append(g[1:,0,l,:].min(1))
     row=describe(y,g,hy,hg,l)
     rows.append([start,ids(l,j),'late100' if late else 'silent',N,*row])
   unique,ties=winner(np.array(allmins).T)
   for i,row in enumerate(rows):single.append([*row,unique[i],ties,tag])
   rank.append(dict(start=start,late=late,ties=ties,unique=unique.tolist()))
   print('singles',start,late,'ties',ties,'contacts',[(r[1],r[18]) for r in rows if r[18]],time.monotonic()-tic,flush=True)
  for j in range(-1,8):
   y,g=sim(base,0 if j==-1 else 1<<j,legacy=True)
   for l in [0,1]:
    if j==-1:ly,lg=y,g
    blind.append([start,ids(l,j) if j>=0 else 'healthy'+'LR'[l],M,*describe(y,g,ly,lg,l),tag])
  for mask in range(256):
   y,g=sim(base,mask)
   for l in [0,1]:
    stats=describe(y,g,hy[:M+1],hg[:M+1],l)
    r=ui(y,g,hy[:M+1],l)
    result[l].append(r)
    patterns.append([start,'LR'[l],mask,' '.join(ids(l,j) for j in range(8) if mask&(1<<j)),M,*stats,json.dumps(r['path'],separators=(',',':')),tag])
    hits=np.where((g[:,2,l]>=0).any(1))[0]
    if len(hits) and (not samples or mask.bit_count()<samples[0]['mask'].bit_count()):
     h=hits[len(hits)//2];samples=[dict(side=l,mask=mask,draw=int(h),trial=ui(y,g,hy[:M+1],l,h),healthy=ui(hy[:M+1],hg[:M+1],hy[:M+1],l,h))]
   if mask%64==0:print('mask',start,mask,time.monotonic()-tic,flush=True)
  app['states'].append(dict(groups=result,example=samples,unique=max(rank[-2]['unique']),ties=rank[-2]['ties']))
  print('examples',[(j['mask'],j['side']) for j in samples],flush=True)
  json.dump(app,open('paths.json','w'),separators=(',',':'))
 for path,head,rows0 in [('map',['start','motor','event','draws',*header,'unique_worst_share','tie_share','hash'],single),('patterns',['start','side','mask','silent','draws',*header,'path_mm_mrad','hash'],patterns),('recalculated/K5',['start','motor','draws',*header,'hash'],blind)]:
  with open('../'+path+'.csv','w') as file:
   w=csv.writer(file);w.writerow(head);w.writerows(rows0)
 print('wall',time.monotonic()-tic)
if __name__=='__main__':main()
