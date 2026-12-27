from fit import *
from scipy.linalg import solve_banded
h=p['heat']
def wall(case,N,scale=1,laser=None,dt=.001):
 temp=298.15 if laser else (p[case]['F']-32)*5/9+273.15
 r0=p['throat']*.0254/2*(2/3 if laser else 1)
 r=np.linspace(r0,r0+h['wall']*(2/3 if laser else 1),N+1)
 dr=r[1]-r[0]
 mid=(r[1:]+r[:-1])/2
 volume=np.diff(np.r_[r[0],mid,r[-1]]**2)/2
 T=r*0+temp
 samples=[]
 for j in range(round(2/dt)+1):
  t=j*dt
  if j%round(.005/dt)==0:
   strain=np.average(T-temp,weights=volume)*h['cte']
   samples.append([t,T[0],np.interp(.01,r-r0,T),T[-1],strain])
  k=np.interp(T,h['kelvin'],h['conductivity'])
  cp=np.interp(T,h['kelvin'],h['cp'])
  cond=mid*(k[1:]+k[:-1])/(2*dr)
  diag=cp*h['density']*volume/dt;b=diag*T
  diag[:-1]+=cond;diag[1:]+=cond
  if laser:
   if t<1:b[0]+=laser*r0
  else:
   pressure=np.interp(t,timeaxis,meas[int(case=='cold')])
   coef=scale*h['h']*(max(0,pressure-15)/1920)**.8*r0
   b[0]+=coef*h['gas'];diag[0]+=coef
  T=solve_banded((1,1),np.array([np.r_[0,-cond],diag,np.r_[-cond,0]]),b,check_finite=False)
 return np.array(samples)
if __name__=='__main__':
 d={'hash':tag,'columns':['s','bore_K','10mm_K','back_K','mean_free_strain']}
 for case in ['hot','cold']:
  for N in [50,100,200]:
   a=time.process_time();s=wall(case,N)
   d[case+str(N)]=s.tolist()
   print(case,N,'CPU',round(time.process_time()-a,3),'peak',s[:,1].max(),flush=True)
  print('last grid max diff',abs(s[:,1]-np.array(d[case+'100'])[:,1]).max())
  for coef in [.6,1.25]:d[case+'h'+str(coef)]=wall(case,200,coef).tolist()
 for i,q in enumerate(h['laser']):d['laser'+str(i)]=wall('hot',200,laser=q).tolist()
 json.dump(d,open('../heat.json','w'),separators=(',',':'))
 json.dump({k:np.array(d[k+'200'])[:,1:4].round().tolist() for k in ['hot','cold']},open('temperature.json','w'),separators=(',',':'))
