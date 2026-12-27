"""Apply alternate mass properties without changing the historical prediction files."""
from airlimit import *
import path as flight
rows=json.load(open('../review/balance/checks.json'))
assert rows['parameter_sha256']==tag
def check(model,full=False):
    info=rows['illustrative'][model]
    mass=info['kg'];roll=info['I_roll_scaled_kg_m2'];pitch=info['I_pitch_scaled_kg_m2']
    cg=info['recovery_proxy_in']
    # The physical exterior stays fixed. Change only mass, inertias and centre.
    src=Path('motion.cpp').read_text().replace('rollInertia,I,I',f'{roll}.,I,I').replace('spent+unspent',f'{mass}+unspent')
    name=f'weight{model}.so'
    subprocess.run(('g++ -x c++ -std=c++17 -O3 -fno-math-errno -fopenmp -shared -fPIC - -o '+name).split(),input=src.encode(),check=True)
    flight.lib=ct.CDLL('./'+name)
    path=out/('balance%d%s.csv'%(model,'-all' if full else ''))
    def cases(st,n):
        d=design(st,n);d[:,4]=cg;d[:,5]=pitch
        return d
    tic=time.process_time();sim(cases(0,1));print('one case CPU',time.process_time()-tic,flush=True)
    with path.open('w') as fp:
        w=csv.writer(fp);w.writerow(['station_in','mass_kg','I_roll','I_pitch','rule',*fields,'unique','ties','nose_loss_m','skirt_loss_m','gap_0402_in','gap_1_in'])
        for st in range(2):
            for rule in ('fixed','scaled'):
                d=cases(st,5001)
                def run(mask,n):
                    return sim(d[:n+1],mask) if rule=='fixed' else compute(st,mask,d[:n+1])
                hy,hg=run(0,2000)
                solo=[];table=[]
                sweep=range(256) if full else [1<<j for j in range(8)]+[0,15,7,11,13,14]
                for m in sweep:
                    single=m.bit_count()==1
                    n=(2000 if single else (5000 if m in (15,7,11,13,14) and not full else 200))
                    y,g=run(m,n)
                    for l in range(2):
                        row=stats(st,m,l,y,g)
                        if single:solo.append(g[1:,0,l,:].min(1))
                        loss=hy[0,20,l]-y[0,20,l]
                        pair=np.minimum(y[0,:,l,7:11].min(1),hy[0,:,1-l,7:11].min(1))
                        vals=[loss[2],loss[5],(pair[8]*.96+pair[9]*.04)/.0254,pair[20]/.0254] if rule=='fixed' else ['']*4
                        table.append((row,vals,len(solo)-1 if single else None))
                        if row[5]:print(model,rule,row[:8],flush=True)
                wins,ties=winner(np.array(solo).T)
                for row,v,j in table:
                    w.writerow([cg,mass,roll,pitch,rule,*row,*([wins[j],ties] if j is not None else ['','']),*v])
                fp.flush();print('passed',model,st,rule,ties,'CPU',time.process_time()-tic,flush=True)
if __name__=='__main__':check(int(sys.argv[1]),'--all' in sys.argv)
