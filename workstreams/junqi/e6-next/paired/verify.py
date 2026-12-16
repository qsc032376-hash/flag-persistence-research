"""Fixed directed certificates for two simultaneous omission caps."""
from fractions import Fraction as Q
from pathlib import Path
from subprocess import check_output, run
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("assertions required")

BASE = Q(".04372729422144104836")
target = Q(".043686")
hlo, hhi = Q(".24007"), Q(".24013")
D, M = Q(".0313"), Q(".04")
grid = 100000
cases = [
    (240000, 130000, (4650, 5000, 5400)),
    (400000, 100000, (4890, 5100, 5400)),
    (160000, 160000, (4541, 4770, 5000)),
]
expected = [
    660580743600, 600560712400, 663669828000,
    641318373600, 618165024000, 667000646400,
    676227556800, 630297060000, 594319896000,
]


def potentials():
    src = Path(__file__).resolve().with_name("potential.cpp")
    with TemporaryDirectory() as tmp:
        exe = Path(tmp)/"potential"
        run(["c++", "-std=c++17", "-Wall", "-Wextra", "-Werror",
             "-O3", str(src), "-o", str(exe)], check=True)
        text = check_output([str(exe)]).decode()
    print("K/10^-6 L/10^-6 a/10^-4 W upper")
    print(text, end="")
    truth = [(k, l, a) for k, l, points in cases for a in points]
    assert len(text.splitlines()) == len(truth) == len(expected)
    vals = {}
    for line, key, num in zip(text.splitlines(), truth, expected):
        k, l, a, w = line.split()
        assert (int(k), int(l), int(a)) == key
        assert Q(w) == Q(num, 2*800*2000*10**6)
        vals[key] = Q(w)
    return vals


def g(p):
    return p*(1-p)


def slope(p):
    return p/(1-p)


def chord(values, case, left, right, p):
    k, l, _ = case
    lo, hi = Q(left, 10000), Q(right, 10000)
    assert lo <= p <= hi
    u, v = values[k, l, left], values[k, l, right]
    t = (slope(p)-slope(lo))/(slope(hi)-slope(lo))
    return u+t*(v-u)


def score(h, z, w):
    assert 0 <= h <= z and w >= 0
    return z*h-h*h/2+z*z*w


def ceiling(v):
    return -((-v*10**12)//1)


def table(values):
    assert D <= 1-hhi/g(Q(".4541"))
    assert 1-4*hlo <= M
    assert hlo**2/(hlo-Q(".007576368")) > g(Q(".4541"))
    print("family closed endpoints, count, weakest left/10^-5, upper ceiling/10^-12")
    for index, case in enumerate(cases, 1):
        k, l, pts = case
        assert 0 < k < 500000 and 0 < l < 500000
        assert 4541 <= pts[0] < pts[1] < pts[2] <= 5459
        for left, right in zip(pts, pts[1:]):
            top = Q(0)
            start, stop = left*10, right*10
            for i in range(start, stop):
                x, y = Q(i, grid), Q(i+1, grid)
                assert not x < Q(1, 2) < y
                z = max(g(x), g(y))
                w = max(chord(values, case, left, right, p) for p in (x,y))
                v = score(hhi, z, w)
                if v > top:
                    top, where = v, i
            assert top < target
            print(index, left, right, stop-start, where, ceiling(top))
    assert BASE-target > Q(".00004129")
    c = 1-Q(1,4000)
    restored = c**4*target+(1-c**4)/12
    assert BASE-restored > Q(".0000016")
    print("upper after deleting at most 1/4000, ceiling/10^-12", ceiling(restored))


def delayed(values):
    rows = (
        ("14 17 0 0 0 0 0", ".468", ".015", ".060", 1),
        ("15 16 0 0 0 0 0", ".490", ".017", ".045", 2),
        ("15 16 0 0 1 0 0", ".520", ".0195", ".050", 2),
    )
    print("cell, family, relative row/column maxima, upper ceiling/10^-12")
    for line, a, small, large, which in rows:
        a, m, big = map(Q, (a, small, large))
        b = 1-a
        h, sig = Q(".2401"), Q(".007606368")
        area = a*b-h
        w = (area-b*m)/(big-m)
        R = 1-(sig+w*big**2+(b-w)*m**2)/area
        u = area/R
        assert 0 < m < big < u < a and 0 < w < b and 0 < R < b
        assert (b-w)*m+w*big == u*R == area
        assert h-((a-u)*b*b+u*(b-R)**2+w*(a-big)**2+(b-w)*(a-m)**2) == sig
        p = max(b, a-m)
        assert a-m != b
        internal = 0 if p==b else m*(b-R)
        canonical = g(p)+internal-h
        x, y, _, _, d, _, _ = map(int, line.split())
        assert x < 32*min(p,1-p) < x+1 and y < 32*max(p,1-p) < y+1
        assert d < 64*canonical < d+1
        assert a-u > Q(".07") and Q(".07")**2/2 > Q(".0019")
        assert area > Q(".00001")
        case = cases[which-1]
        k, l, pts = case
        assert Q(".20") < R/b < Q(k,10**6)
        assert Q(".04") < big/a < Q(l,10**6)
        assert pts[0] < a*10000 < pts[2]
        left, right = pts[:2] if a*10000 <= pts[1] else pts[1:]
        v = score(h, a*b, chord(values, case, left, right, a))
        assert v < target
        print(line, which, R/b, big/a, ceiling(v))


if __name__ == "__main__":
    vals = potentials()
    table(vals)
    delayed(vals)
    print("PASS restricted families. No whole focused cell claimed.")
