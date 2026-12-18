"""Block-refined common-time capacity (proved lemma, see E5 doc) and an exact per-box score bound.

Lemma.  At a suffix state of density T (mu = 1-2T, B = mu(1-mu)), for ANY partition into blocks j
of masses w_j with original degree integrals F_j and within-block degree variance mass
W = (h - sigma) - sum_j F_j^2/w_j, the live original density ell satisfies
    ell <= R,  (R - S)_+^2 <= W (B - R),   S = max{ sum phi_j mu_j : 0<=mu_j<=w_j-F_j, sum mu_j = mu },
phi_j = F_j/w_j.  Hence ell <= K(S, B, W) := min(B, S + (sqrt(W^2+4W(B-S)) - W)/2)  (or B if S>=B),
monotone increasing in S, B, W.  Same time T for every block: a common chronology bound.

Per box: q <= 1/48 + pi/128 - (1/4-h_up)^2/2 - sum_cells width * (E_low - min(h_up, K_up))_+ .
Everything is computed with Fractions; square roots are rounded upward."""
from fractions import Fraction as Fr
from math import isqrt
from score_static import T as Tf, E as Ef, PI_UP, B_LO

SC = 10**18
def sqrt_up(v):
    if v <= 0: return Fr(0)
    n = v.numerator*SC*SC//v.denominator + 1
    r = isqrt(n)
    if r*r < n: r += 1
    return Fr(r, SC)

def K_up(S, B, W):
    if S >= B: return B
    return min(B, S + (sqrt_up(W*W + 4*W*(B - S)) - W)/2)

M = 160
GRID = None
def grid():
    global GRID
    if GRID is None:
        us = [1 + Fr(i, M) for i in range(M+1)]
        GRID = [(Tf(us[i+1]) - Tf(us[i]), Ef(us[i+1]), 1 - 2*Tf(us[i])) for i in range(M)]
    return GRID

def knap(items, cap):
    val = Fr(0); rem = cap
    for phi, room in sorted(items, reverse=True):
        t = min(rem, max(room, Fr(0))); val += phi*t; rem -= t
        if rem <= 0: break
    if rem > 0: val += rem          # cannot happen for true data; conservative (phi <= 1)
    return val

def box_upper(x, y, h, sg, D, P):
    """intervals as Fraction pairs; returns an upper bound on q for every graph in the region"""
    e = (max(Fr(0), 1 - x[1] - y[1]), 1 - x[0] - y[0])
    if e[1] < 0: return None
    c = (max(Fr(0), x[0]*y[0] - D[1]), x[1]*y[1] - D[0])
    if c[1] < c[0]: return None
    k_up = h[1] - c[0] - P[0]
    if k_up < 0: return None
    r_up = min(P[1], e[1]*e[1]/4)
    # degree integrals F_X = c + 2k_X + O_XE, F_Y = c + 2k_Y + O_YE, F_E = P + r
    FL = [c[0], c[0], P[0]]
    FU = [c[1] + 2*k_up + P[1], c[1] + 2*k_up + P[1], P[1] + r_up]
    w = [x, y, e]
    # lower bound of sum F_j^2/w_j with F_j >= FL_j, sum F_j >= 2 h_lo (water filling on w_up)
    wu = [wj[1] for wj in w]
    target = 2*h[0]
    lo, hi = Fr(0), Fr(4)
    for _ in range(60):
        lam = (lo+hi)/2
        if sum(max(FL[j], lam*wu[j]) for j in range(3)) >= target: hi = lam
        else: lo = lam
    Fs = [max(FL[j], hi*wu[j]) for j in range(3)]
    q2 = sum(Fs[j]*Fs[j]/wu[j] for j in range(3) if wu[j] > 0)
    W = max(Fr(0), h[1] - sg[0] - q2)
    items = []
    for j in range(3):
        if w[j][1] == 0: continue
        if w[j][0] == 0: phi = Fr(1)
        else: phi = min(Fr(1), FU[j]/w[j][0])
        items.append((phi, w[j][1] - FL[j]))
    loss = (Fr(1, 4) - h[1])**2/2
    for width, Elow, mu in grid():
        B = mu*(1 - mu)
        cap = min(h[1], K_up(knap(items, mu), B, W))
        if Elow > cap: loss += width*(Elow - cap)
    return Fr(1, 48) + PI_UP/128 - loss

def certify(box, depth):
    """box: list of 7 integer intervals (N grid); True if every sub-box upper bound < B*_lo."""
    from e5common import N, H0N
    x, y, h, sg, D, P, kap = box
    if h[0] < H0N: h = (H0N, h[1])
    stack = [([x, y, h, sg, D, P], 0)]
    while stack:
        b, dep = stack.pop()
        F = [(Fr(l, N), Fr(r, N)) for l, r in b]
        u = box_upper(*F)
        if u is None or u < B_LO: continue
        if dep >= depth: return False
        # split h first, then the widest of x, y, D, P
        j = 2 if dep % 2 == 0 else max((0, 1, 4, 5), key=lambda t: b[t][1]-b[t][0])
        l, r = b[j]
        if r - l < 2: return False
        m = (l + r)//2
        for part in ((l, m), (m, r)):
            nb = list(b); nb[j] = part; stack.append((nb, dep+1))
    return True
