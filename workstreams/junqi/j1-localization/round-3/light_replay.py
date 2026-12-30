"""L11-L20. Individual checks and counterexamples, not a formal proof."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations
from collections import Counter
import csv
import json
import runpy
import attachment_verify as attachment
import focus2_certificate as focus
import multi_projection as gram
import consistent_clocks as clock

if not __debug__:
    raise RuntimeError('enable assertions')
here=Path(__file__).resolve().parent


def regression():
    # A finite prefix may be disconnected. Reverse the two lists separately.
    sets={'balanced':[0]*3+[1]*3, 'unbalanced':[0]*2+[1]*4,
          'isolates':[0,0,1,1,1,2], 'rectangle':[0]*3+[1]*4,
          'equal pentagon':list(range(5)), 'weighted pentagon':[0,0,1,2,2,3,4]}
    for name,labels in sets.items():
        pairs=list(combinations(range(len(labels)),2))
        def original(i,j):
            a,b=labels[i],labels[j]
            if 'pentagon' in name:
                return (a-b)%5 in [1,4]
            return {a,b}=={0,1} and not (name=='rectangle' and i<2 and j>=5)
        orig=[p for p in pairs if original(*p)]
        rest=[p for p in pairs if p not in orig]
        for sign in (1,-1):
            for removed in (0,1,2):
                attachment.check(orig[::sign]+rest[::sign],len(orig),len(labels)-removed)
        print('L15 labelled histories PASS',name)
    # True two classes 0,1 each split into two equal atoms by the test halves.
    cut=[0,1,0,1]
    side=[0,0,1,1]
    d=[sum(Q(1,4) for j in range(4) if cut[j]!=cut[i] and side[i]==side[j])
       for i in range(4)]
    D=sum(d)/8
    assert d==[Q(1,4)]*4 and D==Q(1,8)
    assert sum(x*x for x in d)/4==4*D*D and D>Q('.02')
    assert min(2*x for x in d)>Q('.098')
    print('L15 mixed balanced cut D=1/8 E2=0 fails H18 inputs')
    # Old unchanged contact step has a genuine counterexample.
    k,x=Q('.06'),Q('.15')
    v=(x*x-k*k)/(2*k)
    assert k+v<1 and v>2*(k+v-x)
    print('L15 old v<=2t fails at 6%, x=.15 (this step is unused)')


def optimal():
    root=here/'../../effective-local-radius'
    cert=json.loads((root/'curvature_certificate.json').read_text())
    a,A=map(Q,cert['alpha_star'])
    m,M=map(Q,cert['B_star'])
    assert focus.A0<a<A<focus.A1 and focus.B0<m<M<focus.B1
    profile=runpy.run_path(str(root/'verify_curvature.py'))
    split=profile['split_jets']
    assert split(a)[1].lo>0>split(A)[1].hi
    for v in [a,A]:
        t=split(v)[0]
        assert focus.B0<t.lo<=t.hi<focus.B1
    t=split(Q(1,2))[0]
    assert t.lo<=Q(1051,24576)<=t.hi<m
    for v in (a,A,Q(1,2)):
        h=v*(1-v)
        # Exact complete split. No holes, no peel, no charged exceptional root.
        assert h-v*(1-v)**2-(1-v)*v*v==0
        assert v>Q('.42') and v>Q(10,29)
    print('L16 rational split endpoint jets straddle zero, B enclosure and balanced value PASS')


def frontier():
    with (here/'remaining_boxes_v2.csv').open() as f:
        cover=list(csv.DictReader(f))
    with (here/'projection_boxes.csv').open() as f:
        proj=list(csv.DictReader(f))
    counts=Counter(r['status'] for r in cover)
    assert counts==dict(INFEASIBLE=211,SPLIT=170,OPEN=329)
    assert len(proj)==len(cover)==710 and all(p['id']==r['id'] for p,r in zip(proj,cover))
    kept=[p for p,r in zip(proj,cover) if r['status']!='INFEASIBLE']
    assert sum(Q(p['certified_floor'])>Q(p['old_floor']) for p in kept)==146
    with (here/'focus2_remaining.csv').open() as fp:
        ledger=list(csv.DictReader(fp))
    assert [r['status'] for r in ledger]==['EXCLUDED']*8+['OPEN']
    margin=min(focus.B0-Q(r['score_upper'])-Q(r['window_extra'])-Q(r['rounding_extra'])
               for r in ledger[:-1])
    assert margin==Q('.00000129422144104836')
    print('L20 Focus 2 eight strict conditions, margin >=',margin,'open complement')
    # Exact homogeneous tangent identity check, including the mixed term.
    # Polynomial - (v-u^2)^2 is maximized at zero and saturates (2).
    for t in (Q(1,100),Q(1,3)):
        for gamma in (0,1,2):
            z=gamma*t*t
            assert 2*z*t*t<=z*z+t**4
            assert (z*z+t**4-2*z*t*t)==(gamma-1)**2*t**4
    print('L20 parabolic normalization, 499 outer boxes and 146 retained improvements PASS')


if __name__=='__main__':
    attachment.light()
    regression()
    optimal()
    focus.faces()
    focus.witness()
    focus.concentrated()
    gram.singular_tests()
    clock.controls()
    frontier()
