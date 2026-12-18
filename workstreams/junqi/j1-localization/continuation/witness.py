"""Independent L3. Sum unordered blocks and compute K on column vectors."""
from fractions import Fraction as F
from pathlib import Path
from itertools import combinations

if not __debug__:
    raise RuntimeError("enable assertions")
w = list(map(F, ('.21','.21','.58')))
W = [[0,0,F('.82')],[0,0,F('.86')],[F('.82'),F('.86'),0]]
idx = range(3)
def K(v):
    return [sum(W[i][j]*w[j]*v[j] for j in idx) for i in idx]
f = K([1]*3)
r = K(f)
h = sum(w[i]*w[j]*W[i][j] for i,j in combinations(idx,2))
Q = sum(w[i]*f[i]**2 for i in idx)
V = sum(w[i]*(f[i]-2*h)**2 for i in idx)
sigma = sum(w[i]*(h-r[i]) for i in idx)
assert Q == h-sigma and V+sigma==h-4*h*h
assert F('.1997')<h<F('.205') and F(1,80)<sigma<F(31,800)
assert V>F('5e-9') and h<F('.432584')*F('.567415')
assert sigma>(F('.704')-F('1.8')*(h-F('.1945')))*(F('.00344')-F('.079')*(h-F('.1945')))
old=(Path(__file__).resolve().parents[1]/'residual/remaining.log').read_text()
assert [h,sigma,V]==list(map(F,old.splitlines()[0].split()[-3:]))
print('f',*f,'Kf',*r)
print('h Q sigma V',h,Q,sigma,V)
print('PASS L3 scalar residual inputs, no score claim')
