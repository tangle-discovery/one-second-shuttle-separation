"""Thrust component consistency using the powered minus aerodynamic columns."""
import csv,math,hashlib,json,statistics as stats
from pathlib import Path
tag=hashlib.sha256(Path('parameters.json').read_bytes()).hexdigest()
p=json.load(open('parameters.json'));f=p['flight']
s=math.sin(math.radians(20));c=math.cos(math.radians(20))
# z positive downward, +x toward nose. M_y = z F_x - x F_z.
fore=stats.mean(-r*c-t*s for r,t in f['noseOffsets'])
aft=stats.mean(-f['aftRadius']*math.cos(math.radians(a)) for a in f['aftAngles'])
x=f['ref']-stats.mean(p['stations'][:2]+[p['stations'][2]]*2)
read={row['quantity']:float(row['reading']) for row in csv.DictReader(open('../tunnel.csv'))}
N=read['normal_lbf']/(8*read['jet_lbf'])
Y=abs(read['side_lbf'])/(8*read['jet_lbf'])
rows=[]
for r in csv.DictReader(open('../data/ia142.csv')):
    if r['body']!='L' or r['jets']=='off':continue
    assert r['hash']==tag
    dn=float(r['CNT'])-float(r['CN'])
    arm=f['refLength']*(float(r['CLMT'])-float(r['CLM']))/dn
    ratio=(float(r['CYT'])-float(r['CY']))/dn
    axial=2*(arm-x)*N/(fore-aft)
    rows.append([r['page'],r['run'],r['x'],arm,ratio,N*ratio,axial,tag])
with open('../air/arm.csv','w') as out:
    w=csv.writer(out);w.writerow(['page','run','x','effective_arm_in','side_normal','side','abs_axial','hash']);w.writerows(rows)
def span(k):
    z=[r[k] for r in rows]
    return [min(z),stats.median(z),max(z)]
result=dict(hash=tag,n=len(rows),fore_z_in=fore,aft_z_in=aft,mean_x_in=x,normal=N,side_plot=Y,side_from_ratio=span(5),arm=span(3),abs_axial=span(6),axial_if_z_difference_changes_by_5in=[2*(span(3)[1]-x)*N/(fore-aft+e) for e in [5,-5]])
print(json.dumps(result,indent=2))
Path('../air/arm.json').write_text(json.dumps(result,indent=2)+'\n')
