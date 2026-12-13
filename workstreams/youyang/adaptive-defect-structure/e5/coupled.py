"""Coupled static rules (valid for every triangle-free graph and every partition X,Y,E with x+y+e=1):
  (K) k = h - c - P <= Mantel(X)+Mantel(Y) = (x^2+y^2)/4, with c = xy - D, maximised over x+y<=1;
  (U) h - P <= (x+y)^2/4                  (Mantel on X u Y);
  (E) P <= e(1-e) + e^2/4                  (edges touching E).
Box rejected when the rule fails at every point; each rule is monotone so endpoint tests are exact."""
from fractions import Fraction as Fr
from e5common import N, H0N

def coupled_reject(box):
    x, y, h, sg, d, p, k = [(Fr(l, N), Fr(r, N)) for l, r in box]
    if h[0] < Fr(H0N, N): h = (Fr(H0N, N), h[1])
    if x[0] + y[0] > 1: return "G"
    # the objective increases in x and y: its maximum over the box intersected with x+y<=1 is at
    # (x_+,y_+) if feasible, else on the segment x+y=1 at x closest to 1/2.
    if x[1] + y[1] <= 1:
        cands = [(x[1], y[1])]
    else:
        lo, hi = max(x[0], 1 - y[1]), min(x[1], 1 - y[0])
        if lo > hi: return "G"
        xv = min(max(Fr(1, 2), lo), hi); cands = [(xv, 1 - xv)]
    best = max(xv*yv + (xv*xv + yv*yv)/4 for xv, yv in cands)
    if h[0] - p[1] + d[0] > best: return "K"
    s_max = min(x[1] + y[1], 1)
    if h[0] - p[1] > s_max*s_max/4: return "U"
    e_max = 1 - x[0] - y[0]
    emax_P = max(ev*(1 - ev) + ev*ev/4 for ev in (e_max, min(e_max, Fr(2, 3)), max(Fr(0), 1 - x[1] - y[1])))
    if p[0] > emax_P: return "E"
    return None
