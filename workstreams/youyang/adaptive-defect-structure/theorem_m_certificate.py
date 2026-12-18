"""Exact certificate for Theorem M (MULTI_RECTANGLE.md).

Part 1 (regret, Lemma R2).  In rescaled coordinates s = x/a, t = y/b the path
functional is  Phi_a = a b [a^2 I1 + b^2 I2],
  I1 = int (1-s)(1-t) s ds,  I2 = int (1-s)(1-t) t dt  along the path.
Degenerate sets (relative thresholds, independent of a):
  DEG_A = {s >= 1-h1, t <= 1-h2},  DEG_B = {t >= 1-h1p, s <= 1-h2p}.
For each subinterval [a0,a1] of the aspect interval we compute in exact integer
arithmetic (scale 6 N^4):
  p      = (I1,I2) of the best grid staircase for the midpoint direction (exact),
  U_X(w) = cell-chain DP upper bound of sup{w.(I1,I2): path meets DEG_X}, w = (a^2,b^2),
and check m = w.p - U_X(w) > 0 at both endpoint directions.  Convexity of the
support function and the cone argument give, for every a in [a0,a1],
  sup_{paths meeting DEG} Phi_a <= sup_all Phi_a - c0,
  c0 = min a(1-a) * (a0/a1)^2 * m_min / (6 N^4 Q^2).
Part 2: all scalar parameter inequalities of the case analysis, in exact
rational arithmetic (square roots bounded by rational upper bounds).
Standard library only.  Usage: python3 theorem_m_certificate.py [N]
"""
from fractions import Fraction as Fr
import sys, math, json, time

N = int(sys.argv[1]) if len(sys.argv) > 1 else 400
Q = 1000                      # aspect denominators
A_LO, A_HI, STEP = 420, 450, 5   # a in [0.420, 0.450] in steps of 0.005
H1, H2, H1P, H2P = Fr(1, 50), Fr(2, 5), Fr(1, 50), Fr(1, 2)
R0 = Fr(1, 10 ** 4)           # missing-degree cap
K = 102                       # early threshold x_e = K r ; eps = 2/(K-2)
ETA3 = Fr(1, 125)


def dp_upper(w1, w2, require):
    """Cell-chain DP, scale 6N^4, weights w1,w2 integers. require(i,j)->bool on cells."""
    # gain entering cell (i,j) from the left: 3 w1 (N-i)(N-j)(2i+1); from below: 3 w2 (N-i)(N-j)(2j+1)
    NEG = -1
    b0 = [[NEG] * N for _ in range(N)]
    b1 = [[NEG] * N for _ in range(N)]
    start = 3 * (w1 + w2) * N * N
    if require(0, 0):
        b1[0][0] = start
    else:
        b0[0][0] = start
    for s in range(0, 2 * N - 1):
        for i in range(max(0, s - N + 1), min(N - 1, s) + 1):
            j = s - i
            for lay, B in ((0, b0), (1, b1)):
                v = B[i][j]
                if v < 0:
                    continue
                if i + 1 < N:
                    g = v + 3 * w1 * (N - i - 1) * (N - j) * (2 * i + 3)
                    T = b1 if (lay or require(i + 1, j)) else b0
                    if g > T[i + 1][j]:
                        T[i + 1][j] = g
                if j + 1 < N:
                    g = v + 3 * w2 * (N - i) * (N - j - 1) * (2 * j + 3)
                    T = b1 if (lay or require(i, j + 1)) else b0
                    if g > T[i][j + 1]:
                        T[i][j + 1] = g
    return b1[N - 1][N - 1]


