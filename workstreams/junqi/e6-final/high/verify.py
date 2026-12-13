"""Exact replay of the fixed high-density inequalities."""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

assert __debug__
delta = Q('.00075')
internal = Q('.00003')
w = Q('.46')
assert (Q(1,2)-w)**2 > 2*delta
assert 4*(2*delta)/w < Q('.015')
assert w/2-Q('.015') == Q('.215')
assert 2*delta < Q('.04')**2 and (w/2-Q('.015'))**2 > 2*delta
assert 27*Q('.385')**2 > 4
sequence = [2*delta, Q('.000841'), Q('.000784'), delta+internal]
for d, target in zip(sequence, sequence[1:]):
    e = d/Q('.215')
    t = Q(isqrt(d*10**16//1)+1,10**8)
    assert d <= t*t and w-e-t > 0
    cost = Q('.385')*d*t/(w-e-t)+3*e**2/4
    assert delta+cost < target
    print('D at most',d,'implies i below',target-delta,'and D below',target)

S = 10**7
with TemporaryDirectory() as tmp:
    exe = Path(tmp)/'verify'
    run(['g++','-std=c++17','-Wall','-Wextra','-Werror','-O3',
         str(Path(__file__).resolve().with_name('verify.cpp')), '-o', str(exe)], check=True)
    report = run([str(exe)], check=True, capture_output=True, text=True).stdout
print('left right delta_plus_internal M directed_bound ceiling_in_1e-12_units')
largest = 0
for j, line in zip(range(28),report.splitlines(),strict=True):
    l, r, bound, m, phi = map(Q,line.split())
    l, r, m = l/S, r/S, m/S
    assert (l,r) == (Q(j,1000),Q(j+1,1000))
    assert bound == S*(delta+internal)
    z = Q(1,4)-l*l
    assert 0 < m < 1 and m*z >= delta+internal-l*l
    assert phi > 0
    q = z*z*(Q(1,2)+phi)+internal*(Q(1,4)+delta)+internal**2/2
    largest = max(largest,q)
    print(line,-(-q*10**12//1))
assert r*r > delta+internal
assert largest < Q('.043722') < Q('.0437272942')
print('Maximum upper',largest,'< .043722')
