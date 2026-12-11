"""Replay the global bridge with rational arithmetic and two independent box verifiers."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
PREV = HERE.parent / 'global-structural-theory'
sys.path.insert(0,str(PREV))
from audit_global import AREA, early, envelope, floor, make_query, repair, run_queries, time

STEP = 2000
ROUND = 10**17


def late_lower(caps):
    """The best cap seen at the left endpoint applies on the whole next subinterval."""
    cap = F(1)
    total = 0
    left = time(F(2))
    for i in range(2*STEP,3*STEP):
        if i%2==0:
            cap = min(cap,caps.get(i//2,cap))
        v = F(i+1,STEP)
        right = time(v)
        total += floor(ROUND*(right-left)*max(0,envelope(v)-cap))
        left = right
    return total*AREA//ROUND


def brackets_atan(x):
    n = 12
    lower = sum((-1)**j * x**(2*j+1)/(2*j+1) for j in range(n))
    return lower,lower+x**(2*n+1)/(2*n+1)


def analytic_checks():
    l5,u5 = brackets_atan(F(1,5))
    l239,u239 = brackets_atan(F(1,239))
    lower = F(1,48)+(16*l5-4*u239)/128
    upper = F(1,48)+(16*u5-4*l239)/128
    # For any d >= 111/2000, integrate the h-cap on the earlier interval.
    d=F(111,2000)
    loss=d*d/2
    for i in range(1000,1240):
        u,v=F(i,1000),F(i+1,1000)
        loss += (time(v)-time(u))*max(0,envelope(v)-F(1,4)+d)
    bound=upper-loss
    assert bound<F('.043724')
    print('d >= 111/2000: score below .043724; upper numerator on scale 1e12 =',
          -floor(-AREA*bound))
    # For d <= 10^-7 use the maximum-degree cut, its imbalance, and Theorem 1.
    d=F(1,10**7)
    assert F('.000317')**2>d and F('.0000044')**5>(2*d)**4
    assert F(1051,24576)+F('.000317')+d/2+10*F('.0000044') < F('.0432')
    assert F('.04318') > 4*(F(1,4)-F(111,2000))*F(111,2000)
    sig=F(1,200000)
    assert ((F('.0014')-3*sig/2)/10)**5 > (3*sig)**4
    return lower,upper


def build_exe(source,exe):
    subprocess.run(['g++','-std=c++17','-O3','-fsanitize=undefined',
                    '-fno-sanitize-recover=undefined',source,'-o',exe],check=True)


def canonical_replay(tmp,queries,cells):
    # Only increase the stopping budgets. Every successful exit and arithmetic
    # operation is untouched. Run positively certified queries without using discovery logs.
    original=(HERE.parents[2]/'lean'/'FlagPersistenceLean-LII'/'box.cpp').read_text()
    assert original.count('d>=30||cnt>250000')==1
    src=tmp/'extended_original.cpp'
    src.write_text(original.replace('d>=30||cnt>250000','d>=45||cnt>12000000'))
    exe=tmp/'original'
    build_exe(src,exe)
    assert len(cells)==len(queries) and set(cells)<= {64,128,256,512}
    total=0
    for resolution in sorted(set(cells)):
        batch=[q for q,k in zip(queries,cells) if k==resolution]
        raw=''.join(' '.join(map(str,q))+'\n' for q in batch)
        p=subprocess.run([exe,str(resolution)],input=raw,text=True,capture_output=True,check=True)
        lines=p.stdout.splitlines()
        assert len(lines)==len(batch)
        for q,line in zip(batch,lines):
            passed,boxes=map(int,line.split())
            if passed!=1:
                raise RuntimeError(f'Canonical replay incomplete at {q} after {boxes} boxes')
            total+=boxes
    return total


def main():
    lo,hi=analytic_checks()
    witness=json.loads((HERE/'global_bridge_caps.json').read_text())
    prev=F(0)
    queries=[]
    losses=[]
    for row in witness['slabs']:
        d=F(row['d'])
        assert prev<d<F(1,4)
        I=repair(d)
        caps={}
        for left,anchor,gap in row['caps']:
            assert 2000<=left<3000 and left<=anchor<=3300 and F(gap)>0 and left not in caps
            cap=envelope(F(anchor,1000))-F(gap)
            caps[left]=cap
            q=make_query(d,I,F(left,1000),cap)
            queries.append(q)
        late=late_lower(caps)
        before=floor(AREA*(prev*prev/2+early(prev)))
        losses.append(before+late)
        bracket = '[' if prev == 0 else '('
        print(f'{bracket}{prev},{d}]   {len(caps):3d} caps   late {late:8d}   loss {losses[-1]:8d}')
        prev=d
    losses.append(floor(AREA*(prev*prev/2+early(prev))))
    loss=min(losses)
    assert loss==witness['subtraction_numerator'] and loss>19676172
    with tempfile.TemporaryDirectory() as tmpname:
        tmp=Path(tmpname); exe=tmp/'independent'
        build_exe(PREV/'audit_global_boxes.cpp',exe)
        print(f'Independent geometry: {len(queries)} caps, {run_queries(exe,queries)} boxes',flush=True)
        second=canonical_replay(tmp,queries,witness['canonical_cut_cells'])
        print(f'Canonical geometry: {len(queries)} caps, {second} boxes',flush=True)
    print('Tail loss numerator',losses[-1],'; global subtraction',F(loss,AREA))
    lo-=F(loss,AREA); hi-=F(loss,AREA)
    places=10**16
    print('Upper-constant enclosure on scale 1e16:',floor(places*lo),-floor(-places*hi))


if __name__=='__main__':
    main()
