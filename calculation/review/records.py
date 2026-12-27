import hashlib,json
h=hashlib.sha256(open('source/parameters.json','rb').read()).hexdigest()
rows=[]
for i,gate in enumerate(['Shape and mass','Tunnel and mechanics','Paired map','Blind tests','Erosion','Thermal grid, thrust line, plume and door','Independent computation','Evidence attached to geometry','Clean reproduction','Solids and travel','Performance','Visitors'],1):
 r=dict(gate=i,name=gate,hash=h,value='not on file',error='not on file',command='not on file',maker='lead agent',checker='not on file',passed=False)
 if i==2:r.update(value='Six reference problems checked separately in checks.json. Flight checks open.',command='cd source && python checks.py')
 if i==8:r.update(value='Pressure rebuilt from handbook points. Provisional geometry.',command='cd source && node build.cjs')
 if i==12:r.update(value='Automated touch test only. No visitor count.',command='node review/verify.cjs')
 rows.append(r)
json.dump(rows,open('records.json','w'),indent=2)
