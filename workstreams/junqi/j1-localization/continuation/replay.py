"""Recompute the J1 continuation receipts offline, without a search service."""
from hashlib import sha256
from pathlib import Path
from subprocess import check_output
import sys

if not __debug__:
    raise RuntimeError("enable assertions")
root = Path(__file__).resolve().parent
jobs = """../residual/remaining witness void dense audit edges transport boundary
strata entry adapt pivots repair tiny pool outer mask pentagon caps four""".split()
for job in jobs:
    src = root / (job + '.py')
    saved = src.with_suffix('.log').read_bytes()
    observed = check_output([sys.executable, '-BS', src.name], cwd=src.parent)
    if observed != saved:
        raise SystemExit('receipt mismatch for '+job)
    print(job, sha256(observed).hexdigest(),flush=True)
print('PASS', len(jobs), 'local receipts. External J2 comparison separate.')
