"""Sensitivity only. The record does not print a numeric EAT fraction on the open figure."""
import csv,numpy as np,json,hashlib
from pathlib import Path
p=json.load(open('parameters.json'));tag=hashlib.sha256(Path('parameters.json').read_bytes()).hexdigest()
with open('../recovery/clock.csv','w') as fp:
    w=csv.writer(fp);w.writerow(['test','start_s','end_s','end_definition','integral_lbf_s','difference_pct','hash'])
    for name in ['hot','cold']:
        rec=p[name];t,f=np.array(rec['force']).T;x,z=np.array(rec['trace']).T
        a=rec['start'];b=a+rec['web']
        def integrate(lo,hi,label,target):
            q=np.r_[lo,t[(t>lo)&(t<hi)],hi]
            j=np.trapezoid(np.interp(q,t,f),q)
            w.writerow([name,lo,hi,label,j,100*(j/target-1),tag])
        integrate(0,2,'full scan',rec['impulse'])
        integrate(a,b,'web',rec['webImpulse'])
        for frac in [.05,.075,.08,.1,.125,.15]:
            h=frac*max(z)
            j=np.flatnonzero((x>b)&(z<h))[0]
            e=np.interp(h,z[[j,j-1]],x[[j,j-1]])
            integrate(a,e,'assumed '+str(frac)+' peak',rec['impulse'])
