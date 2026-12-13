"""An exact rational bracket of width 10^-7460. Python 3.10+, stdlib only."""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import re


class Box:
    """Closed rational intervals. No binary floating-point operations."""
    def __init__(self, a, b=None):
        self.a = Q(a)
        self.b = self.a if b is None else Q(b)
        if self.a > self.b:
            raise ArithmeticError("empty interval")

    def __add__(self, x):
        x = enclose(x)
        return Box(self.a+x.a, self.b+x.b)

    __radd__ = __add__

    def __neg__(self):
        return Box(-self.b, -self.a)

    def __sub__(self, x):
        return self + (-x)

    def __rsub__(self, x):
        return -self + x

    def __mul__(self, x):
        x = enclose(x)
        p = (self.a*x.a, self.a*x.b, self.b*x.a, self.b*x.b)
        return Box(min(p), max(p))

    __rmul__ = __mul__

    def __truediv__(self, x):
        x = enclose(x)
        if x.a <= 0:
            raise ArithmeticError("positive denominator required")
        return self * Box(1/x.b, 1/x.a)

    def __rtruediv__(self, x):
        return enclose(x)/self

    def __pow__(self, k):
        if not (isinstance(k, int) and k > 0 and self.a >= 0):
            raise ArithmeticError("positive integer power of a nonnegative interval required")
        return Box(self.a**k, self.b**k)


def enclose(x):
    return x if isinstance(x, Box) else Box(x)


# Directed fixed-point operations are much faster for the logarithm series.
P = 1 << 25700


def floor_sqrt(x):
    return isqrt((x.numerator*P*P)//x.denominator)


def root(x):
    x = enclose(x)
    return Box(Q(floor_sqrt(x.a), P), Q(floor_sqrt(x.b)+1, P))


def log_box(u):
    if not (1 <= u.a <= u.b <= 2):
        raise ArithmeticError("log interval outside [1,2]")
    reductions = 112
    n = 123
    lo = int(P*u.a)
    hi = int(P*u.b)+1
    for _ in range(reductions):
        lo = isqrt(lo*P)
        hi = isqrt(hi*P)+1
    x = (lo-P)*P//(lo+P)
    y = (hi-P)*P//(hi+P)+1
    if not (0 <= x <= y <= P//2):
        raise ArithmeticError("invalid atanh interval")
    a, b = x, y
    lower = upper = 0
    for j in range(n):
        lower += a//(2*j+1)
        upper += b//(2*j+1)+1
        a = a*x*x//(P*P)
        b = b*y*y//(P*P)+1
    # The first omitted power bounds the positive tail up to 1/(1-y²) < 2.
    return Box(Q(lower << (reductions+1), P),
               Q((upper+2*b) << (reductions+1), P))


def value_gradient(r):
    """Input r=a/(1-a). Output includes derivative in a, not r."""
    s = root(1-3*r*r/4)
    u = 1-r*r
    t = 1+r*r-s*(1-r*r/2)/2
    log = log_box((1+r)/(r/2+s))
    h = r/6+r*r/2+(4*r**3/3-2*r*(1-s**3)/3-r*t/4+u*u*log/4)/16
    ds = -3*r/(4*s)
    dt = 2*r-(ds*(1-r*r/2)-r*s)/2
    dl = 1/(1+r)-(Q(1, 2)+ds)/(r/2+s)
    dh = Q(1, 6)+r+(4*r*r-2*(1-s**3)/3+2*r*s*s*ds
                       -(t+r*dt)/4-r*u*log+u*u*dl/4)/16
    return h/(1+r)**4, ((1+r)*dh-4*h)/(1+r)**3


def bracket():
    proposal = Path(__file__).with_name("aspect.txt").read_text().strip()
    if not re.fullmatch(r"0\.[0-9]{3780}", proposal):
        raise ValueError("aspect input format")
    r = Q(proposal)
    v, deriv = value_gradient(r)
    err = max(abs(deriv.a), abs(deriv.b))
    assert Q(".432") < r/(1+r) < Q(".433")
    assert value_gradient(Q(2, 3))[1].a > 0
    assert err < Q(1, 10**3760)
    scale = 10**7460
    # Nearest grid bracket, verified by the entire outward enclosure.
    lower = Q(int(v.a*scale), scale)
    upper = lower+Q(1, scale)
    assert Q(".04372729422144104836") < lower < v.a
    assert v.b+5*err*err/2 < upper < Q(".04372729422144104837")
    return lower, upper


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    bracket()
    print("Rational benchmark enclosure verified, width 10^-7460.")
