"""No search. Exact replay of degree caps for E6. Python 3.10+, no packages."""
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("enable assertions")

B0 = Q(".04372729422144104836")
S = 10**15


def static_tail(u):
    """From time T(u) through 1/2. Upper sum includes k=60."""
    assert u > 1
    T = (u**4-u**2+2*u)/(2*(1+u*u)**2)
    R = (3*u**7+11*u**5-43*u**3+48*u**2-3*u)/(96*(1+u*u)**4)
    atan = sum((-1)**k/((2*k+1)*u**(2*k+1)) for k in range(61))
    return T, atan/32-R


def times(P, c, u):
    assert 0 < c < P < Q(1, 2)
    assert c*(1+2*P-2*c) >= 2*P*P
    s = P*(1-P)
    tc = Q(1, 2)-s
    t1 = s+(1-P-c)**2/2
    ts, tail = static_tail(u)
    assert Q(1, 4) < tc < t1 <= ts < Q(1, 2)
    return tc, t1, ts, tail


def bound(P, c, u, h):
    tc, t1, ts, tail = times(P, c, u)
    assert P*c <= h <= Q(1, 4)
    h = min(h, P/2)
    # T = (1+x^2)/4 or T = P(1-P)+x^2/2
    def first(x):
        return P/4*(x*x/2-x**3/3)

    def second(x):
        return P*((1-P)*x*x/2-x**3/3)

    a = 1-2*P
    b = 1-P-c
    assert (1+a*a)/4 == tc == P*(1-P)+a*a/2
    if h >= P*P:
        d = 1-2*h/P
        assert 0 <= d <= a
        th = (1+d*d)/4
        area = first(a)-first(d)+second(b)-second(a)
    else:
        d = 1-P-h/P
        assert a <= d <= b
        th = P*(1-P)+d*d/2
        area = second(b)-second(d)
    return h*th-h*h/2 + area + P*c*(ts-t1) + tail


def upper(P, c, u, h):
    return -((-S*bound(P, c, u, h))//1)


# Fixed rational nodes, never chosen by the replay.
TABLE = [
    # P      c        u      h
    (".405", ".250681", "1.7879", ".20250"),
    (".406", ".252070", "1.7809", ".20250"),
    (".410", ".257706", "1.7531", ".20147"),
    (".420", ".272384", "1.6844", ".19926"),
    (".4228", ".276657", "1.6653", ".19873"),
    (".425", ".280069", "1.6504", ".19834"),
    (".430", ".288012", "1.6164", ".19754"),
    (".435", ".296237", "1.5826", ".19686"),
    (".4375", ".300464", "1.5656", ".19656"),
    (".440", ".304773", "1.5487", ".19628"),
    (".450", ".322931", "1.4805", ".19545"),
    (".460", ".342887", "1.4111", ".19495"),
    (".465", ".353732", "1.3754", ".19479"),
    (".470", ".365313", "1.3389", ".19469"),
    (".475", ".377813", "1.3010", ".19463"),
    (".480", ".391512", "1.2612", ".19460"),
]

# Global chart x=6, y=9, k=6, P=kappa=0 (chart P is unrelated).
# row, sigma bin, D bin, h cap from structural, large-orientation h trial, u
ROWS = [
    (28, 3, 1, "7/32",         ".218691", "1.1270"),
    (29, 3, 2, "55/256",       ".209042", "1.1677"),
    (30, 3, 3, "51/256",       ".193360", "1.2365"),
    (31, 4, 1, ".213388433",   ".209361", "1.1663"),
    (32, 4, 2, ".213388433",   ".201793", "1.1990"),
    (33, 4, 3, "51/256",       ".189094", "1.2559"),
    (34, 5, 1, ".201546572",   ".197395", "1.2184"),
    (35, 5, 2, ".201546572",   ".193437", "1.2361"),
    (36, 5, 3, ".198715226",   ".181226", "1.2926"),
]


def large(s, d, r, u):
    p = Q(9, 16)
    z = p*(1-p)
    D = Q(d, 32)
    assert Q(1, 8) < r < Q(1, 4)
    i = max(0, r+D-z)
    assert r >= z-p*D or z*(r-4*r*r-Q(s, 128)) < ((2*p-1)*r+i)**2
    t, tail = static_tail(u)
    v = r*t-r*r/2+tail
    return -((-S*v)//1)


def main():
    print("Upper numerators over", S, "including all rounding")
    print("P h upper")
    for row in TABLE:
        P, c, u, h = map(Q, row)
        v = upper(P, c, u, h)
        print(row[0], row[3], v)
        assert v < B0*S
    print("Global rows, using the stated structural caps")
    print("row small large combined status")
    P, c, u = map(Q, TABLE[8][:3])
    assert P == Q(7, 16)
    for j, s, d, h, r, w in ROWS:
        lo = upper(P, c, u, Q(h))
        hi = large(s, d, Q(r), Q(w))
        v = max(lo, hi)
        assert Q(".043727294221440456") < B0 < Q(v, S)
        print(j, lo, hi, v, "OPEN")


if __name__ == "__main__":
    main()
