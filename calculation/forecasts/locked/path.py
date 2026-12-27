import sys,ctypes as ct, json,hashlib,csv,time,subprocess
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
p=json.load(open('parameters.json'));f=p['flight'];tag=hashlib.sha256(Path('parameters.json').read_bytes()).hexdigest()
def define(name,x):
 a=np.array(x);return 'constexpr double '+name+''.join('[%s]'%n for n in a.shape)+'='+json.dumps(x).replace('[','{').replace(']','}')+';\n'
Path('config.h').write_text(''.join(define(k,v) for k,v in (f|{k:p[k] for k in ['axis','stations','spent']}).items()))
subprocess.run('g++ -std=c++17 -O3 -fno-math-errno -fopenmp -shared -fPIC motion.cpp -o motion-build.so'.split(),check=True)
Path("motion-build.so").replace("motion.so")
lib=ct.CDLL('./motion.so')
def ptr(a):
 assert a.dtype==np.float64 and a.flags.c_contiguous
 return ct.c_void_p(a.ctypes.data)
cols=['CN','CLM','CA','CY','CYN','CBL']
def rows(no):
 return list(csv.DictReader(open('../data/ia%d.csv'%no)))
a,b=rows(142),rows(111)
mirror=np.array([1,1,1,-1,-1,-1])
grid_shape=(10,6,11,5,5)
# downstream, outward, down, relative attack, outward change in nose yaw
targets=np.stack(np.meshgrid(np.arange(10)*100,np.arange(6)*50-50,np.arange(11)*50,np.arange(5)*5-15,np.arange(5)*4-4,indexing='ij'),axis=-1).reshape(-1,5)
def table(data,body,jet,alpha,beta):
 grid={}
 for row in data:
  if row['body']!=body or row['jets']!=jet:continue
  if [float(row[k]) for k in ['alpha','beta']]!=[alpha,beta]:continue
  x,ab,bb=[float(row[k]) for k in ['x','alphab','betab']]
  y,z=float(row['y']),float(row['z'])
  if body=='L' and data is b:y=-y
  grid[x,y,z,ab,bb]=np.array([float(row[k] or 0) for k in cols])
 assert grid,(body,jet,alpha,beta)
 nodes=np.array(list(grid));values=np.array(list(grid.values()))
 scale=[180,90,90,6,5]
 tgt=targets.copy()
 if data is a:tgt[:,:3]=np.clip(tgt[:,:3],[0,0,0],[200,100,200])
 tgt[:,3]+=alpha;tgt[:,4]=beta+tgt[:,4]*(-1 if body=='R' else 1)
 d,j=cKDTree(nodes/scale).query(tgt/scale,k=min(5,len(nodes)))
 weights=1/(d*d+.002)
 return (values[j]*weights[:,:,None]).sum(1)/weights.sum(1)[:,None]
def getair(state):
 zero=table(a,'L','off',0,0);change=table(a,'L','both',0,0)-zero
 ship0=table(a,'OET','off',0,0);ds=table(a,'OET','both',0,0)-ship0
 alpha,beta=[(15,15),(5,10)][state]
 left=table(b,'L','off',alpha,beta);right=table(b,'R','off',alpha,beta)
 if state==0:
  base=table(a,'L','off',15,15);delta=table(a,'L','left',15,15)-base
  for i in [2,5]:base[:,i]=left[:,i]
  mix=np.clip((targets[:,2]-200)/100,0,1)[:,None]
  base=base*(1-mix)+left*mix
  ship=table(a,'OET','off',15,15)
  return np.array([np.c_[base,delta],np.c_[right,change*mirror],np.c_[ship,ds]])
 ship=ship0+(table(a,'OET','off',15,15)-ship0)*np.array([3.3/15]*3+[8.8/15]*3)
 return np.array([np.c_[right*mirror,change],np.c_[left*mirror,change*mirror],np.c_[ship*mirror,ds*mirror]])
airs=[np.ascontiguousarray(getair(i)) for i in [0,1]]
def profile(k):
 item=p[k];x=np.arange(1000)*.002+.001
 raw=np.interp(x,*np.array(item['force']).T)
 knee=x<item['web']+item['start'];target=item['webImpulse']
 raw[knee]*=target/(sum(raw[knee])*.002);raw[~knee]*=(item['impulse']-target)/(sum(raw[~knee])*.002)
 return raw+p['altitude']*np.clip(raw/2000,0,1),np.cumsum(raw)*.002/item['impulse']
hot,hb=profile('hot');cold,cb=profile('cold');curves=np.c_[hot,cold,hb,cb].copy(order='C')
def design(i,n):
 r=np.random.default_rng(f['seed']).uniform(-1,1,(n,32));r[0]=0
 c=np.zeros_like(r);c[:,0]=i;c[:,4]=np.mean(f['cg'])+26*r[:,4];c[:,5]=1.4e7+1.e6*r[:,5]
 c[:,6]=(1+r[:,6])/2;c[:,7]=f['starts'][i][0]*(1+.05*r[:,7])
 c[:,8:10]=1+r[:,8:10]*([.25,.45] if i==0 else [.45,.35])
 c[:,10]=r[:,10];c[:,11]=2*r[:,11];c[:,12]=.012*r[:,12];c[:,13]=r[:,13];c[:,14]=1+.2*r[:,14];c[:,15:17]=1
 c[:,17:25]=1+.02*r[:,17:25];c[:,25:29]=r[:,25:29]*[2.,2.,2.,2.]
 return c
def solve(c,air=None,sub=1):
 c=np.ascontiguousarray(c)
 if air is None:air=airs[int(c[0,0])]
 out=np.empty((len(c),29*26+24))
 lib.simulate(len(c),sub,ptr(air),ptr(curves),ptr(c),ptr(out))
 return out[:,:754].reshape(-1,29,2,13),out[:,754:].reshape(-1,3,2,4)
if __name__=='__main__':
 s=time.process_time()
 c=design(0,1);y,g=solve(c);print('cpu',time.process_time()-s)
 print('healthy',y[0,20,:,:7],g)
 for mask in [1,16,32,48,240,4096,12288]:
  c[:,1]=mask;y,g=solve(c);print(mask,y[0,20,:,2],y[0,20,:,5],g[0,0].min(),g[0,2].max())
