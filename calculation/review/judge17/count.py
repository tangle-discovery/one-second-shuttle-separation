import csv,hashlib,collections,pathlib
p=pathlib.Path("stations/planes")
h=hashlib.sha256((p/'source/parameters.json').read_bytes()).hexdigest()
print(h)
def read(file):
 rows=list(csv.DictReader(open(p/(file+'.csv'))))
 assert all(r['hash']==h for r in rows)
 print(file,len(rows))
 return rows
M=read('map')
print(len(set((x['start'],x['motor'],x['event']) for x in M)),set((x['central_min_s'],x['min_m_025'],x['min_m_975'])for x in M))
P=read('patterns')
print(len(set((x['start'],x['side'],x['mask']) for x in P)),sum(int(x['contact_count']) for x in P))
for filename in ['cases0','cases1','three','nose']:
 r=read('air-test/'+filename)
 print('among triples or fewer',sum(int(x['contact_count']) for x in r if int(x['silent_count'])<4))
 for x in r:
  if x['mask']=='15':print(x.get('rule','scaled'),x['start'],x['side'],x['draws'],x['contact_count'])
I=read('air-test/instant')
for t in [0,0.4,0.6,1,1.4]:
 for start in ['0','1']:
  for kind in ['fixed','scaled']:
   if t!=1 and (kind=='scaled' or start=='1'):continue
   R=[r for r in I if r['start']==start and r['air']==kind and abs(float(r['time_s'])-t)<1e-8]
   print(t,start,kind,sorted(((round(float(x['unique'])*2000),x['motor']) for x in R),reverse=True)[:4],round(2000*float(R[0]['ties'])),[round(float(x['loss_m_'+q])*100,1) for x in R if x['motor']=='LT4' for q in ['025','500','975']])