def dp_lower(w1, w2):
    """Best grid staircase for direction w; returns exact scaled (I1, I2)."""
    best = [[None] * (N + 1) for _ in range(N + 1)]
    best[0][0] = (0, 0, 0)
    hx = lambda i, j: (N - j) * (3 * N * (2 * i + 1) - 2 * (3 * i * i + 3 * i + 1))  # I1 piece
    hy = lambda i, j: (N - i) * (3 * N * (2 * j + 1) - 2 * (3 * j * j + 3 * j + 1))  # I2 piece
    for s in range(0, 2 * N + 1):
        for i in range(max(0, s - N), min(N, s) + 1):
            j = s - i
            cur = best[i][j]
            if cur is None:
                continue
            val, I1, I2 = cur
            if i < N:
                d = hx(i, j)
                c = (val + w1 * d, I1 + d, I2)
                if best[i + 1][j] is None or c[0] > best[i + 1][j][0]:
                    best[i + 1][j] = c
            if j < N:
                d = hy(i, j)
                c = (val + w2 * d, I1, I2 + d)
                if best[i][j + 1] is None or c[0] > best[i][j + 1][0]:
                    best[i][j + 1] = c
    return best[N][N]


def regret_part():
    s = [Fr(i, N) for i in range(N + 1)]
    reqA = lambda i, j: s[i + 1] >= 1 - H1 and s[j] <= 1 - H2
    reqB = lambda i, j: s[j + 1] >= 1 - H1P and s[i] <= 1 - H2P
    cacheU = {}
    out = []
    c0_min = None
    for P0 in range(A_LO, A_HI, STEP):
        P1 = P0 + STEP
        Pm2 = P0 + P1  # midpoint 2a = Pm2/Q
        wmid = (Pm2 * Pm2, (2 * Q - Pm2) ** 2)
        _, I1, I2 = dp_lower(*wmid)
        ms = []
        for P in (P0, P1):
            w = (P * P, (Q - P) ** 2)
            for name, req in (("A", reqA), ("B", reqB)):
                key = (P, name)
                if key not in cacheU:
                    cacheU[key] = dp_upper(w[0], w[1], req)
                m = w[0] * I1 + w[1] * I2 - cacheU[key]
                ms.append(m)
        m_min = min(ms)
        assert m_min > 0, ("regret not certified", P0, P1, ms)
        a0, a1 = Fr(P0, Q), Fr(P1, Q)
        ab_min = min(a0 * (1 - a0), a1 * (1 - a1))
        c0 = ab_min * (a0 / a1) ** 2 * Fr(m_min, 6 * N ** 4 * Q * Q)
        out.append({"a0": str(a0), "a1": str(a1), "m_min_scaled": m_min, "c0_lower": float(c0)})
        c0_min = c0 if c0_min is None else min(c0_min, c0)
        print(f"  a in [{float(a0):.3f},{float(a1):.3f}]  regret c0 >= {float(c0):.3e}", flush=True)
    return c0_min, out


class I:
    """closed interval with Fraction endpoints (exact)."""
    def __init__(s, lo, hi=None):
        s.lo = Fr(lo); s.hi = Fr(lo if hi is None else hi); assert s.lo <= s.hi
    def __add__(s, o): o = o if isinstance(o, I) else I(o); return I(s.lo + o.lo, s.hi + o.hi)
    __radd__ = __add__
    def __sub__(s, o): o = o if isinstance(o, I) else I(o); return I(s.lo - o.hi, s.hi - o.lo)
    def __rsub__(s, o): return I(o) - s
    def __mul__(s, o):
        o = o if isinstance(o, I) else I(o)
        p = [s.lo * o.lo, s.lo * o.hi, s.hi * o.lo, s.hi * o.hi]; return I(min(p), max(p))
    __rmul__ = __mul__
    def __truediv__(s, o):
        o = o if isinstance(o, I) else I(o); assert o.lo > 0
        return s * I(1 / o.hi, 1 / o.lo)
    def __rtruediv__(s, o): return I(o) / s
    def __pow__(s, k):
        assert k == 2 and s.lo >= 0; return s * s


