"""Rational checks of both signed bands, trial equality, and obstruction."""
from fractions import Fraction as Q
from itertools import permutations

if not __debug__:
    raise RuntimeError("assertions required")

k, beta, b = Q(".23489"), Q(".000272"), Q(".284")
assert Q(".469796085886")/2 > k and Q(".469796085887")/2 < Q(".235")
assert k*b*b > beta


def lower(s):
    assert 0 <= s < b
    # On [s/b,1] the function increases. Else use the quadratic minimum.
    t = min(s/b, max(Q(0), (k*b*s-beta)/(k*b*b-beta)))
    return beta*t*(2-t)+k*(s-b*t)**2


for a, A, E, margin in [(".42999", ".43", ".000008", "1e-8"),
                         (".384", ".385", ".000365", ".000006")]:
    a, A, E, margin = map(Q, (a, A, E, margin))
    assert 0 < a <= A < Q(".432584") < 1-A-E
    x = Q(".432584")-A
    s = x*(1-x)-E
    h = A*(1-A)+E+E*E/4
    hc = a*(1-a-E)
    cap = E*(h-a*hc/2)
    assert 0 < cap+margin < lower(s) < E*(1-E)*hc
    print("band", a, A, "exterior <=", E, "upper", cap,
          "ranked loss >=", lower(s), "strict slack >", margin)

# At the wrong target the error beats J on the whole stated interval.
assert Q(".252")**4 >= Q(".004")
assert Q(".48")-Q(".252")**2/2 > Q(".235")*(1+Q(".252"))**2
print("positive holes obstruction through 1/250")

# Rational Riemann identity for isolate contacts in the equality construction.
# Split the A coordinate into 13 strips. Use the exact first moment on each.
for a, e in [(Q(".43"), Q(".000008")), (Q(".35"), Q(".001"))]:
    b0 = 1-a-e
    h = a*b0
    integral = sum((a/13)*(i+Q(1, 2))*h/13 for i in range(13))
    assert integral == a*h/2
    assert e*(h*(a+b0)-integral)-e*h*h/(2*b0) == e*h*b0
# Negative control for duplicate charging. Spending unit incident load
# a second time at the same slots would contradict the equality calculation.
assert 2*e*h*h/(2*b0) > e*integral
print("isolated equality and duplicate-use regression pass")

# Check rank rearrangement including ties on eight labels. A nonmonotone
# price vector must not improve the integrated cheapest coupling.
price = [0, 2, 2, 7, 4, 1, 7, 8]
lhs = min(sum(p*(2*i+1) for i,p in enumerate(t))
          for t in permutations(price))
assert lhs == sum(min(p, q) for p in price for q in price)
print("two-copy minimum formula, twice the cost", lhs)
