from fit import *
from scipy.stats import chi2
import csv
rec=json.load(open('../planted.json'))
plant=np.array(rec['planted']);y,info=run(plant,1);ref=y[:,0].copy()
ref[:,81:]+=np.random.default_rng(711).normal(0,30,ref[:,81:].shape)
# Test inversion at the actual planted shape. No local Gaussian approximation to the parameter surface.
sse=float(np.sum(((ref[:,ix]-y[:,0,ix])/30)**2))
rec.update(jointTest=dict(statistic=sse,degrees=2*len(ix),threshold=chi2.ppf(.95,2*len(ix)),inSet=bool(sse<=chi2.ppf(.95,2*len(ix))),method='Absolute chi-square test at plant. A diagnostic of noise compatibility only.'))
json.dump(rec,open('../planted.json','w'),indent=2)
display=dict(hash=tag);bands=[];residuals=[];summary=[]
for k in [0,1]:
 f=json.load(open('../fit%d.json'%k));z=np.load('../samples%d.npz'%k)
 assert z['hash']==tag
 q=np.percentile(z['x'][z['ok']],[2.5,50,97.5],axis=0)
 for name,lo,mid,hi1 in zip(['bore radius','slot half width','outer tip','vane round','length','axial variation','runout','hot rate','cold rate','hot cstar','cold cstar'],*q):
  bands.append((k,name,lo,mid,hi1,tag))
 x=np.array(f[1]['x']);y,info=run(x,k,spec=(720,300,27));hh,ii=run(np.array(f[0]['x']),k,spec=(720,300,27))
 init=start.copy();init[7:9]=[.841,.769];comp,_=solve(init,k,keep=[0,1,2,3,4])
 fixed=report(comp,k,spec=(720,300,27))
 for j,key in enumerate(['hot','cold']):
  v=np.percentile(z['y'][z['ok'],j,0,:],[2.5,97.5],axis=0)
  rms=lambda a:float(np.sqrt(np.mean((a[j,0,ix]-meas[j,ix])**2)))
  summary.append(dict(aft=k,test=key,rms=rms(y),hotOnly=rms(hh),constrained=fixed['rms'][j],mass=info[j,0],massErrorPct=100*(info[j,0]/p[key]['fuel']-1),gasResidualLb=info[j,1]-info[j,2]-info[j,3],accepted=int(z['ok'].sum()),hash=tag))
  for i in ix:residuals.append((k,key,i,meas[j,i],p['readPsi'],y[j,0,i],y[j,0,i]-meas[j,i],v[0,i//10],v[1,i//10],tag))
  display[key+str(k)]=dict(depth=y[j,1,::5].round(6).tolist(),model=y[j,0,::5].round().tolist(),low=v[0].round().tolist(),high=v[1].round().tolist())
 display['section'+str(k)]=x[:5].round(5).tolist()
for path,head,rows in [('bands','aft,quantity,low,median,high,hash',bands),('residuals','aft,test,ms,read_psia,read_error_psia,model_psia,model_minus_read_psi,low,high,hash',residuals)]:
 with open('../'+path+'.csv','w') as f:out=csv.writer(f);out.writerow(head.split(','));out.writerows(rows)
json.dump(display,open('display.json','w'),separators=(',',':'));json.dump(summary,open('../summary.json','w'),indent=2)
