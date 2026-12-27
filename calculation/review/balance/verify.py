"""Verify public pages against the copies inspected for this note, with no retained downloads."""
from hashlib import sha256
from pathlib import Path
import subprocess

root = Path(__file__).resolve().parent
sources = {
    'overview.pdf': 'https://ibiblio.org/apollo/Shuttle/Reference/SRB%20Overview.pdf',
    'table.html': 'https://www.nasa.gov/wp-content/uploads/static/history/SP-4012/vol3/table1.38.htm',
}
for key in ('19740005466', '19770012208', '19850008599', '19850008608', '19960047493', '20120001534'):
    sources[key + '.pdf'] = f'https://ntrs.nasa.gov/api/citations/{key}/downloads/{key}.pdf'

fails = []
for line in (root/'sources.sha256').read_text().splitlines():
    expected, name = line.split()
    try:
        if name in ('../../ref/19780072070.pdf', '../../open/R15.pdf'):
            # The motor table stays local to the keeper's extract.
            data = (root/name).read_bytes()
        else:
            data = subprocess.check_output(['curl', '-fsSL', '--max-time', '30', sources[name]])
        ok = sha256(data).hexdigest() == expected
    except (OSError, subprocess.CalledProcessError, KeyError):
        ok = False
    print(name, 'verified' if ok else 'missing or changed', flush=True)
    if not ok:
        fails.append(name)
if fails:
    raise SystemExit(1)
