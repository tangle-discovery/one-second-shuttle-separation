import numpy as np,ctypes as ct,json,time,sys,hashlib
from scipy.optimize import least_squares
from pathlib import Path
p=json.load(open('parameters.json'))
tag=hashlib.sha256(open('parameters.json','rb').read()).hexdigest()
lib=ct.CDLL('./front.so')
def ptr(a):
 assert a.dtype==np.float64 and a.flags.c_contiguous
 return ct.c_void_p(a.ctypes.data)
c=ct.c_double
phys=np.array([p['grain']['R'],p['slots'],p['density'],np.pi*p['throat']**2/4,p['flowRT'],p['freeExtra'],p['psia'],p['exponent']])
timeaxis=np.arange(2001)*.001
def read(k):
 t,y=np.array(p[k]['trace']).T
 return np.interp(timeaxis,t,y)
meas=np.array([read(k) for k in ['hot','cold']])
def shape(x,aft,n=240,nq=80,nz=9):
 V=np.zeros(n+1)
 lib.shape(ptr(x),ptr(phys),ptr(V),n,nq,nz,aft)
 return V
def run(x,aft,spec=(),ref=meas):
 V=shape(x,aft,*spec)
 res=np.zeros((2,2,len(timeaxis)));inf=np.zeros((2,4))
 for i in range(2):
  lib.march(ptr(V),len(V)-1,ptr(phys),c(x[4]),c(x[7+i]),c(x[9+i]/.0254),ptr(ref[i]),ptr(res[i]),len(timeaxis),ptr(inf[i]))
 return res,inf
ix=np.arange(100,1360,10)
start=np.array([3.32,.21,5.20,.37,19.5,.05,.4,.91,.83,1525,1516])
low=np.array([2.95,.11,4.9,.001,18,0,0,.74,.65,1490,1481])
hi=np.array([3.77,.36,5.53,.58,21.5,.25,1.1,1.05,.96,1560,1551])
def err(x,aft,ref=meas,fires=2,weight=77,spec=()):
 y,info=run(x,aft,spec,ref)
 return np.r_[((y[:fires,0,ix]-ref[:fires,ix])/p['readPsi']).ravel(),(info[0,0]-weight)/.045,(x[9:]-start[9:])/10,max(0,x[1]+x[3]-(x[0]+x[3])*np.sin(np.pi/p['slots']))*1e3]
def solve(x,aft,ref=meas,fires=2,weight=77,spec=(),keep=None,n=70):
 if keep is None:keep=np.arange(11)
 def fun(u):
  z=x.copy();z[keep]=u
  return err(z,aft,ref,fires,weight,spec)
 opt=least_squares(fun,x[keep],bounds=(low[keep],hi[keep]),diff_step=2.e-4,max_nfev=n,x_scale='jac')
 z=x.copy();z[keep]=opt.x
 return z,opt
def report(x,aft,ref=meas,spec=()):
 y,info=run(x,aft,spec,ref);rms=np.sqrt(np.mean((y[:,0,ix]-ref[:,ix])**2,axis=1))
 print('aft',aft,'RMS',rms,'mass',info[0,0], 'params',x.round(4),flush=True)
 return dict(rms=rms.tolist(),mass=info[0,0],balance=info.tolist(),x=x.tolist(),aft=aft,parameterHash=tag)
if __name__=='__main__':
 s=time.process_time();run(start,1);print('one pair',time.process_time()-s,flush=True)
 # recover noisy synthetic shape before admission of either experimental outcome
 planted=start.copy();planted[1]=.19;planted[2]=5.22;planted[3]=.32
 y,inf=run(planted,1)
 ref=y[:,0,:].copy()
 ref[:,81:]+=np.random.default_rng(711).normal(0,30,ref[:,81:].shape)
 x,opt=solve(start,1,ref,weight=inf[0,0])
 rec=report(x,1,ref)
 sigma=np.sqrt(np.diag(np.linalg.pinv(opt.jac.T@opt.jac)))
 rec.update(planted=planted.tolist(),linear95=(1.96*sigma).tolist(),inside=(abs(x-planted)<=1.96*sigma).tolist())
 print('inside',rec['inside'])
 json.dump(rec,open('../planted.json','w'),indent=2)
 for aft in [0,1]:
  x,opt=solve(start,aft,fires=1,keep=np.array([0,1,2,3,4,5,6,7,9]),weight=p['hot']['fuel'])
  x,opt=solve(x,aft,keep=[8])
  out=[report(x,aft)]
  x,opt=solve(x,aft)
  out.append(report(x,aft))
  out.append(report(x,aft,spec=(720,300,27)))
  json.dump(out,open('../fit%d.json'%aft,'w'),indent=2)
 print('cpu',time.process_time()-s)
