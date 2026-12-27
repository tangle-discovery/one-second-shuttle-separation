"""Read-only data for the plot. Keep the manuscript's full precision CSV as the comparison."""
from pathlib import Path
import hashlib,csv,json
out={'hash':hashlib.sha256(Path('parameters.json').read_bytes()).hexdigest()}
rows=list(csv.DictReader(open('../residuals.csv')))
for aft in '01':
    for key in ('hot','cold'):
        group=[row for row in rows if row['test']==key and row['aft']==aft]
        assert all(row['hash']==out['hash'] for row in group)
        out[key+aft]=[[int(row['ms']),*[round(float(row[k])-float(row['read_psia']),2) for k in ['model_psia','low','high']]] for row in group]
json.dump(out,open('reading.json','w'),separators=(',',':'))
