from fit import *
import multiprocessing as mp,csv
directory=Path('..')
def trial(arg):
 kind,seed=arg
 gen=np.random.default_rng(seed+5180)
 if kind==2:
  rec=json.load(open('../planted.json'));x=np.array(rec['x'])
  ref,info=run(x,1);ref=ref[:,0,:].copy()
  ref[:,81:]+=gen.normal(0,30,ref[:,81:].shape)
  z,opt=solve(x,1,ref,weight=rec['mass'],n=34)
  return z
 k=kind
 data=json.load(open('../fit%d.json'%k))
 x=np.array(data[1]['x'])
 ref=meas.copy()
 for i in range(2):
  knots=np.arange(0,2.101,.03)
  e=np.interp(timeaxis,knots,gen.normal(0,30,len(knots)))
  ref[i,81:]=np.interp(timeaxis[81:]+gen.uniform(-.006,.006),timeaxis,meas[i])+e[81:]
 z,opt=solve(x,k,ref,weight=gen.uniform(76.85,77.15),n=28)
 y,inf=run(z,k)
 return (z,inf[0,0],np.sqrt(np.mean((y[:,0,ix]-meas[:,ix])**2,axis=1)),y[:,:,::10])
if __name__=='__main__':
 s=time.monotonic()
 for k in [2,0,1]:
  s0=time.monotonic();trial((k,743));print('one',k,time.monotonic()-s0,flush=True)
  with mp.Pool(3) as pool:res=pool.map(trial,[(k,i) for i in range(100)])
  if k==2:
   rec=json.load(open('../planted.json'));best=np.array(rec['x']);delta=np.abs(np.array(res)-best)
   # Simultaneous max-standardised error interval, conditional on the model.
   scale=delta.std(axis=0);radius=np.quantile((delta/scale).max(axis=1),.95)*scale
   rec.update(bootstrap95=radius.tolist(),bootstrapInside=(abs(best-np.array(rec['planted']))<=radius).tolist())
   json.dump(rec,open('../planted.json','w'),indent=2)
   print('joint',rec['bootstrapInside'],flush=True)
  else:
   z,m,rms,y=map(np.array,zip(*res))
   ok=(rms.max(axis=1)<=40)&(abs(m-77)<.46)
   print(k,len(m),ok.sum(),np.percentile(rms,[5,50,95],axis=0),flush=True)
   np.savez('../samples%d.npz'%k,x=z,mass=m,rms=rms,ok=ok,y=y,hash=tag)
 print('wall',time.monotonic()-s)
