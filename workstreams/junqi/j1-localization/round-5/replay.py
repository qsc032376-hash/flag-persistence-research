"""Read-only Round V replay. Requires Python >=3.10 with assertions enabled."""
import csv
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction as Q
import hashlib
from itertools import product
from pathlib import Path
import re
import subprocess
import sys

if not __debug__:
    raise RuntimeError("assertions required")

root = Path(__file__).resolve().parent
cert = root/'certificates'
scripts = ['extreme5','focused5','tails5','row5_all','global5','attachment5','deletion5','verify_row5']


def records(path):
    with path.open(newline='') as f:
        return list(csv.DictReader(f))


def inventory():
    ledger = records(root/'TASK_LEDGER.csv')
    assert len(ledger)==15 and sum(int(x['budget']) for x in ledger)==350
    assert {x['id'] for x in ledger}=={'H'+str(i) for i in range(24,29)}|{'M'+str(i) for i in range(21,31)}
    for x in ledger:
        assert (root/x['proof']).is_file() and x['scope']
        assert x['status'] in 'CLOSED-ALL CLOSED-GLOBAL CLOSED-LOCAL CLOSED-ROW PARTIAL OPEN COUNTEREXAMPLE PROVED CERTIFIED'.split()
    for file in root.glob('*.md'):
        for dest in re.findall(r'\]\(([^)]+)\)',file.read_text()):
            if not dest.startswith('https://'):
                assert (root/dest.split('#')[0]).is_file(), (file.name,dest)
    rows = records(root/'focus2_remaining.csv')
    assert len(rows)==8 and all(r['status']=='OPEN' for r in rows)
    assert {r['id'] for r in rows}=={''.join(x) for x in product('LH','01','SL')}
    assert all(Q(r['all_order_upper'])==Q('.044925594230780495') for r in rows)
    print('PASS 15 records, local links and 8 residual signatures')


def coverage():
    old = {int(x['id']):x for x in records(root/'../../e6-chain/ledger.csv')
           if x['chart']=='global' and x['status']=='OPEN'}
    rows=records(cert/'e6_round5.csv')
    assert len(rows)==len(old)==52 and {int(r['global_id']) for r in rows}==set(old)
    exc={4,5,7,8,10,11,13,14,16,17,18,19,23}
    for r in rows:
        i=int(r['global_id'])
        for k in ('indices','x','y','h','sigma','D'):
            assert r[k]==old[i][k]
        assert r['arbitrary_suffix']==('CLOSED-ALL' if i==5 else 'OPEN')
        assert r['global_maximizer']==('EXCLUDED' if i in exc else 'OPEN')
        assert Q(r['bound'])==Q('.043726918193' if i==5 else old[i]['total_upper'])
        assert (root/r['source']).is_file()
    leaves=records(cert/'row5_leaves.csv')
    prices=[Q(r['score_upper']) for r in leaves if r['reason']=='price']
    assert (len(leaves),len(prices))==(1161,1060)
    assert max(prices)<=Q('.043726918193')<Q('.04372729422144104836')
    assert all(r['window_extra']==r['rounding_extra']=='0' for r in leaves)
    print('PASS E6 all-order remaining 51, maximizer remaining 39, ID 5 leaf ceilings')
    boxes=records(root/'remaining_boxes_v4.csv')
    assert len(boxes)==len({r['id'] for r in boxes})==431
    for col,remain in [('all',416),('global',403)]:
        assert sum(r['status_'+col] in ('OPEN','SPLIT') for r in boxes)==remain
    print('PASS outer boxes all-order remaining 416, maximizer remaining 403')


def verify(name):
    cmd=[sys.executable,'-BS',name+'.py']
    output=subprocess.check_output(cmd,cwd=root)
    if output!=(cert/(name+'.log')).read_bytes():
        raise RuntimeError('transcript mismatch '+name)
    return 'PASS '+name+' '+hashlib.sha256(output).hexdigest()


if __name__=='__main__':
    with ThreadPoolExecutor(2) as pool:
        for result in pool.map(verify,scripts):
            print(result,flush=True)
    coverage()
    inventory()
    print('Arithmetic and ledger checks only. J1 and all three Focus rows remain open.')
