import numpy as np, csv, json, hashlib
from pathlib import Path
p=json.load(open('parameters.json'))
tag=hashlib.sha256(Path('parameters.json').read_bytes()).hexdigest()
out=Path('../recalculated')
out.mkdir(exist_ok=True)
summ=json.load(open('../heat.json'))
assert summ['hash']==tag
code=hashlib.sha256(b''.join(Path(n).read_bytes() for n in ['front.cpp','fit.py','ensemble.py','heat.py','forecast.py'])).hexdigest()
with open(out/'K1.csv','w') as f:
 w=csv.writer(f)
 w.writerow(['serial','group_F','quantity','estimate','low','high','line','parameters','code'])
 for rec in csv.DictReader(open('../open/K1-inputs.csv')):
  temp=float(rec['nominal_group_degF'])
  h=p['hot'];c=p['cold'];u=(temp-c['F'])/(h['F']-c['F'])
  for key,margin in [('web',.04),('webImpulse',.03),('impulse',.025),('endP',.05),('mean',.045),('peak',.05)]:
   line=c[key]+u*(h[key]-c[key])
   if key in ['impulse','webImpulse']:
    guess=float(rec['group_mean_propellant_lb'])*(c[key]/c['fuel'])**(1-u)*(h[key]/h['fuel'])**u
   else:guess=c[key]**(1-u)*h[key]**u
   w.writerow([rec['motor_serial'],temp,key,guess,guess*(1-margin),guess*(1+margin),line,tag,code])
with open(out/'K3.csv','w') as f:
 w=csv.writer(f);w.writerow(['test','s','point','estimate','low','high','parameters','code'])
 for key in ['hot','cold']:
  for t in [p[key]['start']+p[key]['web'],.781 if key=='hot' else .937,2]:
   for name,col in [('bore_K',1),('free_hoop',4)]:
    def val(n):return np.interp(t,np.array(summ[key+n])[:,0],np.array(summ[key+n])[:,col])
    w.writerow([key,t,name,val('200'),val('h0.6'),val('h1.25'),tag,code])
with open(out/'K4.csv','w') as f:
 w=csv.writer(f);w.writerow(['selected','flux_W_m2',*summ['columns'],'parameters','code'])
 for i,q in enumerate(p['heat']['laser']):
  for row in summ['laser'+str(i)][::10]:w.writerow([int(i==0),q,*row,tag,code])
