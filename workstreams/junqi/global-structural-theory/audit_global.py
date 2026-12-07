"""Recheck mathematical witnesses for the LII leading constant using Python 3 and C++17."""
import json
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
R = 10**9
AREA = 10**12
HALF = F(1, 2)


def floor(x):
    return x.numerator // x.denominator


def ceil(x):
    return -floor(-x)


def root_interval(x):
    """Endpoints at precision R, with a strict outer upper endpoint."""
    assert x >= 0
    k = isqrt(floor(x * R**2))
    assert k*k <= x*R**2 < (k+1)**2
    return F(k, R), F(k+1, R)


def repair_grid(missing, p, two_sided):
    # The radicand on [0,Z] is at most its value at each cell's left.
    if two_sided:
        root, _ = root_interval(p*p - 4*missing)
        zmax = p-root
        assert zmax <= p
    else:
        zmax = 2*missing/p
    best = 0
    for j in range(200):
        left, right = zmax*j/200, zmax*(j+1)/200
        rad = missing - p*left/2
        if two_sided:
            rad += left*left/4
        _, upper = root_interval(max(F(0), rad))
        best = max(best, ceil(R*(right*upper + right*right/4)))
    return F(best, R)


def repair(d):
    _, upper = root_interval(d)
    initial = []
    for j in range(32):
        left, right = upper*j/32, upper*(j+1)/32
        p = max(HALF-right, HALF-2*d)
        initial.append(repair_grid(2*max(0,d-left*left),p,False))
    internal = min(d,max(initial))
    for _ in range(8):
        e = d+internal
        _, hi = root_interval(e)
        assert 4*e <= (HALF-hi)/2 and 16*e <= 1
        internal = min(internal,repair_grid(e,HALF,True))
    return internal


def time(u):
    return (u**4-u**2+2*u)/(2*(1+u*u)**2)


def envelope(u):
    return u/(1+u*u)**2


def early(d):
    value = F(0)
    for j in range(300):
        u = 1+F(j,10000)
        v = u+F(1,10000)
        value += (time(v)-time(u))*max(F(0),envelope(v)-F(1,4)+d)
    return F(floor(AREA*value),AREA)


def run_queries(exe, data):
    inp = ''.join(' '.join(map(str,r))+'\n' for r in data)
    out = subprocess.run([exe],input=inp,text=True,capture_output=True,check=True)
    lines = out.stdout.splitlines()
    assert len(lines) == len(data)
    counts = []
    for row, line in zip(data,lines):
        ok, boxes = map(int,line.split())
        if ok != 1:
            raise RuntimeError(f'incomplete box proof {row} after {boxes} boxes')
        counts.append(boxes)
    return sum(counts)


def make_query(d, internal, u, live):
    _, radius = root_interval(d+internal)
    return (floor(time(u)*R),floor((live-internal)*R),
            ceil((d+internal)*R),ceil((HALF+radius)*R))


def main():
    records = json.loads((HERE/'audit_global_bins.json').read_text())
    queries = []
    previous = F(0)
    losses = []
    for record in records:
        d = F(record['deficit'])
        assert previous < d
        internal = repair(d)
        assert internal == F(record['repair_upper'])
        late = F(0)
        end = 2200
        for j, gap, _canonical_count in record['bins']:
            assert end <= j and j+20 <= 3300
            end = j+20
            u, v = F(j,1000), F(end,1000)
            g = F(gap)
            assert g > 0
            queries.append(make_query(d,internal,u,envelope(v)-g))
            late += (time(v)-time(u))*g
        late_num = floor(AREA*late)
        assert late_num == record['canonical_area_floor']
        loss = F(late_num,AREA)+previous**2/2+early(previous)
        print(f'd <= {d}: I <= {internal}, bins {len(record["bins"])}, '
              f'late numerator {late_num}, total loss >= {loss}')
        losses.append(loss)
        previous = d
    losses.append(previous**2/2+early(previous))
    proved_loss = min(losses)
    assert proved_loss == F(2118657,125000000000)
    with tempfile.TemporaryDirectory() as temp:
        exe = Path(temp)/'boxes'
        subprocess.run(['g++','-std=c++17','-O3','-fsanitize=undefined',
                        '-fno-sanitize-recover=undefined',HERE/'audit_global_boxes.cpp',
                        '-o',exe],check=True)
        count = run_queries(exe,queries)
    print(f'{len(queries)} independently certified bins, {count} visited support boxes')
    print(f'tail loss >= {losses[-1]}, minimum {proved_loss}')


if __name__ == '__main__':
    main()
