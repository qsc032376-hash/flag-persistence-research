"""Exact replay of maximum-cut bounds. Requires only the Python standard library."""

from collections import Counter
from fractions import Fraction as F
from itertools import product

FOCUS_I = F(".000967824")
VARIANCE_I = F(".00000069")
FOCUS_H = F(".24007")
FOCUS_S = F(".007576368")
VARIANCE_H = F(".19707")
VARIANCE_V = F(".04167636")
V_MAX = F(".0019592124")
S_MAX = F(".0000473004")
M = F(".285")
DELTA = F(".00993")


def focus_setup():
    h = FOCUS_H
    assert h > F(1, 8)
    assert h - 4*h*h - FOCUS_S == V_MAX
    assert F(1, 4) - h == DELTA
    i = F(".00954")
    assert h - 4*h*h < i
    assert (F(".14")*h - i) > 0
    assert (F(".14")*h - i)**2 > V_MAX/4
    assert F(".57")/2 == M
    d0 = F(".0195")
    assert DELTA + i < d0
    assert 2*d0/(h-i) < F(1, 2)
    assert 4*d0 < F(".09")*(1-F(".09"))
    assert d0 < F(".14")**2
    assert M + d0/M + F(".09")/2 < F(".43") < 2*h
    # The final mass restriction on the smaller side.
    a = F(".452102")
    assert (1-2*a)*h > FOCUS_I
    assert ((1-2*a)*h-FOCUS_I)**2 > a*(1-a)*V_MAX
    assert DELTA+FOCUS_I == F(".010897824")
    assert F(".148")**2 > 2*(DELTA+FOCUS_I)
    assert 2*(h-FOCUS_I) > F(".548")**2
    assert 2*(h-FOCUS_I)/F(".548")-F(".452") > F(".420")
    assert F(".272")**2 > F(".495")*F(".148")
    assert 2*F(".25")*F(".096")/(F(".452")*F(".548")) < F(".195")
    for a, below in ((F(".454100787"), True), (F(".454100788"), False)):
        assert (h**2*(1-2*a)**2 > a*(1-a)*V_MAX) == below
    a = F(".454101")
    q = h*h/(a*(1-a))
    assert FOCUS_S < h-q < F(".007636368")
    print("Focus setup, variance tradeoff and final split inequalities passed")


