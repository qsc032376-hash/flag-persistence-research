"""Rigorous lattice bounds for the biclique path functional.

    Phi(path) = int (a-x)(b-y) dtau,   dtau = x dx + y dy,

over monotone continuous paths from (0,0) to (a,b); sup Phi = F(a) - a^2 b^2/2.

UPPER (valid for every monotone path, PATH_REGRET.md Lemma R1).  Grid cells
C(i,j) = [x_i,x_{i+1}] x [y_j,y_{j+1}], x_i = i a/N, y_j = j b/N.  A monotone
path meets a monotone chain of cells.  Its x-progress inside column i is
dX_i = (x_{i+1}^2 - x_i^2)/2 and happens in cells of rows >= the row r(i) in
which it enters column i; there the integrand is <= W(i, r(i)), W(i,j) =
(a-x_i)(b-y_j).  Symmetrically for rows.  Hence
    Phi <= sum_i W(i, r(i)) dX_i + sum_j W(c(j), j) dY_j,
which is the value of the cell chain under the rule: entering a cell through
its left side earns W*dX of its column, through its bottom earns W*dY of its
row, and the first cell earns both.

LOWER: exact value of the staircase path along grid lines (polynomial
integrals), maximised by the same DP.

Arithmetic: exact rationals.
"""
from fractions import Fraction as Fr
import sys


def setup(a, N):
    b = 1 - a
    xs = [a * i / N for i in range(N + 1)]
    ys = [b * j / N for j in range(N + 1)]
    return b, xs, ys


def upper(a, N, require=None, forbid=None):
    """require(i,j): cells one of which must be met; forbid: cells never met."""
    b, xs, ys = setup(a, N)
    dX = [(xs[i + 1] ** 2 - xs[i] ** 2) / 2 for i in range(N)]
    dY = [(ys[j + 1] ** 2 - ys[j] ** 2) / 2 for j in range(N)]
    W = lambda i, j: (a - xs[i]) * (b - ys[j])
    layers = 2 if require else 1
    best = [[[None] * N for _ in range(N)] for _ in range(layers)]
    L0 = 1 if (require and require(0, 0)) else 0
    if not (forbid and forbid(0, 0)):
        best[L0][0][0] = W(0, 0) * (dX[0] + dY[0])
    for s in range(0, 2 * N - 1):
        for i in range(max(0, s - N + 1), min(N - 1, s) + 1):
            j = s - i
            for L in range(layers):
                v = best[L][i][j]
                if v is None:
                    continue
                for di, dj in ((1, 0), (0, 1)):
                    i2, j2 = i + di, j + dj
                    if i2 >= N or j2 >= N:
                        continue
                    if forbid and forbid(i2, j2):
                        continue
                    gain = W(i2, j2) * (dX[i2] if di else dY[j2])
                    L2 = 1 if (require and (L == 1 or require(i2, j2))) else L
                    val = v + gain
                    cur = best[L2][i2][j2]
                    if cur is None or val > cur:
                        best[L2][i2][j2] = val
    return best[layers - 1][N - 1][N - 1]


def lower(a, N):
    """Max over grid staircases of their exact Phi value (a valid lower bound on sup Phi)."""
    b, xs, ys = setup(a, N)

    def segx(i, y):  # int_{x_i}^{x_{i+1}} (a-x)(b-y) x dx
        x0, x1 = xs[i], xs[i + 1]
        F = lambda x: a * x ** 2 / 2 - x ** 3 / 3
        return (b - y) * (F(x1) - F(x0))

    def segy(j, x):
        y0, y1 = ys[j], ys[j + 1]
        G = lambda y: b * y ** 2 / 2 - y ** 3 / 3
        return (a - x) * (G(y1) - G(y0))

    best = [[None] * (N + 1) for _ in range(N + 1)]
    best[0][0] = Fr(0)
    for s in range(0, 2 * N + 1):
        for i in range(max(0, s - N), min(N, s) + 1):
            j = s - i
            v = best[i][j]
            if v is None:
                continue
            if i < N:
                val = v + segx(i, ys[j])
                if best[i + 1][j] is None or val > best[i + 1][j]:
                    best[i + 1][j] = val
            if j < N:
                val = v + segy(j, xs[i])
                if best[i][j + 1] is None or val > best[i][j + 1]:
                    best[i][j + 1] = val
    return best[N][N]


if __name__ == "__main__":
    a = Fr(sys.argv[1]) if len(sys.argv) > 1 else Fr(4326, 10000)
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 60
    up, lo = upper(a, N), lower(a, N)
    print("a", float(a), "N", N, "upper", float(up), "lower", float(lo), "gap", float(up - lo))
