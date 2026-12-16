"""Exact certificate for the coupled h,sigma part of comparison (9)."""
from fractions import Fraction as F
import json

if not __debug__:
    raise RuntimeError('assertions required')
C = F(833, 200)
lam = (2*C+1)/(4*C)
b = 4*C+F(5,2)-2*C*lam**2
c = 2*C*(2-lam)**2
zeta = F(127,100)
H0, H1, S = F(389,2000), F(1,4), F(409,10000)

def c1(h):
    return 2*C+F(1,2)-b*h

def phi(h, s):
    return -c1(h)*s+(c+2*zeta/h)*s*s

dh_margin = b-2*zeta*S/H0**2
ds_margin = c1(H1)-2*(c+2*zeta/H0)*S
assert b > 0 and c > 0 and dh_margin > 0 and ds_margin > 0
checks = strict = 0
for j in range(20):
    hl = H0+(H1-H0)*F(j,20)
    hu = H0+(H1-H0)*F(j+1,20)
    for k in range(40):
        sl, su = S*F(k,40), S*F(k+1,40)
        best = phi(hl,su)
        old = -c1(hl)*su+c*sl**2+2*zeta*sl**2/hu
        assert best >= old
        strict += best > old
        for u in (F(0),F(1,3),F(1)):
            for v in (F(0),F(2,3),F(1)):
                h, s = hl+u*(hu-hl), sl+v*(su-sl)
                assert phi(h,s) >= best
                # Exact differences certify signs without numerical derivatives.
                assert phi(h,s)-phi(hl,s) == (h-hl)*s*(b-2*zeta*s/(h*hl))
                assert phi(hl,s)-phi(hl,su) == (su-s)*(c1(hl)-(c+2*zeta/hl)*(s+su))
                checks += 1
assert phi(H0,0) == phi(H1,0) == 0
print('density_derivative_factor_lower', dh_margin)
print('negative_sigma_derivative_lower', ds_margin)
print(json.dumps(dict(rectangles=800, exact_point_and_identity_checks=checks,
                      strict_improvements=strict),sort_keys=True))
hl,hu,sl,su=F(1,5),F(201,1000),F(1,100),F(11,1000)
old=-c1(hl)*su+c*sl**2+2*zeta*sl**2/hu
print('example_corner_minus_separate_endpoints',phi(hl,su)-old)
print('PASS exact closed-cell corner certificate; no residual coverage claim')
