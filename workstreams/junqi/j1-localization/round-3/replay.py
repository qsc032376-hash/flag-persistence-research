"""Offline checks, relative to this file. No writes or solver dependencies."""
import argparse
import csv
import hashlib
import re
import subprocess
import sys
from pathlib import Path

root=Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("enable assertions")

scripts=['attachment_verify','hole_rigidity','consistent_clocks','multi_projection',
         'global_replay','focus2_certificate','light_replay']


def verify(path,log,args=()):
    p=(root/path).resolve()
    data=subprocess.check_output([sys.executable,'-BS',p.name,*args],cwd=p.parent)
    if data!=p.with_name(log).read_bytes():
        raise RuntimeError('output mismatch for '+str(path))
    print('PASS',path,hashlib.sha256(data).hexdigest(),flush=True)


def inventory():
    with (root/'TASK_LEDGER.csv').open() as f:
        entries=list(csv.DictReader(f))
    assert len(entries)==25 and sum(int(r['budget_minutes']) for r in entries)==700
    assert {r['task'] for r in entries}=={
        f'JQ-{k}{i:02}' for k,l,u in [('L',11,20),('H',16,20),('M',1,10)] for i in range(l,u+1)}
    for r in entries:
        assert r['status'] in 'PROVED PARTIAL CERTIFIED BLOCKED UNRESOLVED COUNTEREXAMPLE'.split()
        assert r['scope'] and (root/r['record']).is_file() and (root/r['check']).is_file()
    for md in root.glob('*.md'):
        for link in re.findall(r'\]\(([^)]+)\)',md.read_text()):
            if not link.startswith('https://'):
                assert (root/link.split('#')[0]).exists(), (md.name,link)
    print('PASS 25 records, 700 budget minutes, local document links')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--parents',action='store_true')
    args=parser.parse_args()
    if args.parents:
        for d,script in [('refinement','replay'),('contacts','replay'),('continuation','replay'),
                         ('../e6-final','verify'),('../e6-chain','verify')]:
            verify('../'+d+'/'+script+'.py','replay.log')
        verify('../residual/replay.py','replay.log',['--variance','--high','--production'])
    for s in scripts:
        verify(s+'.py',s+'.log')
    inventory()
    print('Arithmetic and regressions only. Three Focus rows and J1 remain open.')


if __name__=='__main__':
    main()
