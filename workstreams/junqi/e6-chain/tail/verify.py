"""Replay only the fixed two-tail bounds, including four concrete inputs."""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
from subprocess import check_output, run
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("assertions required")

BASE = Q(".04372729422144104836")
target = Q(".043661")
hlo, hhi = Q(".24007"), Q(".24013")
D, M = Q(".0313"), Q(".04")
grid = 100000
cases = [
    (250000, 290000, 250000, 40000, 0, 19000, (4640, 4800, 5000, 5150)),
    (420000, 255000, 420000, 40000, 0, 24000, (4850, 5000, 5050)),
    (400000, 250000, 400000, 40000, 0,  5000, (5000, 5100, 5250)),
    (250000, 250000,  40000, 40000, 10000, 10000, (4541, 4560, 4700, 5000)),
]
expected = [
    576440078200, 550964298200, 535770608200, 555869371000,
    558781096000, 546874342800, 552994298800,
    533045729200, 540103325000, 562858578600,
    590754130600, 587176015600, 562424446000, 519467121000,
]


def benchmark():
    a = Q(".4325840424701")
    r = a/(1-a)
    area = Q(0)
    for j in range(1, 41):
        coeff = Q(comb(2*j, j), 4**j*(2*j-1))
        moment = Q(3, 4)**(j+1)/(j+1) + 2*sum(
            (-1)**k*comb(j, k)*(1-Q(1, 2)**(2*k+3))/(2*k+3) for k in range(j+1))
        assert moment > 0
        area += coeff*r**(2*j)*moment
    assert (r/6+r*r/2+r**3*area/16)/(1+r)**4 > BASE
    print("40 positive terms give B* >", BASE)


def potentials():
    src = Path(__file__).resolve().with_name("potential.cpp")
    with TemporaryDirectory() as tmp:
        exe = Path(tmp)/"potential"
        run(["c++", "-std=c++17", "-Wall", "-Wextra", "-Werror",
             "-O3", str(src), "-o", str(exe)], check=True)
        text = check_output([str(exe)]).decode()
    print("K L K0 L0 J E (units 10^-6), a (units 10^-4), W upper")
    print(text, end="")
    truth = [(*c[:-1], a) for c in cases for a in c[-1]]
    assert len(text.splitlines()) == len(truth) == len(expected)
    vals = {}
    for line, key, num in zip(text.splitlines(), truth, expected):
        *params, w = line.split()
        assert tuple(map(int, params)) == key
        assert Q(w) == Q(num, 2*700*2000*10**6)
        vals[key] = Q(w)
    return vals


def g(p):
    return p*(1-p)


def slope(p):
    return p/(1-p)


def chord(values, case, left, right, p):
    lo, hi = Q(left, 10000), Q(right, 10000)
    assert lo <= p <= hi
    u, v = values[(*case[:-1], left)], values[(*case[:-1], right)]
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
    print("family closed endpoints, count, weakest left/10^-5, upper ceiling/10^-12")
    all_top, count = Q(0), 0
    for index, case in enumerate(cases, 1):
        k, l, k0, l0, j, e, pts = case
        assert 0 < k0 <= k < 500000 and 0 < l0 <= l < 500000
        assert 0 <= j <= 1000000 and 0 <= e <= 1000000
        assert 4541 <= pts[0] < pts[-1] <= 5459
        for left, right in zip(pts, pts[1:]):
            assert left < right
            top = Q(0)
            start, stop = left*10, right*10
            for i in range(start, stop):
                x, y = Q(i, grid), Q(i+1, grid)
                assert not x < Q(1, 2) < y
                z = max(g(x), g(y))
                w = max(chord(values, case, left, right, p) for p in (x, y))
                v = score(hhi, z, w)
                if v > top:
                    top, where = v, i
            assert top < target
            print(index, left, right, stop-start, where, ceiling(top))
            count += stop-start
            all_top = max(all_top, top)
    assert BASE-target > Q(".00006629")
    c = 1-Q(1, 2500)
    restored = c**4*target+(1-c**4)/12
    assert BASE-restored > Q(".0000028")
    print("total subintervals", count, "max ceiling/10^-12", ceiling(all_top))
    print("upper after deleting at most 1/2500, ceiling/10^-12", ceiling(restored))


