from fractions import Fraction as F
from math import comb

for r in (1,2,10,100):
    a,b,c,e=(25*r,487*r,r,487*r)
    n=a+b+c+e;h=a*b+c*(b+e);p=a+c;q=b+e
    low=comb(h+1,2)+a*b*(b*e+comb(e,2))
    high=comb(p*q+1,2)+p*comb(q,3)+q*comb(p,3)
    diff=F(487*r*r*(1111246*r*r+119475*r-283),6)
    assert low-high==diff>0
    alt=comb((a+b)*(c+e)+1,2)-h*comb(n,2)
    assert alt==24639510368*r**4+6574500*r**3+124928*r**2>0
    print(r,low,high,low-high,alt)
a,b,c,e=25,487,1,487
h=a*b+c*(b+e);p=a+c;q=b+e
lo=F(h*h,2)+a*b*(b*e+F(e*e,2))
hi=F((p*q)**2,2)+F(p*q**3+q*p**3,6)
gap=(lo-hi)/1000**4
assert gap==F(270588401,3000000000000)>0
print('limiting gap:',gap,float(gap))
print('all arithmetic assertions passed')
