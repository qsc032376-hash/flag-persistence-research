"""H4 scalar comparisons and a binary annular example."""
from fractions import Fraction as F
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
import runpy

if not __debug__:
    raise RuntimeError('enable assertions')
base = Path(__file__).resolve().parents[1]/'residual/heavy'
old = runpy.run_path(str(base/'verify.py'))
r = F('.422')
e = F('.011')
c = 1-e
D = F('.00075')
k = F('.028')
assert e*(F('.5')-r-e/4)>D
assert D < (c*k)**2 and F('.5')+k-r < F('.107')
assert D/c**2 < F('.007')
assert 4*(F(1,12)-F('.04372729')) < F('.15843')
out = StringIO()
with redirect_stdout(out):
    price = old['chronological_prices']()
assert (base/'replay.log').read_text().startswith(out.getvalue())
assert max(price[j] for j in range(94,100))<1
print('maximum price on [.47,.50]', max(price[j] for j in range(94,100)))
M = D/c**2
W = F(1,4)+k*r/c+M*(1+r/c)
assert W<F(1,3) and 1-c**3*r*r>0
loss = F('.15843')-c**3*(F(1,3)-W+(r-e)**3/3)
headroom = F('.5')-r-e/4-loss
assert headroom>0
print('root charge slack',headroom)
A = F('.2116')*c**4
margin = F('.067415')**2*A*c*c/(A+c*c)-D
print('uniform loss',margin)
assert margin > F('.000012')
p,b=F('.49'),F('.51')
h=F('.24925')
z=p*b
hole=z-h
sig=h*hole/z
V=h-4*h*h-sig
s=hole+(p-F('.432584'))*(1-p+F('.432584'))
assert F('5e-9')<V and s*s/5<sig<F('.03875')
print('binary example h sigma V edit upper',h,sig,V,s)
