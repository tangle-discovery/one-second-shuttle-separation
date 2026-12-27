"""Compare the results of a clean repeat with the retained evidence, without modification."""
from pathlib import Path
from hashlib import sha256
import sys
def digest(p):return sha256(p.read_bytes()).hexdigest()
root=Path(sys.argv[1])
for f in sys.argv[2:]:
    name=Path(f)
    if not (root/name).exists():print('Incomplete',name)
    else:
        a=digest(name)
        print('Matches' if a==digest(root/name) else 'Different',a,name)
