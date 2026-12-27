from path import *
# Grouped Saltelli pick-freeze, Jansen variance estimates.
n=512
groups=dict(cg=[4],transverse_inertia=[5],hot_cold_mix=[6],dynamic_pressure=[7],air_load_scale=[8,9],angular_lookup=[25,26,27,28],thrust_direction=[10,11],delay=[12],stub=[13],residual=[14],motor_scatter=list(range(17,25)),loss_place=[1])
out=csv.writer(open('../sensitivity.csv','w'));out.writerow(['start','response','factor','n','variance','first_order','total','hash'])
for i in range(2):
 d=design(i,2*n+1)[1:]
 d[:,1]=2**np.random.default_rng(f['seed']+7).integers(0,16,len(d))
 def evals(c):
  y,g=solve(c,sub=4)
  sides=(c[:,1]>=256).astype(int);j=np.arange(n)
  return np.array([g[j,0,sides].min(1),g[j,0,sides,3],y[j,20,sides,2],y[j,20,sides,5]])
 a,b=d[:n],d[n:];ya,yb=evals(a),evals(b);v=np.var(np.c_[ya,yb],axis=1)
 for key,ix in groups.items():
  z=a.copy();z[:,ix]=b[:,ix]
  yz=evals(z)
  for q,name in enumerate(['minimum_m','stub_min_m','nose_down_1s_m','tail_down_1s_m']):
   first=total='undefined'
   if v[q]>1e-14:
    first=1-np.mean((yb[q]-yz[q])**2)/(2*v[q])
    total=np.mean((ya[q]-yz[q])**2)/(2*v[q])
   out.writerow([i,name,key,n,v[q],first,total,tag])
