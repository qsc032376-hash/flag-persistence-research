"""Rational realizations outside both orientations of the paired tests."""
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("assertions required")

H, SIGMA = Q(".2401"), Q(".007606368")
M, EPS = Q(".12"), Q(".001")
THRESHOLD = Q(".22")
DATA = (
    ("14 17 0 0 0 0 0", ".468", ".015"),
    ("15 16 0 0 0 0 0", ".490", ".017"),
    ("15 16 0 0 1 0 0", ".520", ".0195"),
)


def check(cell, row, missing):
    a, m = Q(row), Q(missing)
    b = 1-a
    delta = a*b-H
    w = (delta-b*m)/(M-m)
    den = delta-SIGMA-w*M**2-(b-w)*m**2-M*w**2-2*w*(b-w)*m
    assert den > 0
    u = ((b-w)*m)**2/den
    r = w+(b-w)*m/u
    assert 0 < m < u < M < a and 0 < w < r < b
    assert delta == w*M+(b-w)*m == u*r+(M-u)*w
    row_deg = [(u, b-r), (M-u, b-w), (a-M, b)]
    col_deg = [(w, a-M), (b-w, a-m)]
    assert sum(t*d for t,d in row_deg) == sum(t*d for t,d in col_deg) == H
    assert H-sum(t*d*d for t,d in row_deg+col_deg) == SIGMA
    pivot = max(d for _,d in row_deg+col_deg)
    assert pivot == max(b,a-m) and b != a-m
    internal = 0 if pivot == b else m*(b-r)
    canonical = pivot*(1-pivot)+internal-H
    x, y, j, k, d, P, K = map(int, cell.split())
    assert j == k == P == K == 0
    assert Q(".24007") < H < Q(".24013")
    assert Q(".007576368") < SIGMA < Q(".007636368")
    assert x < 32*min(pivot,1-pivot) < x+1
    assert y < 32*max(pivot,1-pivot) < y+1
    assert d < 64*canonical < d+1
    assert min(a,b,u,w,M) > EPS
    assert min(b-2*r, a-2*M) > EPS
    assert (r-EPS)/b > THRESHOLD and (M-EPS)/a > THRESHOLD
    assert (M-EPS)*(w-EPS) > 0
    assert a-M > Q(".07") and Q(".07")**2/2 > Q(".0019")
    assert delta > Q(".00001")
    print(cell, "w", w, "u", u, "R", r)
    print("  p", pivot, "canonical D", canonical, "unfilled", delta)
    print("  cap lower bounds after deletions", (r-EPS)/b, (M-EPS)/a)
    print("  forced missing rectangle area at least", (M-EPS)*(w-EPS))


if __name__ == "__main__":
    print("h", H, "sigma", SIGMA, "M", M, "deletion allowance", EPS)
    for line in DATA:
        check(*line)
    print("PASS input cells and cap obstructions only. No score conclusion.")
