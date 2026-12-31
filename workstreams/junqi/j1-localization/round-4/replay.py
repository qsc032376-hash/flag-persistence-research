"""Replay all Round IV receipts without writing or optimizing any inputs."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import csv
import hashlib
import re
import subprocess
import sys

if not __debug__:
    raise RuntimeError('assertions required')
root=Path(__file__).resolve().parent
scripts=['five_class_certificate','focus2_coverage','global_round4','global_candidates','light_replay']


def verify(name):
    p=root/(name+'.py')
    out=subprocess.check_output([sys.executable,'-BS',str(p)],cwd=root)
    if out!=p.with_suffix('.log').read_bytes():
        raise ValueError('transcript mismatch '+name)
    return 'PASS '+name+' '+hashlib.sha256(out).hexdigest()


def inventory():
    records=list(csv.DictReader((root/'TASK_LEDGER.csv').read_text().splitlines()))
    assert len(records)==33 and sum(int(r['budget_minutes']) for r in records)==770
    assert {r['task'] for r in records}=={
        'JQ-'+k+str(i) for k,l,u in [('H',21,23),('M',11,20),('L',21,40)] for i in range(l,u+1)}
    for r in records:
        assert r['status'] in ('CLOSED-ALL CLOSED-GLOBAL CLOSED-LOCAL PROVED CERTIFIED '
                               'PARTIAL COUNTEREXAMPLE BLOCKED OPEN').split()
        assert r['scope'] and (root/r['record']).is_file() and (root/r['check']).is_file()
    for md in root.glob('*.md'):
        for link in re.findall(r'\]\(([^)]+)\)',md.read_text()):
            if not link.startswith('https://'):
                assert (root/link.split('#')[0]).exists(), (md.name,link)
    print('PASS 33 assignments and local proof links')
    print('Five classes excluded. Three Focus rows, global 66 and J1 OPEN.')


if __name__=='__main__':
    # Log ordering is deterministic. The longest comparison uses three processes.
    with ThreadPoolExecutor(2) as pool:
        for result in pool.map(verify,scripts):
            print(result,flush=True)
    inventory()
