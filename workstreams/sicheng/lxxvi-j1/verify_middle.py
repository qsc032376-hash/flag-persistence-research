"""Exact comparison ledger and replays for MIDDLE and VARIANCE."""
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys

if not __debug__:
    raise RuntimeError("assertions required")
qr = Path(__file__).resolve().parents[2]/"junqi"/"global-structural-theory"
sys.dont_write_bytecode = True
sys.path.insert(0, str(qr))
from qualitative_horizons import maximum_upper

C = F("6.905")
assert F(16,3)+F(355,226) < C
for h,n,j in [(0,129,68),(F(".1945"),86,45),(F(".24"),76,40)]:
    c = C*(2-F(7,2)*h)+(1-h)*F(1,2)
    losses = [F(".2116")-c/t for t in (n,j)]
    print("h >=",h,"loss coefficients",*losses)
    assert losses[0] >= F(".1") and losses[1] >= F(".0002")

# Scalar inequality checks on a rational mesh, including the zero-skip case.
# Normalize a=1. In the positive-skip case G=t(1-t), t=u0.
checks = 0
for t in [F(i,20) for i in range(1,11)] + [None]:
    G = t*(1-t) if t else F(1,4)
    # Use b as unit for Y and y, so G/b^2 = 3/16.
    b2 = G*F(16,3)
    for i in range(1,21):
        X = F(i,20)
        w = X*(1-X)
        for j in range(1,21):
            Y = F(j,20)
            for l in range(j,21) if t else [j]:
                y = F(l,20)
                # d = 2 b D / b^2
                d = (y*y-Y*Y)*t if t else F(1,20)
                E = min(w*Y,d*X/y-w*(y-Y))
                P = d*X*(max(0,1-(1-X)/(2*t)) if t else 1)
                slack = b2*Y*max(0,F(3,4)-Y)**2/3
                assert E <= G*Y and E*Y <= P and E-slack <= P/(2*G)*b2
                checks += 1
print("rank checks",checks)

V = F(".000000000042")
e = F(".0001")
U = 1-e
assert V < e*F(".00065")**2
sd = F(".0000065")
assert V <= sd**2
assert (2*sd*F(".01")+e**2)/U**2 <= F(".000001")
assert sd/(2*U**2)+e/(2*U) <= F(".000055")
assert F(".5")-F(".0435")*(4-6*e) <= F(".327")
s = F(".000074")
assert (e+sd/F(".389"))/(2*U) <= s
assert 1-F(".38825")/(F(".5")+s) <= F(".224")
delta = F(".00166")
assert (F(".000751")+s)/(2*(F(".25")-s*s)) <= delta
h = F(".1945")
t = F(1,4)
loss = (t-h)**2/2
for j in range(1,501):
    u = 1+F(j,500)
    end = (u**4-u*u+2*u)/(2*(1+u*u)**2)
    loss += (end-t)*max(0,u/(1+u*u)**2-h)
    t = end
small = F(1,48)+F(355,113*128)-loss
pent = maximum_upper(38800,40000,True)[0]
assert pent == F(347573866907899,8000000000000000)
equal = F(52171688000,1198080000000)
with TemporaryDirectory() as tmp:
    path = Path(tmp)
    src = path/"equal.cpp"
    lib, sep, _ = (qr/"qualitative_bipartite.cpp").read_text().partition("int main()")
    assert sep
    src.write_text(lib+'int main(){certify(120,260,0,2688,30,9999,true); }\n')
    exe = str(path/"equal")
    subprocess.run(["c++","-std=c++17","-O3","-I",str(qr),str(src),"-o",exe],check=True)
    line = subprocess.check_output([exe],text=True).splitlines()[0]
    assert F(line.split()[-1]) == equal
p = pent+F(".153")*F(".000751")+F(".000055")/2
b = (1+2*s)**2*(equal+F("1.224")*delta/16)
for v in (p,b):
    assert F(".0435") <= v and v+F(".327")*e < F(".043723")
assert small < F(".043723")
print("static upper < .043723")
print("pentagon upper",p+F(".327")*e)
print("bipartite upper",b+F(".327")*e)