def focus_cover():
    # Each coordinate is in units of 1/S. Every branch is a closed real box.
    S = 10**10

    def units(x):
        n = S*x
        assert n.denominator == 1
        return n.numerator

    J, m, mu, v, delta = map(units, (FOCUS_I, M, 2*FOCUS_H, V_MAX, DELTA))
    root = ((0, units(F(".09"))), (0, units(F(".43"))), (0, units(F(".14"))))
    stack = [(root, 0)]
    counts = Counter()
    max_depth = 0
    while stack:
        box, depth = stack.pop()
        max_depth = max(depth, max_depth)
        (l, r), (g, h), (t, u) = box
        if r*h < 2*J*S or 4*r*u+r*r < 4*J*S:
            counts["incidence"] += 1
            continue
        # d is four times the upper on d(e,g), in pair units 1/S^2.
        d = 4*delta*S - 2*l*S + r*r + 4*r*h
        if d < 4*t*t + 4*max(0, J*S-r*u) or 4*m*(g-m)-2*r*m > d:
            counts["holes"] += 1
            continue
        # First term of the variance lower bound.
        a = mu-h
        den = S-l
        assert a > 0 and den > 2*t
        remainder = v*S*den - l*a*a
        if remainder < 0:
            counts["variance"] += 1
            continue
        # b/(S*den) bounds the positive deviation in the second term below.
        b = max(0, (mu+t-S//2-(r+1)//2)*den + l*a)
        if 2*t*b*b > remainder*(den-2*t)*S:
            counts["neighbors"] += 1
            continue
        # For (M-t)J <= et(M-g)+ed+e/4 [e(M+t-3e/4)-d]_+,
        # first enlarge d as a single variable. Scale by 16*S^3.
        c = (r*u if m >= g else l*t)*(m-g)
        if 16*(m-u)*J*S > 16*c + 4*r*d + r*max(0, 4*r*(m+u)-3*l*l-d):
            counts["edge overlap"] += 1
            continue
        widths = [w*(hi-lo) for w, (lo, hi) in zip((10, 1, 3), box)]
        axis = widths.index(max(widths))
        lo, hi = box[axis]
        mid = (lo+hi)//2
        assert lo < mid < hi, ("unresolved", box)
        for interval in ((lo, mid), (mid, hi)):
            child = box[:axis] + (interval,) + box[axis+1:]
            stack.append((child, depth+1))
    print("Focus first rejections", dict(sorted(counts.items())))
    print("Closed boxes visited", 2*sum(counts.values())-1,
          "maximum depth", max_depth, "unresolved", len(stack))


def variance_checks():
    h, s = VARIANCE_H, S_MAX
    assert h > F(1, 8) and h-4*h*h-VARIANCE_V == s
    beta = F(".733")
    c = h-s
    assert beta*(1-beta) < c
    d0 = F(".00031")
    assert beta*(s+beta*s)/c < d0
    assert F(".271")*F(".729") > F(".19713")+d0
    e0 = F(".0033")
    assert 2*d0/c < e0
    assert F(".729") - F(".271") - e0 > F(".45")
    assert F(".733") - F(".267") + e0 < F(".47")
    assert h-e0 > F(".1937")
    assert d0 < F(".018")**2
    assert beta/2 < F(".367")
    m = F(".136")
    assert F(".018")+e0 < m and F(".271")/2 < m
    assert F(".1937") - (F(".47")+m)*m > F(".111")
    e = F(".00043")
    assert s/F(".111") < e
    assert h-e > F(".1966")
    assert F(".5")-2*e > F(".367")+F(".018")
    assert F(".007")**2*(1-e-2*F(".007")) > s
    assert 2*(1-e)-6*F(".018") > 0
    assert 1-e-2*F(".007") > F(".985")
    for z in (F(0), m):
        assert F(".1966")-F(".606")*z > 0
        assert ((F(".1966")-F(".606")*z)**2 *
                (1+z/F(".007")) * (F(".985")-z)) > F(".195")**2
    assert VARIANCE_I > e*e/4
    assert (VARIANCE_I-e*e/4)**2*27*F(".195")**2 > 4*s**3
    assert beta*(s+beta*VARIANCE_I)/(h-VARIANCE_I) < F(".000178")
    assert F(".26993")*(1-F(".26993")) < h-VARIANCE_I
    assert F(".27046")*(1-F(".27046")) > F(".19713")+F(".000178")
    print("Variance inequalities passed")


def decimal(x):
    # Print terminating rationals exactly.
    n = 0
    while x.denominator != 1:
        x *= 10
        n += 1
    digits = str(x.numerator).zfill(n+1)
    return digits[:-n]+"."+digits[-n:] if n else digits


def pentagon(name, e, t, x):
    y = 1-x-e
    # Cyclic order: E, marked X, unmarked Y, unmarked X, marked Y.
    masses = [e, t, y-t, x-t, t]
    assert min(masses) > 0
    weights = [masses[j]*masses[j-1] for j in range(5)]
    h = sum(weights)
    q = sum(masses[j]*(masses[j-1]+masses[(j+1) % 5])**2 for j in range(5))
    sigma = h-q
    v = q-4*h*h
    i = min(sum(w for j, w in enumerate(weights) if colors[j] == colors[j-1])
            for colors in product(range(2), repeat=5))
    assert i == min(weights) == e*t
    if name == "Focus":
        assert FOCUS_H <= h <= F(".24013") and FOCUS_S <= sigma <= F(".007636368")
        assert F(".000967823") < i < FOCUS_I
    else:
        assert VARIANCE_H <= h <= F(".19713") and v >= VARIANCE_V
        assert F(".000000632") == i < VARIANCE_I
    print(name, "pentagon", "h", decimal(h), "sigma", decimal(sigma),
          "V", decimal(v), "I", decimal(i))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run the verifier with assertions enabled")
    focus_setup()
    focus_cover()
    variance_checks()
    e = F(".013421174")
    pentagon("Focus", e, F(".0721116577"), (1-e)/2)
    pentagon("Variance", F(".00016"), F(".00395"), F(".2700599"))
