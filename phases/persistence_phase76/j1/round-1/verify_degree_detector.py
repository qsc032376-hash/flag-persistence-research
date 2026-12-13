"""Exact scalar replay of DEGREE_DETECTOR.md, not of the external score theorems."""
from fractions import Fraction as Q

alo, ahi = Q('.432'), Q('.433')
blo, ghi = 1-ahi, 1-2*alo
eps = rho = Q('.0025')
def poly(a, t):
    b, g, u = 1-a, 1-2*a, 1-t
    return t**4*(4*t-3)*(b+(8*b-g)*u+(42*b-8*g)*u**2+(188*b-42*g)*u**3)
def remainder(a,t):
    b, g, u = 1-a, 1-2*a, 1-t
    return u**4*(a+(4*a+g)*t+(10*a+4*g)*t**2+(20*a+10*g)*t**3+4*(188*b-42*g)*t**4)
# Identity has bidegree at most (1,8) in a and t; a 2 by 9 grid certifies it.
for a in (alo, ahi):
    for i in range(-4,5):
        t=Q(i,3)
        assert a+(1-2*a)*t == poly(a,t)+remainder(a,t)
c3 = 188*blo-42*ghi
assert 8*blo-ghi>0 and 42*blo-8*ghi>0 and c3>0
assert 2*Q(3,4)**3*c3 >=84
assert 4*Q(3,4)**4*c3 >=120
assert (ghi/rho)**4/84<110000
assert 2*(alo-rho-Q('.2')-eps) > ahi+rho
assert alo-rho-eps >=Q('.427')
assert (2*rho+eps)/(alo-rho-eps)<Q('.02')
assert (ahi+rho)/(1-eps) < Q('.5')
assert 2+1/Q('.427')<5
assert Q('.01')/4<=eps
gap=(1-eps)**4*Q('.99')**2/7-Q('.005')
assert gap>Q('.13')
print('PASS: exact degree-eight polynomial identity and all rational margins')
print('Guaranteed gap coefficient:',gap)
# Test exact h, two-well and polynomial statistics on both example families.
for k in (4,8,16,32):
    a=Q('.43258')
    b,g,r=1-a,1-2*a,Q(1,2**k)
    s=g*r
    for conc in [False,True]:
        law=[(a-r,b),(r,a),(b,a-s/b)] if conc else [(a,b-s/a),(b,a-s/b)]
        h=sum(w*f for w,f in law)/2
        assert h==a*b-s
        L=h-sum(w*poly(a,(f-a)/g) for w,f in law)
        M=sum(w*((f-a)*(f-b))**4 for w,f in law)
        assert L>0 and M>0
        if conc: assert L>=a*r
        print('r=2^-%d %s L/s^%s=%.8g M/s^4=%.8g'%(k,'concentrated' if conc else 'diffuse',1 if conc else 4,float(L/s**(1 if conc else 4)),float(M/s**4)))
