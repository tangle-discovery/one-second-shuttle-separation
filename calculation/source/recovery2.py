from recovery import *
def fresh(arg):
    r=plant(arg)
    r[2]='calibration' if arg[1]<498 else 'evaluation'
    return r
if __name__=='__main__':
    old=list(csv.reader(open(out/'coverage.csv')))
    t=time.process_time()
    fresh((0,299))
    print('one CPU',time.process_time()-t,flush=True)
    with Pool(2) as pool:res=pool.map(fresh,[(a,i) for a in [0,1] for i in range(299,598)],chunksize=5)
    record=[]
    for k in [0,1]:
        train=np.array([r[7:18] for r in old[1:] if int(r[0])==k],float)
        scale=np.sqrt((train**2).mean(axis=0))
        v=np.array([r[7:18] for r in res if r[0]==k])
        norm=np.max(abs(v)/scale,axis=1)
        cutoff=sorted(norm[:199])[189]
        q=scale*cutoff
        rec=json.load(open('../planted.json'))
        olderr=abs(np.array(rec['planted'])-np.array(rec['x']))/width
        truth=[]
        for i in range(498,598):
            rng=np.random.default_rng(np.random.SeedSequence([14357771,k,i]))
            while True:
                diff=rng.uniform(-1,1,11)
                x=start+diff*width
                if x[1]+x[3]<=(x[0]+x[3])*np.sin(np.pi/p['slots']):break
            truth.append(diff)
        result=dict(hash=tag,aft=k,heldout=100,covered=int((norm[199:]<=cutoff).sum()),threshold=cutoff,scale=scale.tolist(),relativeWidth=q.tolist(),medianAbsError=np.median(abs(v[199:]),axis=0).tolist(),medianCentreError=np.median(abs(np.array(truth)),axis=0).tolist(),oldPlantInside=bool(np.all(olderr<=q)) if k else None)
        record.append(result);print(result,flush=True)
    json.dump(record,open(out/'weighted.json','w'),indent=2)
    with (out/'weighted.csv').open('w') as f0:
        w=csv.writer(f0);w.writerow(old[0]);w.writerows(res)