def sqrt_up(x):
    """rational upper bound for sqrt(x), x Fraction >= 0."""
    if x <= 0:
        return Fr(0)
    r = Fr(math.isqrt(x.numerator * 10 ** 40 // x.denominator) + 1, 10 ** 20)
    assert r * r >= x
    return r


def imax(*xs):
    return I(max(x.lo for x in xs), max(x.hi for x in xs))


def scalar_part(c0_min):
    """Every inequality is checked on each subinterval a in [a0,a0+1/1000] with exact
    interval arithmetic: 'X <= Y' is accepted only if X.hi <= Y.lo."""
    r = R0
    eps = Fr(2, K - 2)
    checks = []

    def le(name, X, Y):
        X = X if isinstance(X, I) else I(X); Y = Y if isinstance(Y, I) else I(Y)
        ok = X.hi <= Y.lo
        checks.append((name, ok)); assert ok, (name, float(X.hi), float(Y.lo))

    for P in range(A_LO, A_HI):
        a = I(Fr(P, Q), Fr(P + 1, Q)); b = 1 - a
        eta1, eta2 = H1 * a, H2 * b
        eta1p, eta2p = H1P * b, H2P * a
        xe = ye = K * r
        le("C1 xe <= a - eta2p", xe, a - eta2p)
        le("C1 ye <= b - eta2", ye, b - eta2)
        le("C2 8r <= eta1p", 8 * r, eta1p)
        le("C2 2(1+eps)r <= eta1p", 2 * (1 + eps) * r, eta1p)
        le("C2' 8r <= b - ye", 8 * r, b - ye)
        le("C3 case 1c", 2 * eps * (1 + eps) * r, eta1 - (1 + eps) * r)
        G0 = a - xe - (1 + eps) * r
        le("C4 case 2b", 2 * r * xe + eps * (1 + eps) * b * r, G0 * eta1p / 2)
        le("C5 eta3 >= 8r", 8 * r, ETA3)
        le("C5 eta1 > eta3", ETA3, eta1)
        le("C5 case 3b", 2 * r * ye, (eta1 - ETA3) * (b - ye) / 2)
        le("C6 case 4b", 2 * r * xe + 2 * r * ye, (a - xe - ETA3) * (b - ye) / 2)
        c2 = max(sqrt_up(12 * r / eta1p.lo), 8 * r / eta1p.lo)
        c3 = max(sqrt_up(12 * r / ETA3), 8 * r / ETA3)
        c4 = max(sqrt_up(12 * r / (b - ye).lo), 8 * r / (b - ye).lo) + c3
        cs = max(c2, c3, c4)
        le("C7 cs <= 1/2", cs, Fr(1, 2))
        le("C7 x-coefficient", cs * a / 2 + 2 * r, b / 2)
        le("C7 y-coefficient", cs * b / 2 + 2 * r, a / 2)
        WA = (1 + eps) * eta2 * eta2 + 2 * (1 + eps) * eta2 / (b - eta2) * a * eta1
        WB = (1 + eps) * eta2p * eta2p + 2 * (1 + eps) * eta2p / (a - eta2p) * b * 2 * (1 + eps) * r \
            + 4 * (1 + eps) ** 2 * r / (b - eta1p) * (a * a + b * b) / 2
        Cmax = cs * (a * a + b * b) / 2 + WA + WB
        pen = imax(eta1 * b, 2 * (1 + eps) * a * r)
        Dwin = a * b - pen - 2 * r * (a + b)
        le("C8 window charging", Cmax, Dwin)
        le("C9 degenerate residual < c0", r * (a * a + b * b) / 2, c0_min)
        if P % 10 == 0:
            print(f"  a in [{P/Q:.3f},{(P+1)/Q:.3f}]: cs<={float(cs):.4f}  Cmax<={float(Cmax.hi):.4f}  "
                  f"Dwin>={float(Dwin.lo):.4f}  deg.residual<={float((r*(a*a+b*b)/2).hi):.2e}")
    return checks


if __name__ == "__main__":
    t0 = time.time()
    print(f"# Theorem M certificate: N={N}, a in [{A_LO/Q},{A_HI/Q}], r0={R0}, K={K}")
    c0, out = regret_part()
    print(f"# regret certified: c0 >= {float(c0):.4e}  ({time.time()-t0:.0f}s)")
    checks = scalar_part(c0)
    print(f"# scalar inequalities: {len(checks)} checks passed")
    with open("theorem_m_certificate.json", "w") as f:
        json.dump({"N": N, "a_interval": [A_LO / Q, A_HI / Q], "r0": str(R0), "K": K,
                   "h": [str(H1), str(H2), str(H1P), str(H2P)], "eta3": str(ETA3),
                   "regret": out, "c0_min": float(c0), "scalar_checks": len(checks)}, f, indent=1)
    print("# PASS")
