"""Check the pressure bump under three historical closures. Local refits held fixed."""
import csv
from level_arcs import closed
from level import *
from fit import run
psi=6894.757293
inch=.0254
fields=['head_psi','aft_psi','G_kg_m2s','aft_u_over_isothermal_a','extra_mm_s','N','peak_N','peak_extra_mm_s','continuity_relative','depth_m']
gas=Path('../gas');gas.mkdir(exist_ok=True)
so=Path(temp.name).resolve()/'port.so'
subprocess.run(['g++','-std=c++17','-O3','-fno-math-errno','-fPIC','-shared','port.cpp','-o',str(so)],check=True)
lib2=ct.CDLL(str(so))
laws=['base','LR53','LR70','wall']
step=0.00005
def setup(x,aft):
    g=closed(x,aft,27,np.arange(761)*.05)*[1.e-9,1.e-6]
    return np.ascontiguousarray(g),run(x,aft)[0][:,1,80]*inch
def simulate(x,j,setup,law,finish=100,cells=10,strength=1.,rough=.0002):
    geo,burnt=setup
    cs=x[9+j];key=['hot','cold'][j]
    t,y=np.array(P[key]['trace']).T
    z=np.array([P['flowRT']*cs**2,cs,x[4]*inch,np.pi*(P['throat']*inch/2)**2,np.pi*(P['grain']['R']*inch)**2,P['freeExtra']*inch**3,P['density']*.45359237/inch**3,x[7+j]*inch,P['exponent'],P['psia']*psi,np.interp(.08,t,y)*psi,burnt[j]])
    v=np.zeros((finish-79,len(fields)))
    k=lib2.band(cells,finish,ptr(z),ptr(geo),len(geo),ct.c_double(step),law,ct.c_double(strength),ct.c_double(rough),ptr(v))
    assert k==0 and np.isfinite(v).all() and np.max(abs(v[:,8]))<1e-7,k
    return v
if __name__=='__main__':
    x=np.array(fits[0]['x']);s0=time.process_time();sv=setup(x,0);v=simulate(x,0,sv,1,1400)
    print('pilot CPU',time.process_time()-s0,flush=True)
    print(v[20],v[-1],flush=True)
    with (gas/'grids.csv').open('w') as fp:
        w=csv.writer(fp);w.writerow(['aft','test','cells','law','ms',*fields,'hash'])
        for aft in (0,1):
            x=np.array(fits[aft]['x']);s=setup(x,aft)
            for j in (0,1):
                for n in (5,10,20):
                    for i,name in enumerate(laws):
                        data=simulate(x,j,s,i,1400,n)
                        for k,r in enumerate(data[::5]):w.writerow([aft,['hot','cold'][j],n,name,80+k*5,*r,tag])
                        print(aft,j,n,name,*data[20,[0,1,4,6]].round(4),flush=True)
