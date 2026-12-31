"""Independent finite regressions and a coverage audit. No search or regeneration."""
from pathlib import Path
from collections import Counter
from fractions import Fraction as Q
import ast
import csv
import subprocess
import sys

if not __debug__:
    raise RuntimeError("assertions required")
root=Path(__file__).resolve().parent
B=Q('.04372729422144104836')


def rows(name):
    return list(csv.DictReader((root/name).read_text().splitlines()))


def test(label,name,*args):
    p=root/(name+'.py')
    out=subprocess.check_output([sys.executable,'-BS',str(p),*args],cwd=root)
    assert out==p.with_suffix('.log').read_bytes(),name
    print('PASS',label,name)


def cover():
    src=rows('../../e6-chain/ledger.csv')
    open_ids={int(r['id']) for r in src if r['chart']=='global' and r['status']=='OPEN'}
    assert len(src)==79 and len(open_ids)==52 and 66 in open_ids
    assert len([r for r in src if r['chart']=='focused' and r['status']=='OPEN'])==3
    assert min(Q(r['sigma'][1:-1].split(',')[0]) for r in src)==Q('1e-3704')>0
    old=rows('../round-3/remaining_boxes_v2.csv')
    table=rows('remaining_boxes_v3.csv')
    assert len(old)==710 and len(table)==499
    assert [r['id'] for r in table]==[r['id'] for r in old if r['status'] in ('OPEN','SPLIT')]
    assert Counter(r['status'] for r in table)==dict(EXCLUDED=57,INFEASIBLE=11,SPLIT=288,OPEN=143)
    active=set()
    for r in table:
        if r['status']=='EXCLUDED':
            assert Q(r['uniform_q_ub'])<B
        if r['status'] in ('OPEN','SPLIT'):
            active.add(int(r['id']))
            changed=False
            for l,u in [('s_lo','s_hi'),('h_lo','h_hi'),('sigma_strict_lo','sigma_weak_hi')]:
                x,y,z,t=[Q(r[key]) for key in (l,l+'_v3',u+'_v3',u)]
                assert x<=y<=z<=t
                changed |= x!=y or z!=t
            assert changed==(r['status']=='SPLIT')
            assert Q(r['sigma_strict_lo_v3'])>=Q('1e-3412')
    ids=[]
    for line in (root/'global_candidates.log').read_text().splitlines():
        if ' ids ' in line:
            ids.extend(ast.literal_eval(line.split(' ids ')[1]))
    assert len(ids)==len(set(ids))==13 and set(ids)<active and len(active-set(ids))==418
    for row in rows('CLOSURE_LEDGER.csv'):
        assert (root/row['record']).is_file()
        if row['status'] in ('CLOSED-ALL','CLOSED-LOCAL'):
            assert 0<Q(row['absolute_upper'])<B
        if row['status']=='CLOSED-GLOBAL':
            assert not row['absolute_upper']
    print('L39 E6 open global IDs',sorted(open_ids))
    print('L39 431 order boxes. Global-only removals',sorted(ids),'leave 418')
    assert rows('LIGHT_LEDGER.csv')==rows('TASK_LEDGER.csv')[-20:]
    assert (root/'J1_FRONTIER_ROUND4.md').exists()
    print('L40 reduction documented. Zero-defect lemma OPEN')


if __name__=='__main__':
    test('L21-26','light_checks/profile')
    test('L27-32','light_checks/pairs','--r3')
    test('L33-35','light_checks/clocks')
    test('L36-38','variation_verify')
    cover()
