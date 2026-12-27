import csv,hashlib,json,os
from pathlib import Path
os.chdir(Path(__file__).resolve().parent.parent)
def sha(name):return hashlib.sha256(Path(name).read_bytes()).hexdigest()
tag=sha('source/parameters.json')
for file in ['map','patterns','air-test/cases0','air-test/cases1','air-test/three','air-test/nose','sensitivity','residuals','bands','data/ia111','data/ia142']:
    rows=list(csv.DictReader(open(file+'.csv')))
    assert set(row['hash'] for row in rows)=={tag}
    if file=='patterns' or 'cases' in file:
        for start in '01' if file=='patterns' else file[-1]:
            for side in 'LR':
                subrows=[r for r in rows if r['start']==start and r['side']==side]
                assert sorted(int(r['mask']) for r in subrows)==list(range(256))
    if file=='map':assert len(rows)==64 and all(float(r['tie_share'])==1 for r in rows)
    if file=='air-test/three':assert len(rows)==32 and all(int(r['contact_count'])==0 for r in rows)
    if file=='air-test/nose':
        assert len(rows)==16
        assert [int(r['contact_count']) for r in rows if r['mask']=='15']==[0,1,0,2,0,0,5,0]
assert Path('index.html').stat().st_size<=7*1024*1024
assert tag in Path('index.html').read_text()
for f in sorted(Path('forecasts').glob('K*.csv')):
    if Path('prediction-hash.md').exists():assert sha(f) in Path('prediction-hash.md').read_text()
root=Path('stations/planes')
planes=sha(root/'source/parameters.json')
assert planes in Path('index.html').read_text()
def branch(name):
    result=list(csv.DictReader((root/(name+'.csv')).open()))
    assert set(r['hash'] for r in result)=={planes}
    return result
a=branch('map')
assert len(set((r['motor'],r['event'],r['start']) for r in a))==64
assert all(float(r['tie_share'])==1 and float(r['unique_worst_share'])==0 and r['draws']=='2000' and int(r['contact_count'])==0 and float(r['min_m_500'])==.0254 for r in a)
for name in ['patterns','air-test/cases0','air-test/cases1']:
    draws=branch(name)
    for start in '01' if name=='patterns' else name[-1]:
        for side in 'LR':
            sub=[r for r in draws if r['start']==start and r['side']==side]
            assert sorted(int(r['mask']) for r in sub)==list(range(256))
            if name=='patterns':
                assert all(len(json.loads(r['path_mm_mrad']))==29 and r['draws']=='200' and int(r['contact_count'])==0 for r in sub)
            else:assert min(int(r['silent_count']) for r in draws if int(r['contact_count']))==4
assert [int(r['contact_count']) for r in branch('air-test/nose') if r['mask']=='15']==[3,4,5,32,13,0,146,0]
triple=branch('air-test/three')
assert len(triple)==32 and all(r['contact_count']=='0' and r['draws']=='5000' for r in triple)
groups={}
for row in branch('air-test/instant'):
    groups.setdefault((row['start'],row['air'],float(row['time_s'])),[]).append(row)
assert len(groups)==116
for key,group in groups.items():
    assert len(set(r['motor'] for r in group))==16
    assert abs(sum(float(r['unique']) for r in group)+float(group[0]['ties'])-1)<1e-7
    if key[-1]==1:
        r=max(group,key=lambda x:float(x['unique']))
        assert r['motor']=='LT4' and round(float(r['unique'])*2000)==[[1837,1790],[1413,1439]][int(key[0])][int(key[1]=='scaled')]
for end in '01':
    timing=branch('family'+end)
    counts=branch('contacts'+end)
    assert len(timing)==1856 and len(counts)==8
    assert all(r['base']==tag and r['aft']==end and r['draws']=='5000' for r in counts)
    assert all(r['base']==tag and r['aft']==end and r['draws']=='2000' for r in timing)
    for start in '01':
        for scaled in '01':
            for k in range(29):
                group=[r for r in timing if r['start']==start and r['scaled']==scaled and float(r['time_s'])==k/20]
                assert len({r['motor'] for r in group})==16 and sum(int(r['unique']) for r in group)+int(group[0]['ties'])==2000
                if k==20:assert max(group,key=lambda r:int(r['unique']))['motor']=='LT4'
patch=branch('patch')
assert len(patch)==64
for r in patch:
    assert 0<=int(r['guaranteed_unique'])<=int(r['nominal_unique'])<=int(r['possible_upper'])<=2000
    if r['required_surface']=='sphere':
        candidates=groups[r['start'],['fixed','scaled'][int(r['scaled'])],float(r['time_s'])]
        assert int(r['nominal_unique'])==round(max(float(a['unique']) for a in candidates)*2000)
print(planes,'both starts and placements checked')
paths=['index.html','film.mp4','film.webm','film.png','start.png','whole-light.png','ghost.png','source/parameters.json','open/K1-inputs.csv']
for pattern in ['source/inputs/**/*','source/LICENSE','review/shape17/check.py','review/shape17/results.json','stations/*.csv','stations/planes/*.csv','stations/planes/air-test/*.csv','stations/planes/source/parameters.json','stations/planes/path-checks.json','source/*.cpp','source/*.js','source/*.py','source/*.sh','source/*.cjs','source/page.html','*.npz','*.csv','air-test/*.csv','gas/*.csv','gas/*.npz','gas/*.json','air/arm.*','level/*.json','level/*.csv','conservation/*.json','conservation/*.py','conservation/*.h','review/balance/*.json','review/balance/check.py','recovery/*.csv','recovery/*.json','forecast*/*.csv','forecasts/locked/*','data/*.csv','fit*.json','planted.json','summary.json','heat.json','path-checks.json','checks.json','records.json','ports.json']:
    paths.extend(str(p) for p in Path('.').glob(pattern))
Path('manifest.sha256').write_text(''.join(sha(p)+'  '+p+'\n' for p in sorted(set(paths)) if Path(p).is_file()))
print(tag,'tables complete')
