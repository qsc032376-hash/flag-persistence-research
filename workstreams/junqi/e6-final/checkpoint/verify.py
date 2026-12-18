"""Endpoint checks for the late-hole necessary condition, exact fractions."""
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("enable assertions")
h, H = Q('.24007'), Q('.24013')
sig = Q('.007576368')
i = Q('.001016')
a = Q('.45179')
b = 1-a
V = h-sig-4*h*h
assert 2*h*(1-2*a) > 2*i
assert 4*(h*(1-2*a)-i)**2 > V
assert a*b-H > Q('.007545')
D = Q('.007545')
C = Q('.671')
assert C**2 > Q(8,9)*(a*a+b*b)
L = Q(79,6)*(a*a+b*b)+(a*a+b*b)*(b/a+a/b)/2
assert L < Q('7.2')
split = (a-Q('.433'))**2/5
for count, holes, root in [('0','.000010','.03188'),
                           ('.001','.000005','.04490'),
                           ('.0015','.000002','.05016'),
                           ('.0019','0','.05400')]:
    w, m, u = map(Q, (count, holes, root))
    assert (1-h*4)/2+w < (a*a+b*b)/2
    assert u*u >= i+w
    gap = split+D*D/2-i*i/2+(D-i)*w-C*(i+w)*u-Q('7.2')*m
    assert gap > Q('.000003')
    print('clock',w,'residual cap',m,'certified loss >=',gap)
