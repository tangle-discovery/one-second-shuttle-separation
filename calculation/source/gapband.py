from pathlib import Path
import json,csv,hashlib
tag=hashlib.sha256(Path('parameters.json').read_bytes()).hexdigest()
states=[dict(fixed={},scaled={}) for _ in range(2)]
for r in csv.DictReader(open('../air-test/instant.csv')):
 assert r['hash']==tag
 v=states[int(r['start'])][r['air']].setdefault(r['motor'],[])
 assert abs(len(v)/20-float(r['time_s']))<1e-6
 v.append([round(float(r['loss_m_'+k])*1000) for k in ('025','500','975')])
assert all(len(s)==16 and all(len(v)==29 for v in s.values()) for st in states for s in st.values())
Path('gapband.json').write_text(json.dumps(dict(hash=tag,states=states),separators=(',',':')))
