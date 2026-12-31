"""H50 exact outward endpoint checks. Decimals below are rationals."""
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("assertions required")

e, r = Q("1e-9"), Q('.00001001')
u, U, b, B = Q('.432'), Q('.433'), Q('.567'), Q('.568')
z, Z = u*b, U*B
S = (U**2+B**2)/2
assert Q('.244') < z < Z < Q('.25')
assert S/(1-2*r)**2 < Q('.256')
assert 2*Z*S < Q('.13')
assert B*Q('.001') < Q('.00057') < Q('.012') < Q('.036') < Q('.069') < u*Q('.16') < u/4
far = (Q('.012')-Q('.00057'))*(Q('.069')-Q('.036'))*(Q('.036')*(u-Q('.036'))-Q('.012')*Q('.569'))
assert far > Q("2e-6") > e*Z
assert U < B < B+e < Q('.569')
assert 2*r/(Q('.0005')-r) < Q('.041')
assert S/((1-2*r)**2*z) < Q('1.1')
mass = (B**2*(1-Q('.84')**2)+U**2*(1-Q('.999')**2))/2
cost = mass*(2/Q('.84')+2/Q('.999')-2)/(Q('.999')*(1-2*r)*z)
assert cost+Q('.041')*Q('1.1') < Q('.55')
print("H50 advance multiplier upper", cost+Q('.041')*Q('1.1'))
print("far imbalance debit lower", far)
# R9 inverse priority calculation is also replayed by the parent.
assert Q('.00003')*Q('.0001') > e
assert e*B/Q('.00003')+10**6*e < Q('.01')
assert Q('.01')+Q('.001') < Q('.8')
assert 12*u/4 > 1 and Q('.84')*b/4 > e
assert 72*U*Z < 8
assert 3*e/(u*(Q('.75')-12*e)**2) < Q('.001')
assert b*(Q('.20')-Q('.0001'))/2 > Q('.05')

# Withheld-cover test and the two disjoint weight allocations.
assert (Q('.42')*B*Q('.0001')+r*Z)/(u-Q('.42')) < Q('.0022')
assert Q('.42')/(u-Q('.42')) <= 36 and r*B < Q('.0022')
assert Q('.0022')*Q('.85') + 36*e/Q('.05') < Q('.0024')
assert Q('.0024')*Q('.85') + 36*e/Q('.05') < Q('.0024')
assert Q('.0022') + 36*e/(Q('.05')*Q('.005')) < Q('.0024')
assert Q('.42')*(Q('.83')-r) > Q('.345') and U-Q('.42') < Q('.05')
low = min(Q('.42')*j+b*(Q('.85')-Q('.85')**2/2-(j+Q('.005'))**2/2)-Q('.0024')-r
          for j in (Q('.2'),Q('.83')))
assert low > Q('.345') and Q('.054')*z > (Q('.256')+Q('.001'))*Q('.05')
assert B*Q('.205')+Q('.0024') < Q('.12') and b*Q('.295')-Q('.0024') > B-u
assert Q('.70')-r > Q('.69')
assert 4*2/Q('.69')*4*Q('.30')*Z < 3**2
assert Q('.84')*b*z/(2*Q('.2')) > Q('.256') and U*r/Q('.20') < Q(1,2)
assert (1-r)*u > Q('.42')
assert Q('.15')*Q('.05')/z+r < Q('.20') and (1-r)*u-Q('.15')-Q('.12') >= Q('.16')
assert Q('.16')*Q('.15')/2 > Q('.256')*Q('.20')**2+Q('.001')
assert Q('22.5')*r < Q('.0004') and 5*e+Q('.1') < Q('.2')
print("large withheld branch normalized price lower", low)
assert B+(Q('.2')*Q('.256')+Q('.001')*Q('.05'))/z < Q('.89')
assert Q('.13')*r+Q('.89')*e*Z < Q('.9')*far
assert u**2/2-Q('.0004')-8*e > Q('.0928')
for p, i, loss in ((Q('.025'),Q(1,4),Q('.003')),(Q('.05'),0,Q('.041'))):
    gap = Q('.0928')-Q('.256')*i-p-p**2/2
    assert gap > loss
    print("linear ratio", p, "mixed coefficient", u-p, "quadratic coefficient", gap)
print("PASS H50 price and completion inequalities")
