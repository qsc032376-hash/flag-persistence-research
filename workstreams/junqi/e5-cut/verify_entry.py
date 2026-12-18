"""Rational endpoint checks for ENTRY.md. Run the two source verifiers as well."""

from fractions import Fraction as F
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

half = F(1, 2)
lo, hi = F(".454100787"), F(".454111")
h, top, sigma = F(".24007"), F(".24013"), F(".007576368")
p = hi*(1-hi)
assert F(".454") < lo < hi < F(".455")
assert hi/(1-hi) < F(".83201") and (1-lo)/lo < F("1.20216")
R, I, D = F(".00000088"), F(".000003"), F(".00783")
assert 2*h > p
assert h-sigma-h*h/p < R
assert top-sigma-top*top/p < 0
assert R < F(".30")*I and p-h+I < D
assert 2*F(".25")*F(".096")/(F(".452")*F(".548")) < F(".195")

# Vertices at or below half the opposite side.
j, e, k = F(".089"), F(".00006"), F(".15")
assert D < j*j and 2*j < F(".454")/2
for zlo, zhi in [(F(".454"), F(".455")), (F(".545"), F(".546"))]:
    wlo, whi = 1-zhi, 1-zlo
    assert (h-I)/zhi - whi/2 - 2*D/wlo > F(".17")
    assert k*wlo-D/zlo-e > F(".053")

eta, tau = F(".17"), F(".053")
assert R + F(".195")*I < eta*eta*e
cost = F(".232")
assert (eta*eta - F(".195")*j)*cost > tau*tau*(cost + j/2)
r = F(".000314")
assert R < tau*tau*r
assert 1-(top+F(".546")*r)/(F(".454")*F(".546")) > F(".030")
assert 1-(h-I)/p < F(".032")
assert h-I > F(".240")
assert top > (1-k)*F(".26")
assert F(".546")*top+F(".454")*(1-k)*F(".26") < cost
print("Surplus <", R, "internal originals <", I, "exceptional mass <", r)
print("Cut aspect weights, cap and omission endpoints verified")

# The cost arithmetic depends on the tighter printed ceiling in the cut row.
log = (Path(__file__).resolve().parents[1]/"e5-cap"/"replay.log").read_text()
assert "cut (scale 1000000) k=150000, D=30000, M=32000, weights 832010 1202160," in log
assert "weighted upper 2107582401575/10000000000000" in log
cap = F(".21075825")
assert F(2107582401575, 10000000000000) < cap
base = p*p*((1-F(".030")**2)/2 + cap)
error = cost*R/(tau*tau)
benchmark = F(".04372729422")
gap = F(".000005")
assert base + error < benchmark-gap
print("Repaired leading upper", base, "repair error upper", error)
print("Margin below benchmark minus", gap, "is", benchmark-gap-base-error)
