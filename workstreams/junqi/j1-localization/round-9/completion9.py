"""H44 / H45. Rational majorants, using independent worst ends unless stated."""
from fractions import Fraction as Q
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("assertions required")

e = Q("1e-9")
u, U, b, B = Q('.432'), Q('.433'), Q('.567'), Q('.568')
h, S = u*b, Q('.256')
assert (U**2+B**2)/2 < S and h > Q('.244')
assert B+(Q('.20')*S+Q('.002')*Q('.05'))/h < Q('.9')
x = Q('.0001')
assert (e+Q('.86')*b)/b < Q('.861')
assert b**2*Q('.861')*Q('.139')-3*U**2/16 > Q('.003')
inv = Q('.003')/100
assert x*inv > e
assert B*(Q('.85')**2/2+Q('.85')*x+Q('.15')) < Q('.291')

amin = Q('.4319')
assert u*(1-x) > amin and B/amin < 2
assert b*(Q('.20')-x)/2 > Q('.05')
assert Q('.054')*h > (S+Q('.002'))*Q('.05')
assert U-Q('.42') < Q('.05')
assert Q('.42')*Q('.83') > Q('.345')
gap = amin-Q('.42')
assert B*U*x/gap < Q('.0021') and U/gap < 37
err = 37*e/Q('.05')
tol = Q('.0024')
assert Q('.0021')+err/Q('.005') < tol
assert tol*Q('.85')+err < tol


def low_price(l):
    return Q('.42')*l+b*(Q('.85')-Q('.85')**2/2-(l+Q('.005'))**2/2)-tol


low = min(map(low_price, (Q('.20'), Q('.83'))))
assert low > Q('.345')
assert B*Q('.205')+tol < Q('.12')
assert B*Q('.705')+tol < Q('.41') < amin
assert Q('.84')*b*h/2 > Q('.20')*S
assert Q('.15')*Q('.05') < Q('.20')*h
assert u-Q('.15')-Q('.12') >= Q('.162')
assert Q('.162')*Q('.15') > S*Q('.20')**2+Q('.002')
print("H45 forbidden rectangle and spoke orientation bounds OK")
print("two endpoint lower bound for K_z/h0 =", low)

assert (u-Q('.01')*B)**2 > Q('.30')*Q('.25')
assert Q('.101') < u/4 and Q('.099') < b/4
assert Q('.99')*(b-Q('.1'))-Q('1.01')*U > Q('.01')
assert Q('.099')*(b-Q('.099'))-3*U**2/16 > Q('.01')*B
assert Q('.01')**3 == Q("1e-6")
assert e*(B+2*U)/inv + 10**6*e + Q('.001') < Q('.9')
assert e/Q('.05') < Q('.9') and Q('.9')*u*6/2 > 1
assert 18*U**2*B < 2
assert 3*e/(u*(Q('.75')-6*e)**2) < Q('.001')
assert u**2/2-2*e > Q('.0933')
assert Q('.0933')-S/4-Q('.025')-Q('.025')**2/2 > Q('.003')
assert Q('.0933')-Q('.05')-Q('.05')**2/2 > Q('.042')
assert Q('1.025')*e < Q('.001')
print("H45 integrated charges and both linear domains OK")

curv = Path(__file__).resolve().parents[2]/"effective-local-radius"/"curvature_certificate.json"
cert = json.loads(curv.read_text())
a0, a1 = map(Q, cert["alpha_star"])
k0, k1 = map(Q, cert["K"])
band = cert["split_bands"]["working_window"]
assert Q(band["left_split"][1]) <= u <= a0-e < a1 <= U <= Q(band["right_split"][0])
assert b <= 1-a1 < 1-a0 <= B
assert Q(band["split_cubic_remainder_abs_coefficient"][1]) < Q('.254')
assert e+Q('.05') < Q('.75')*b
assert U/6+U*(U+e*(1+e)**2/2) < Q('.27')
assert Q('.254')+U+2 < Q('2.70')
assert Q('.1')*Q('22.7') == 2+Q('.27')
scale = 10**12
print("H44 quadratic gap x 10^12, outward integers", (scale*(k0+a0**2))//2,
      -((-scale*(k1+a1**2))//2))
print("H44 spoke promotion, Taylor remainder and near equality OK")