H = Q(".2401")


def check(values, which, cell, a, sig, pivot, internal, caps):
    case = cases[which-1]
    pts = case[-1]
    assert pts[0] < 10000*a < pts[-1]
    assert all(0 <= x <= Q(cap, 10**6) for x, cap in zip(caps, case[:-1]))
    assert min(caps[:2]) > Q(".22")
    assert hlo < H < hhi and Q(".007576368") < sig < Q(".007636368")
    canon = g(pivot)+internal-H
    x, y, j, k, d, P, K = map(int, cell.split())
    assert j == k == P == K == 0
    assert x < 32*min(pivot, 1-pivot) < x+1
    assert y < 32*max(pivot, 1-pivot) < y+1
    assert d < 64*canon < d+1
    left, right = next((i, j) for i, j in zip(pts, pts[1:]) if i <= 10000*a <= j)
    v = score(H, g(a), chord(values, case, left, right, a))
    assert v < target
    print("cell", cell, "family", which, "upper ceiling/10^-12", ceiling(v))
    print("  sigma", sig, "pivot", pivot, "canonical holes", canon)
    print("  relative data", *caps)


def delayed(values):
    rows = (
        ("14 17 0 0 0 0 0", ".468", ".015"),
        ("15 16 0 0 0 0 0", ".490", ".017"),
        ("15 16 0 0 1 0 0", ".520", ".0195"),
    )
    sig, big = Q(".007606368"), Q(".12")
    for idx, (cell, side, small) in enumerate(rows, 1):
        a, m = Q(side), Q(small)
        b = 1-a
        delta = a*b-H
        w = (delta-b*m)/(big-m)
        den = delta-sig-w*big**2-(b-w)*m**2-big*w**2-2*w*(b-w)*m
        assert den > 0
        u = ((b-w)*m)**2/den
        r = w+(b-w)*m/u
        assert 0 < m < u < big < a and 0 < w < r < b
        assert delta == w*big+(b-w)*m == u*r+(big-u)*w
        row_deg = [(u, b-r), (big-u, b-w), (a-big, b)]
        col_deg = [(w, a-big), (b-w, a-m)]
        assert sum(t*d for t, d in row_deg) == sum(t*d for t, d in col_deg) == H
        assert H-sum(t*d*d for t, d in row_deg+col_deg) == sig
        pivot = max(d for _, d in row_deg+col_deg)
        assert pivot == max(b, a-m) and b != a-m
        internal = 0 if pivot == b else m*(b-r)
        assert a-big > Q(".07") and Q(".07")**2/2 > Q(".0019")
        check(values, idx, cell, a, sig, pivot, internal,
              (r/b, big/a, r/b, m/a, 0, w/b))


def both(values):
    a, e, k = Q(".456"), Q(".01"), Q(".24")
    b = 1-a
    d = 1-H/g(a)
    r = (k-e)/(1-e)
    p = (d-e*k)/(1-e)
    lam = (p-e*r)/(1-e)
    assert 0 < lam < r < 1 and 0 < p < k
    assert k == e+(1-e)*r and p == e*r+(1-e)*lam
    assert H == a*b*(e*(1-k)+(1-e)*(1-p))
    sig = H-a*b*(e*(1-k)**2+(1-e)*(1-p)**2)
    pivot = b*(1-p)
    internal = a*b*(e*r*(1-k)+(1-e)*lam*(1-p))
    check(values, 4, "15 16 0 0 1 0 0", a, sig, pivot, internal, (k, k, p, p, e, e))


if __name__ == "__main__":
    benchmark()
    vals = potentials()
    table(vals)
    delayed(vals)
    both(vals)
    print("PASS four two-tail families. Whole focused cells remain open.")
