"""L7-L10 exact scalars."""
from fractions import Fraction as F
if not __debug__:
    raise RuntimeError('enable assertions')
G=F('.0437272942214410')-F(7411741102959366727,169500000000000000000)
assert G>F('2e-7')
print('L7 gap',G,'excess',G-F('2e-7'))
for k,c in [(F('.005'),F('7.08')),(F('.007'),6)]:
    assert 4*k*c*c>=1
    print('L8 k, c, 4kc^2',k,c,4*k*c*c)
h=F(12789,62500)
s=F(10213539,312500000)
m=h-4*h*h
upper=min(F('.040875'),m-F('5e-9'))
assert 0<s<upper and h>F('.1997')
print('L9 total',m,'strict upper',upper,'slack',upper-s)
b=F('.58')
x,y=F('.82')*b,F('.86')*b
assert 0<x<y<b<x+y
print('L10 individual and sharp endpoints',x,y,x+y-b,x,'independent',x*y/b)
