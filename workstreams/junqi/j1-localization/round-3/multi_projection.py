"""H20 dual certificates, M06/M07 scalars and L18 degeneracy controls."""
from fractions import Fraction as Q
from pathlib import Path
from hashlib import sha256
import csv
import io
import sys

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "refinement" / "remaining_boxes.csv"
AM, AP = Q(".43258404247009"), Q(".43258404247010")
ZM, ZP = AM*(1-AM), AP*(1-AP)
M = Q(4, 11)


def inputs():
    assert sha256(SOURCE.read_bytes()).hexdigest() == (
        "422565eb42f565ef9b15a4a368db380ce9581e57162d4a9d2154a1e10c936964")
    rows = list(csv.reader(SOURCE.read_text().splitlines()))[1:]
    assert len(rows) == 710 and len(set(tuple(r[:6]) for r in rows)) == len(rows)
    for k, row in enumerate(rows, 1):
        x = list(map(Q, row[:8]))
        l, u, L, U, d, D, r, R = x
        assert 0 <= l < u and Q(".1997") <= L < U <= Q(".24925")
        assert Q("1e-3704") < Q("1e-3412") <= d < D
        assert Q(".55433") <= r <= R <= 1
        assert row[-1] == "OPEN_OUTER"
        yield k, row, x


def audit_csv(name, table, write):
    stream = io.StringIO()
    csv.writer(stream, lineterminator="\n").writerows(table)
    dest = HERE / name
    if write:
        dest.write_bytes(stream.getvalue().encode())
    assert dest.read_bytes() == stream.getvalue().encode(), name


def singular_tests():
    # A is the union of atoms 0 and 1, B is atom 0.
    for eps in [Q(0), Q("1e-30"), Q("1e-7"), Q(1, 5)]:
        mass = [Q(2, 5)-eps, eps, Q(3, 5)]
        def dot(x, y):
            return sum(p*i*j for p, i, j in zip(mass, x, y))
        def center(x):
            return [i-dot(x, [1]*3) for i in x]
        a, b = center([1, 1, 0]), center([1, 0, 0])
        phi = [a, b, a, [-x for x in a], center([1]*3)]
        gram = [[dot(p, q) for q in phi] for p in phi]
        determinant = gram[0][0]*gram[1][1]-gram[0][1]**2
        assert determinant == mass[0]*mass[1]*mass[2]
        assert gram[2] == gram[0] and gram[3] == [-x for x in gram[0]]
        X = center([0, 1, 0])
        V = dot(X, X)
        coeffs = [dot(p, X) for p in phi]
        for w in ([1, -1, 0, 0, 0], [0, -1, 0, -1, 5],
                  [5, -1, -4, 0, 0], [3, -9, 4, 8, 3]):
            Y = [sum(t*x for t, x in zip(w, row)) for row in zip(*phi)]
            rem = [x-y for x, y in zip(X, Y)]
            dual = 2*sum(t*x for t, x in zip(w, coeffs))-sum(
                t*u*g for t, row in zip(w, gram) for u, g in zip(w, row))
            assert V-dual == dot(rem, rem) >= 0
            if w[0] != 3:
                assert dual == V
        # Two separate projections onto the same nonzero direction would fail.
        assert 2*dot(a, a)**2/gram[0][0] > dot(a, a)
    print("L18 exact duplicate / complement / zero / near-singular tests passed")


