"""Hold every trajectory fixed. Stress the measurement surfaces against attachment stations."""
from airlimit import *
import path as flight
target=Path('../stations');target.mkdir(exist_ok=True)
src=Path('motion.cpp').read_text()
# Outside the contact regions the original capsule remains unchanged.
# Extended skin for distance from a forward fitting to the cylindrical section.
a=src.index('V mount=');b=src.index('for(int j=0;j<4;j++){int id',a)
block=src[a:b].replace('::forward','c[29]').replace('shipStation-aft','shipStation-c[30]').replace('cg-skinStart','cg-c[31]')
src=src[:a]+block+src[b:]
subprocess.run('g++ -x c++ -std=c++17 -O3 -fno-math-errno -fopenmp -shared -fPIC - -o station.so'.split(),input=src.encode(),check=True)
flight.lib=ct.CDLL('./station.so')
def run(st,rule,mode):
    d=design(st,5001)
    d[:,29:32]=[447,1511,410]
    if mode=='stress':
        # Correlated across masks and air rules. Axial offsets are assumptions.
        r=np.random.default_rng(9087).uniform(-1,1,(5001,2));r[0]=0
        d[:,29:31]+=r*[20,50]
    def solve1(mask,n):
        return sim(d[:n+1],mask) if not rule else compute(st,mask,d[:n+1])
    t=time.process_time();solve1(1,0);print('CPU',time.process_time()-t,flush=True)
    hy,hg=solve1(0,2000)
    common=hy[1:,:,:,7:11].min((2,3))
    ax=airs[st].copy();ax[2,:,6:]*=1-rule/16
    other=solve(d[:2001],ax,sub=4)[0][1:,:,:,7:11].min(3)
    ranks=[];allmin=[];raw=[];sites=[]
    for m in [1<<j for j in range(8)]+[15,7,11,13,14]:
        single=m.bit_count()==1
        y,g=solve1(m,2000 if single else 5000)
        for l in [0,1]:
            row=stats(st,m,l,y,g)
            if row[5]:print(mode,st,rule,row[:8],flush=True)
            raw.append(row)
            if single:
                ranks.append(np.minimum(y[1:,:,l,7:11].min(2),other[:,:,1-l]))
                allmin.append(g[1:,0,l].min(1))
                sites.append(y[1:,:,l,7:11].argmin(2))
    name=mode+str(st)+str(rule)
    with (target/(name+'.csv')).open('w') as fp:
        w=csv.writer(fp);w.writerow(['rule','placement',*fields])
        for r in raw:w.writerow([rule,mode,*r])
    v=np.array(ranks).transpose(1,2,0);mins=np.array(allmin).T
    with (target/(name+'-rank.csv')).open('w') as fp:
        w=csv.writer(fp);w.writerow(['start','scaled','placement','time','motor','wins','ties','median_loss_m','skin','tank_lug','booster_lug','stub','hash'])
        for i in [-1,8,12,20,28]:
            frac,ties=winner(mins if i<0 else v[:,i])
            print(name,i,round(ties*2000),int(frac.argmax()),round(max(frac)*2000),flush=True)
            for j in range(16):
                w.writerow([st,rule,mode,'min' if i<0 else round(i*.05,2),ids(j%2,j//2),round(frac[j]*2000),round(ties*2000),float(np.median(common[:,i]-v[:,i,j])) if i>=0 else '',*(np.bincount(sites[j][:,i],minlength=4) if i>=0 else ['']*4),tag])
if __name__=='__main__':
    for i in range(4):
        run(i//2,i%2,sys.argv[1])
