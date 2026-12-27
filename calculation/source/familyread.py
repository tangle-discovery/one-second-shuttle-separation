"""Encode the paired sensitivity check for Evidence, leaving the motion view unchanged."""
import json,csv,hashlib
from pathlib import Path
tag=hashlib.sha256(Path('parameters.json').read_bytes()).hexdigest()
data={'hash':tag,'rows':{},'contacts':{}}
def record(r,k,index):
    assert r['hash']==tag
    key=r['start']+k+r['motor']
    v=data['rows'].setdefault(key,[[],[],[]])[index]
    assert len(v)==round(20*float(r['time_s']))
    n=round(float(r['unique'])*(2000 if index==0 else 1))
    band=[r['loss_m_'+q] if index==0 else r['loss_'+q+'_m'] for q in ['025','500','975']]
    v.append([n,*[round(float(t)*1000) for t in band]])
for r in csv.DictReader(open('../air-test/instant.csv')):
    record(r,str(int(r['air']=='scaled')),0)
for j in range(2):
    for r in csv.DictReader(open('../family%d.csv'%j)):record(r,r['scaled'],j+1)
    for r in csv.DictReader(open('../contacts%d.csv'%j)):
        assert r['hash']==tag
        data['contacts'].setdefault(r['start']+r['scaled']+r['side'],[0,0,0])[j+1]=int(r['contacts'])
for r in csv.DictReader(open('../air-test/nose.csv')):
    if r['mask']=='15':data['contacts'][r['start']+str(int(r['rule']=='scaled'))+r['side']][0]=int(r['contact_count'])
assert len(data['rows'])==64 and all(len(x)==29 for a in data['rows'].values() for x in a)
assert len(data['contacts'])==8
Path('compare.json').write_text(json.dumps(data,separators=(',',':')))
