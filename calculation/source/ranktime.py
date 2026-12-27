"""A secondary question: who leaves least clearance exactly now? All eight gaps, paired."""
from airlimit import *
def run():
    tic=time.process_time()
    solve(design(0,1),sub=4)
    print('CPU sample',time.process_time()-tic,flush=True)
    uiout={'hash':tag,'states':[]}
    with (out/'instant.csv').open('w') as fp:
        w=csv.writer(fp);w.writerow(['start','air','time_s','motor','draws','unique','nose_unique','tail_unique','ties','loss_m_025','loss_m_500','loss_m_975','gap_m_025','gap_m_500','gap_m_975','hash'])
        for st in (0,1):
            d=design(st,2001)[1:]
            hy,hg=solve(d,sub=4)
            h=hy[:,:,:,7:11].min((2,3))
            table={}
            for scale in (0,1):
                a=airs[st].copy()
                a[2,:,6:]*=1-scale/16
                other=solve(d,a,sub=4)[0][:,:,:,7:11].min(3)
                a[:2,:,6:]*=1-scale/8
                m=np.zeros((2000,29,16))
                for j in range(8):
                    c=d.copy();c[:,1]=(1<<j)*257
                    y,g=solve(c,a,sub=4)
                    for side in range(2):
                        m[:,:,j+side*8]=np.minimum(y[:,:,side,7:11].min(2),other[:,:,1-side])
                    # Check the batch trick against the true one-sided calculation.
                    if j==0:
                        z=c[:30].copy();z[:,1]=1;b=a.copy();b[1]=airs[st][1]
                        full=solve(z,b,sub=4)[0][:,:,:,7:11].min((2,3))
                        assert np.max(abs(full-m[:30,:,0]))<1e-9
                key=['fixed','scaled'][scale];table[key]=[]
                for k in range(29):
                    v=m[:,k];wins,ties=winner(v)
                    fore=sum(wins[j] for j in range(16) if j%8<4);aft=sum(wins)-fore
                    assert abs(ties+fore+aft-1)<1e-9
                    j=int(np.argmax(wins));top=ids(j//8,j%8) if wins[j] else 'Tie'
                    table[key].append([top,*[int(round(x*2000)) for x in (wins[j],fore,aft,ties)]])
                    if k in [0,8,20,28]:print(st,key,k*.05,table[key][-1],flush=True)
                    for j in range(16):
                        w.writerow([st,key,round(k*.05,2),ids(j//8,j%8),2000,wins[j],fore,aft,ties,*quant(h[:,k]-v[:,j]),*quant(v[:,j]),tag])
                fp.flush()
            uiout['states'].append(table)
    Path('instant.json').write_text(json.dumps(uiout,separators=(',',':')))
if __name__=='__main__':run()
