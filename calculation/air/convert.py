"""Validate hand readings of IA142. Fields in raw.txt are integers times 1e5."""
import csv,hashlib,statistics,pathlib
d=pathlib.Path(__file__).resolve().parent
digest=hashlib.sha256((d.parent/'source/parameters.json').read_bytes()).hexdigest()
rows=[]
for line in (d/'raw.txt').read_text().splitlines():
 if not line or line.startswith('#'): continue
 jets,ang,y,x,z,lp,op,run,*v=line.split()
 alpha,beta,alphab,betab=ang.split('/')
 on=jets in ('both','left')
 assert len(v)==(14 if on else 10),(line,len(v))
 v=['%.5f'%(int(a)/100000) for a in v]
 cn,clm,cy,cyn=v[:4]
 t=v[4:8] if on else ['']*4
 o=v[-6:]
 vals=[cn,clm,'',cy,cyn,'']
 check='matched run'
 if on:
  dif=[float(a)-float(b) for a,b in zip(t,v[:4])]
  r=dif[2]/dif[0];arm=dif[1]/dif[0]*1290.3
  check='total minus aero ratio %.4f, arm %.1f in'%(r,arm)
  if not (.32<r<.36 and 180<arm<205):print('check',run,check)
 for body,coeff,tot,page,note in [('L',vals,t,lp,check),('OET',o,['']*4,op,'matched SRB run and axial station')]:
  rows.append([body,jets,alpha,beta,alphab,betab,x,y,z,*coeff,*tot,page,run,note,digest])
with open(d/'ia142.csv','w') as f:
 w=csv.writer(f);w.writerow('body,jets,alpha,beta,alphab,betab,x,y,z,CN,CLM,CA,CY,CYN,CBL,CNT,CLMT,CYT,CYNT,page,run,check,hash'.split(','));w.writerows(rows)
print(len(rows))
# Repeatability of the measured thrust tare. Ratios cannot check the O/ET.
for idx,key in enumerate(('CN','CLM','CY','CYN')):
 ratios=[]
 for row in rows:
  if not row[15]:continue
  num=float(row[15+idx])-float(row[(9,10,12,13)[idx]])
  den=float(row[15])-float(row[9])
  assert num<0 and den<0
  ratios.append(num/den)
 print(key,len(ratios),min(ratios),statistics.median(ratios),max(ratios))
 if idx==1: print('arm in',statistics.median(ratios)*1290.3)
# The core sweep has a matched off and on measurement at each grid point.
for jets in ['off','both']:
 for x in ['0','100','200']:
  for y in ['0','50']:
   for z in ['0','50','100','200']:
    match=[r for r in rows if r[0]=='L' and r[1]==jets and r[2]=='0' and r[6:9]==[x,y,z]]
    assert len(match)==(2 if (x,y)==('0','0') and z in ('0','50') else 1)
assert len(rows)==262
assert len({(r[0],r[19],r[20],r[6]) for r in rows})==len(rows)
