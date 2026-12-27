from pathlib import Path
import csv
source=Path('stations/planes')
def table(name):
    with (source/name).open() as f:
        return list(csv.DictReader(f))
fixed=table('patterns.csv')
for i in '01':
    for side in 'LR':
        rows=[x for x in fixed if x['start']==i and x['side']==side]
        assert len(rows)==256 and {int(x['mask']) for x in rows}==set(range(256))
        print(i,side,len(rows),'patterns',sum(int(x['contact_count']) for x in rows),'contacts')
for i in '01':
    rows=table('family'+i+'.csv')
    assert len({(x['start'],x['scaled'],x['time_s'],x['motor']) for x in rows})==1856
    for s in '01':
        for a in '01':
            for t in ['0.0','0.4','0.6','1.0','1.4']:
                r=[x for x in rows if x['start']==s and x['scaled']==a and float(x['time_s'])==float(t)]
                assert len(r)==16 and sum(int(x['unique']) for x in r)+int(r[0]['ties'])==2000
                best=max(r,key=lambda x:int(x['unique']))
                print(i,s,a,t,best['motor'],best['unique'],'ties',best['ties'],'loss_m',best['loss_500_m'])
    contacts=table('contacts'+i+'.csv')
    assert len(contacts)==8
    for x in contacts:
        print(i,x['start'],x['scaled'],x['side'],x['mask'],x['contacts'],'of',x['draws'])
