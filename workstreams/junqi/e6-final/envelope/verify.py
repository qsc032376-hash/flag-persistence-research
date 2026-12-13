"""Verification only. The full binary transcript, including splits, is supplied."""
from fractions import Fraction as Q
from pathlib import Path
from math import isqrt
from hashlib import sha256
from tempfile import TemporaryDirectory
from subprocess import run
import gzip
import json
import runpy

if not __debug__:
    raise RuntimeError("enable assertions")

HERE = Path(__file__).resolve().parent
R = 10**9
M = 10**6
A = 10**18


def T(u):
    return (u**4-u*u+2*u)/(2*(1+u*u)**2)


def E(u):
    return u/(1+u*u)**2


def primitive(u):
    return (3*u**7+11*u**5-43*u**3+48*u*u-3*u)/(96*(1+u*u)**4)


def atan(x, n):
    assert 0 <= x < 1
    return sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(n))


def pi_upper():
    p = 16*atan(Q(1, 5), 21)-4*atan(Q(1, 239), 8)
    assert p < Q("3.141592653589794")
    return p


def floor18(x):
    return x*A//1


def ceil18(x):
    return -floor18(-x)


def loss(u, v, cap):
    assert 1 <= u <= v and 0 <= cap <= Q(1, 4)
    lower = primitive(v)-primitive(u)+atan((v-u)/(1+u*v), 8)/32-cap*(T(v)-T(u))
    return max(0, floor18(lower))


def density(h, u):
    # Cap h from time h to T(u), then use the static curve. Any rational u>=1 works.
    assert 0 <= h <= Q(1, 4) and 1 <= u <= 2
    return ceil18(h*T(u)-h*h/2-primitive(u)+(pi_upper()/4-atan((u-1)/(u+1), 20))/32)


def query(d, i, u, cap):
    e = (d+i)*R
    assert e.denominator == 1 and u >= 2
    return (int(R*T(u)), int(R*(cap-i)), int(e), R//2+isqrt(int(e)*R)+1)


def replay():
    repair = runpy.run_path(str(HERE.parent/'repair'/'verify.py'), run_name="__main__")
    table = json.loads((HERE/'values.json').read_text())
    tape = gzip.decompress((HERE/'support.gz').read_bytes())
    pos = 0
    previous = Q(0)
    slabs = []
    assert len(table) == 8
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        exe = root/'check'
        run(['c++', '-std=c++17', '-O3', str(HERE/'replay.cpp'), '-o', str(exe)], check=True)
        for row, witness in zip(table, repair['ROWS']):
            assert (row['delta'], row['I']) == witness[:2]
            d, i = Q(row['delta'], M), Q(row['I'], M)
            assert previous < d
            lines, late, end = [], 0, Q(2)
            for k, gap, finish in row['caps']:
                u, v = Q(k, 1000), Q(finish, M)
                assert end <= u < v and gap > 0
                cap = E(u)-Q(gap, M)
                assert i < cap <= E(v)
                lines.append(" ".join(map(str, query(d, i, u, cap))))
                late += loss(u, v, cap)
                end = v
            n = row['length']
            chunk = tape[pos:pos+n]
            assert sha256(chunk).hexdigest() == row['sha256']
            requests = root/'queries'
            requests.write_text("\n".join(lines)+"\n")
            result = run([str(exe), str(requests)], input=chunk, stdout=-1, check=True)
            assert int(result.stdout) == len(chunk) == n
            pos += n
            slabs.append((previous, d, late, len(lines)))
            previous = d
    assert pos == len(tape)
    slabs.append((previous, Q(1, 4), 0, 0))
    totals = []
    base = ceil18(Q(1, 48)+pi_upper()/128)
    print('delta lower, upper, anchors, early debit, late debit, upper in 10^-18 units')
    for start, stop, late, n in slabs:
        u = 1+7*start/2
        assert u < 2
        early = floor18(start**2/2)+loss(Q(1), u, Q(1, 4)-start)
        totals.append(base-early-late)
        print(start, stop, n, early, late, totals[-1])
    print('Transcript nodes', pos, 'anchors', sum(r[-1] for r in slabs))
    print('Uniform upper', max(totals), '/', A)
    return max(totals)


if __name__ == "__main__":
    replay()
