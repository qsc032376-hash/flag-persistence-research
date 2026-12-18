"""Exact static-envelope score certificate (LX section 2 recipe, exact Fractions).
For every triangle-free prefix with original density h <= h_u, every chronology:
  q <= 1/48 + pi/128 - (1/4-h_u)^2/2 - sum_i [T(u_{i+1})-T(u_i)] * (E(T(u_{i+1})) - h_u)_+
with u_i = 1 + i/M on [1,2] (losses outside [1,2] dropped), pi <= 355/113."""
from fractions import Fraction as Fr
B_LO = Fr(437272942214410, 10**16)
PI_UP = Fr(355, 113)

def T(u): return (u**4 - u**2 + 2*u) / (2*(1+u*u)**2)
def E(u): return u / (1+u*u)**2

_cache = {}
def grid(M):
    if M not in _cache:
        us = [1 + Fr(i, M) for i in range(M+1)]
        _cache[M] = [(T(us[i+1]) - T(us[i]), E(us[i+1])) for i in range(M)]
    return _cache[M]

def upper(h_u, M=2000):
    loss = (Fr(1, 4) - h_u)**2 / 2 if h_u < Fr(1, 4) else Fr(0)
    for w, e in grid(M):
        if e > h_u: loss += w*(e - h_u)
    return Fr(1, 48) + PI_UP/128 - loss

if __name__ == "__main__":
    # largest h0 on the 1e-5 grid with a strict certificate
    lo, hi = 19400, 19470
    while hi - lo > 1:
        m = (lo+hi)//2
        if upper(Fr(m, 100000)) < B_LO: lo = m
        else: hi = m
    h0 = Fr(lo, 100000)
    u = upper(h0)
    assert u < B_LO and upper(Fr(hi, 100000)) >= B_LO
    print(f"h0 = {h0} : U(h0) = {float(u):.16f} < B*_lo = {float(B_LO):.16f}; margin {float(B_LO-u):.3e}")
