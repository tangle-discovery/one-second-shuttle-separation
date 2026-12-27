"""Prepare the second application of the same solver to the documented interface planes."""
from pathlib import Path
import json,hashlib,shutil
base=Path(__file__).resolve().parent
root=base.parent/'stations'/'planes'
raw=(base/'parameters.json').read_bytes()
p=json.loads(raw)
p['flight'].update(forward=442.675,aft=1515,skinStart=395)
new=(json.dumps(p,indent=1)+'\n').encode()
oldhash=hashlib.sha256(raw).hexdigest()
tag=hashlib.sha256(new).hexdigest()
for d in ['data','source','air-test','recalculated']:(root/d).mkdir(parents=True,exist_ok=True)
(root/'source/parameters.json').write_bytes(new)
for f in ['motion.cpp','path.py','maps.py','airlimit.py','aircheck.py','three.py','four.py','replay.py','ranktime.py','gapband.py','sensitivity.py','patch.py','families.py','familyread.py']:
    shutil.copyfile(base/f,root/'source'/f)
for f in ['ia111.csv','ia142.csv']:
    (root/'data'/f).write_bytes((base.parent/'data'/f).read_bytes().replace(oldhash.encode(),tag.encode()))
print('baseline',oldhash,'interface alternative',tag)
