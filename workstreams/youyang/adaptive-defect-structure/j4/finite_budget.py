"""J4 finite-size transfer ledger: explicit finite corrections of each link and the size n at which
a given continuous margin survives them.  Exact rationals except where noted."""
import sys, math
from fractions import Fraction as Fr
sys.path.insert(0, "../e5")
from score_static import upper, B_LO
from e5common import H0
margin = B_LO - upper(H0)
print(f"static certificate margin at H0={H0}: {float(margin):.6e}")
# (1) finite static certificate: Q/n^4 <= U(h) + 3/(8n) + 5/(8n^2)  (GL Theorem 2 allowance 3/(2n) on late time <= 1/4,
#     unimodal Riemann sum <= 1/(2n^2), prefix linear term h/(2n^2) <= 1/(8n^2))
def first_n(err, gap):
    lo, hi = 1, 10**18
    while lo < hi:
        m = (lo+hi)//2
        if err(m) < gap: hi = m
        else: lo = m+1
    return lo
n1 = first_n(lambda n: Fr(3, 8*n) + Fr(5, 8*n*n), margin)
n2 = first_n(lambda n: Fr(3, 8*n) + Fr(5, 8*n*n) + Fr(3, n), margin)
print(f"(1) e(H)<=H0 n^2 implies Q*(H) < B* n^4 for n >= {n1}; and Q*(H) < max_p T(p,n-p) for n >= {n2}")
# (2) Betti sampling transfer error N n (s+3b)/n^4 with s=ceil(sqrt n), b=ceil(n/s)
def betti_err(n):
    s = math.isqrt(n-1)+1; b = -(-n//s); N = n*(n-1)//2
    return Fr(N*n*(s+3*b), n**4)
for gap in (Fr(1, 10**3), Fr(1, 10**5), Fr(1, 10**7)):
    print(f"(2) Betti transfer error < {float(gap):.0e} for n >= {first_n(betti_err, gap)}")
print("(3) effective local rigidity: finite form needs n >= 2*10^1000000 (error 3/n); its quadratic gap c*d^2 with d=1e-1000000"
      " is below every sampling error at any physically meaningful n")
print("(4) J1 estimate (1): +1/(8n^2) on the designated score, plus the inputs' finite corrections (split curvature via |T-n^4F|<=3n^3)")
print("(5) finite sampling penalty c(D-8eta)^2/49 with eta=ceil(sqrt n)/n, error O(n^-1/2) + exp(-d^2/(8 eta))/2")
print("(6) J3.1 inversion penalty: exact for every n and every field (no correction)")
print("(7) E5/PR9 box rules other than S: identities and Mantel bounds valid for every finite triangle-free graph")
