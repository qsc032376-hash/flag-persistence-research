"""Exact primal/dual barrier and full-comparison obstruction; no search required."""
from fractions import Fraction as F
import json

assert __debug__, 'assertions required'
C = F(833, 200)
lam = (2*C+1)/(4*C)
A = F(1, 2)+2*C*lam**2
h, sig = F(6, 25), F(3, 625)
W = sig*(h-sig)

# A feasible point of the coupled scalar relaxation. sqrt(h*R)=h*t.
t = F(2817, 10**6)
R = h*t*t
T = W-R
d = lam*T+2*sig**2-h*t
assert 0 < R < W and d > 0
L = d*d/T
assert h*R == (h*t)**2 and T*L == d*d
assert lam*W+2*sig**2 == lam*R+h*t+d
upper = A*R+2*C*L
u, v = F(178), F(50)
scale = max((lam+u-1/(4*v))/A, v/(2*C))
lower = ((lam-1/(4*v))*W+2*sig**2-h/(4*u))/scale
assert 0 < lower <= upper < F(6, 10**6)
assert upper-lower < F(1, 10**7)

# Independent exact moments of the actual weighted biclique with isolates.
weights = [F(12,25), F(1,2), F(1,50)]
f = [F(1,2), F(12,25), F(0)]
mean = lambda x: sum((a*b for a,b in zip(weights,x)), F(0))
kf = [h,h,F(0)]
i = [h-x for x in kf]
D = [f[j]*(1-f[j])-kf[j] for j in range(3)]
assert mean(f)/2 == h and mean(i) == sig and mean(D) == 2*sig
variance = mean([x*x for x in f])-(2*h)**2
assert variance == h-4*h*h-sig == sig
actualR = mean([x*(h-x) for x in i])
actualL = mean([(D[j]-2*sig-lam*(i[j]-sig))**2 for j in range(3)])
actualP = A*actualR+2*C*actualL
I = mean([D[j]*abs(1-2*f[j]) for j in range(3)])
assert actualR == 0 and actualP == F(2254719,664062500)
assert I == 2*sig*sig/h
assert actualP > 500*upper

# Source bracket for alpha_*; used as an explicit upstream input.
alo, ahi = F(432584,10**6), F(432585,10**6)
g = lambda x: x*(1-x)
supper = h-alo*alo  # explicit prescribed cut: a inside the .48 side
assert 0 < g(alo)-h and supper < F(53,1000)
assert sig > supper*supper/5 and sig < F(40875,10**6)
assert h > F(389,2000) and variance > F(5,10**9)
mu = F(1,4)-h-sig
# Both sqrt(mu) and gamma lie in [0,.1], so their difference <= .1.
assert 0 <= mu <= F(1,100)
assert 0 <= F(1,2)-ahi <= F(1,2)-alo <= F(1,10)
assert 0 < supper-3*sig <= g(F(1,10))
# Therefore BOTH terms defining m in comparison (9) are <= .1.
b = 4*C+F(5,2)-2*C*lam**2
c = 2*C*(2-lam)**2
rhs_upper = F(529,2500)*F(1,10)**2-(2*C+F(1,2)-b*h)*sig+c*sig**2+actualP+F(127,100)*I
assert rhs_upper == -F(670631,39062500) < -F(17,1000)
print(json.dumps({'coupled_primal_R':str(R), 'coupled_primal_L':str(L),
                  'scalar_infimum_lower':str(lower), 'scalar_infimum_upper':str(upper),
                  'bracket_width':str(upper-lower), 'actual_P':str(actualP),
                  'comparison_9_rhs_upper':str(rhs_upper)}, sort_keys=True))
print('PASS exact feasible primal, universal dual, width < 1e-7, actual template moments')
print('PASS comparison (9) RHS < -17/1000 even with exact P and I; alpha bracket is upstream')
print('Known excluded family: obstruction to this sufficient test, not to the conjecture')