def focus_check():
    L, U = Q(".24007"), Q(".24013")
    low, high = Q(".007576368"), Q(".007636368")
    p0, p1 = Q(".5445"), Q(".5461")
    d, D = Q(".0074"), Q(".0082")
    tau = Q(".0998")
    gap, err = Q(".0187"), Q(".0006")
    assert (1-p1)*(tau-D/(p1*(1-p1))) > gap
    assert D/(1-p1) < (1-tau)*p0
    assert L/(1-p0)-max(1-p0+D/(1-p1),
                          (1-tau)*p1+D/((1-tau)*p0)) > gap
    assert Q(".0000002") < err*gap**2
    c = 1-err
    assert tau/(1-err/(1-p1)) < Q(".1")
    assert 1-p0 < p0-err
    x = (1-p1-err)/c
    assert x > Q(".4535") and d-p1*err > 0
    top = Q(".04372729422144104837")
    upper = c**4*(top-Q(".2116")*(x-Q(".432585"))**2)
    upper += (1-c**4)/12-(d-p1*err)**2/2
    assert upper < Q(".043705")
    print("Focus 1 subregion upper <", ".043705")

    # Special rows and ordinary rows on a common set of columns.
    p, t, j, h = map(Q, [".5452", ".00001", ".000001", ".2401"])
    y = p+t
    mu = (h-j*p)/y
    w = mu/(1-y-j)
    assert 0 < w < 1 and mu+j < w*y < p and j < AM < 1-y
    z, internal = p*(1-p), t*mu
    holes = z-h+internal
    variance = j*p**2+(1-y-j)*(y*w)**2+p*(mu+j)**2+t*mu**2-4*h**2
    sigma = h-4*h**2-variance
    assert p0 < p < p1 and d < holes < D and low < sigma < high
    R = variance-((1-2*p)*h-internal)**2/z
    J = holes+internal-sigma-holes**2/z
    assert 0 <= R < Q("8e-8") and J > Q("9e-6")
    excess = AP*(w*y-2*h)+j*(p-w*y)
    assert w*y > 2*h and variance-excess**2/ZM > Q("1e-4")
    print("Focus 1 witness R_N < 8e-8, J > 9e-6, R > 1e-4")

    r = Q(".0000195")
    # Lower bounds for the actual shift from the true target classes.
    n = 128
    from math import isqrt
    unit = 10**12
    def floor_sqrt(x):
        assert x >= 0
        return Q(isqrt(int(x*unit**2)), unit)
    worst = 0
    for i in range(n):
        left, right = (L+(U-L)*k/n for k in (i, i+1))
        lam = floor_sqrt((right-4*right**2-high-r)/ZP)
        u = 2*left+(1-AP)*lam
        f0 = 2*left-AP*lam
        C = u-u**2/(1-AM)
        assert 1-AP > Q(17, 32) > u > Q(".529")
        assert lam**2*C > r and 1-2*u-f0 < 0
        assert (1-AM) < (2*(1-AP)-AP)*u+(1-AP)*f0
        test = u*(1-u-f0)+floor_sqrt(C*r)+Q(1, unit)
        worst = max(worst, test)
    assert worst < Q(1, 64)
    print("Focus 3 at R <= 1.95e-5, D upper <=", Q(-((-worst*unit)//1), unit),
          "on", n, "closed slabs")


def dual_test(x, t):
    _, u, L, U, d, _, _, _ = x
    delta = (1-4*AP)*U+ZM-u
    beta = Q(1, 4)-M/2
    rho = t/(1-t)
    gap = 2*L-M-beta*t
    limit = (gap-beta*t*(1-t))/AP
    if limit < 0:
        return None
    assert ZP > rho*AP**2
    lam = min(limit, max(Q(0), (delta-2*rho*AP*gap)/(2*(ZP-rho*AP**2))))
    xi = gap-lam*AP
    assert xi >= beta*t*(1-t)
    bound = lam*delta-ZP*lam**2+rho*xi**2+beta**2*t**3/3
    if bound >= L-4*L**2-d:
        return (t, lam, bound)
    return None


def projection_table():
    table = [["id", "old_floor", "test_t", "lambda", "variance_lb_if_deleted",
              "certified_floor", "rule"]]
    for k, _, x in inputs():
        old = x[7]
        upper = int((1-old)*10000)
        if upper >= (1-old)*10000:
            upper -= 1
        cert = dual_test(x, Q(upper, 10000)) if upper > 0 else None
        if cert:
            # Failures merely choose the next trial. Only recorded tests count.
            lo, hi = 0, upper
            while hi-lo > 1:
                mid = (hi+lo)//2
                new = dual_test(x, Q(mid, 10000))
                if new:
                    hi, cert = mid, new
                else:
                    lo = mid
            assert 1-cert[0] > old
            table.append([k, old, *cert, 1-cert[0], "ALL_PREFIXES"])
        else:
            table.append([k, old, "", "", "", old, "INHERIT"])
    return table


if __name__ == "__main__":
    assert __debug__ and sys.argv[1:] in ([], ["--write"])
    singular_tests()
    focus_check()
    table = projection_table()
    audit_csv("projection_boxes.csv", table, "--write" in sys.argv)
    print("H20 improved retention floors", sum(r[-1] == "ALL_PREFIXES"
                                               for r in table), "/", len(table)-1)
