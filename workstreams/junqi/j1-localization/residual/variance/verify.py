"""Exact continuous variance bounds, after the static low-density exclusion."""
from fractions import Fraction as F
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from horizon import bound

if not __debug__:
    raise SystemExit("assertions required")

# Small density part of high/AUDIT.md. Integer Machin alternating bounds.
def atan(x, n):
    return sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(n))


pi_hi = F(355,113)
assert 16*atan(F(1,5),7)-4*atan(F(1,239),4) < pi_hi
h = F(".1945")
prev = F(1,4)
loss = (prev-h)**2/2
for j in range(1,501):
    x = 1+F(j,500)
    t = (x**4-x*x+2*x)/(2*(1+x*x)**2)
    assert prev<t
    loss += (t-prev)*max(0, x/(1+x*x)**2-h)
    prev = t
assert loss > F(".0016541") and F(1,48)+pi_hi/128-loss < F(".043723")
print("PASS small density static loss > .0016541")
h, V = F(".22"), F(".00008")**2/2
sigma = h-4*h*h-V
assert F("4e-11") < V < F("5e-9") and F(1,80)<sigma<F(".040875")
print("step example", h, V, sigma)

v, root, delta = F("5.01e-9"), F(".000071"), F(".00359")
e, m0, inc = F(".00039"), F(".389"), F(".0000031")
u, L, s = 1-e, F(".000134"), F(".00029")
assert root**2 > v and v/delta**2 < e and 2*delta > e/2
assert ((inc*u*u-e*e)/2)**2 > v*e and inc*u*u>e*e
assert delta+e+inc < F(".004")
assert root/u**2+e/(2*u) < 2*L
assert e+root/m0 < 2*u*s
ab = F(1,4)-s*s
assert 1-2*m0 == F(2664,12000)
assert (F(".004")+s)/(2*ab) < F(104,12000)


def restore(core):
    return u**4*core+(1-u**4)/12


pentagon = restore(bound()+L/2)
print("nonbipartite upper ceiling, 10^-12", -((-pentagon*10**12)//1), flush=True)
assert pentagon < F(".043723")

with TemporaryDirectory() as tmp:
    src = Path(__file__).with_name("clocks.cpp").read_bytes()
    (Path(tmp)/"clocks.cpp").write_bytes(src)
    subprocess.run(["timeout", "60", "c++", "-std=c++17", "-O3",
                    "-D_GLIBCXX_ASSERTIONS", "clocks.cpp", "-o", "clocks"],
                   check=True, cwd=tmp)
    output = subprocess.check_output(["timeout", "240", "./clocks"], cwd=tmp)
print("mean range, step, mesh, T, weakest left, numerator, denominator")
print(output.decode(), end="")
last, best = 0, F(0)
for row in output.splitlines():
    left, right, step, mesh, blocks, at, num, den = map(int, row.split())
    assert left == last < right and (right-left) % step == 0
    assert left <= at < right and (at-left) % step == 0
    assert 12000 % mesh == 0 and den == 32*blocks*12000**2
    last, best = right, max(best, F(num,den))
assert last == 2664 and best < F(".0436")
bipartite = restore((1+2*s)**2*(best+L/(16*ab)))
print("bipartite upper ceiling, 10^-12", -((-bipartite*10**12)//1))
assert bipartite < F(".043723")
print("PASS variance extension to 5/10^9")
