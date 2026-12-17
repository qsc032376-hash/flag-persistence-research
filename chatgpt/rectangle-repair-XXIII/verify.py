from fractions import Fraction as F
# Phase XXII numeric certificate, independently re-executed.
d=F(1,2000000); tau=F(1,700); c=F(50071,100000); w=c*4*d/tau
r=F(141421356,100000000)
assert r*r<2 and (c-F(1,2))**2>d
U22=F(1,32)+(d+w)/4+(F(1,4)+d)*(d+w+tau)+(2*c)**4*(F(23,32)-r/2)
assert U22==F(95522405583297279266758487,2187500000000000000000000000)
p=F(7,16); q=1-p; k=F(1,2)
B0=(p*q)**2/2+p*(q*k*k/2-k**3/3)+(q-k)*p**3/6
assert B0==F(2863,65536)
assert B0-U22>F(18,10**6)
# Phase XXIII threshold averaging and cut repair.
d=F(6,10**6); s=F(1,400); a=F(1,2)-s; z=4*d/a
assert s*s>d and F(35,10000)**2>2*d
I=z*F(35,10000)+z*z/4; e=d+I
assert s*s>e
# g(t)=3/16 before 3/4, t(1-t) afterwards.
# J=2*int_0^1 (1-t)*g(t)dt.
J=2*(F(3,16)*(F(3,4)-F(3,4)**2/2)+(F(1,2)-F(2,3)+F(1,4))-(F(3,4)**2/2-2*F(3,4)**3/3+F(3,4)**4/4))
assert J==F(283,1536)
A=F(1,4)+d; C=(F(1,2)+s)/4; K=J*(1+s)/4; M=F(358,1000)
assert M*M>K*K+4*A*C
U=F(1,32)+J/16+I/2+M*s
assert U==F(16598350794187,380169600000000)
assert B0-U>F(25,10**6)
# Independent lower-density exclusion, using the audited static envelope.
u=F(5,4); h=F(387,2000); T=(u**4-u*u+2*u)/(2*(1+u*u)**2)
R=(3*u**7+11*u**5-43*u**3+48*u**2-3*u)/(96*(1+u*u)**4)
x=1/u
# Alternating partial sum ending at a positive term is an upper bound.
ar=sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(41))
assert h<T
Ulow=h*T-h*h/2+ar/32-R
assert B0-Ulow>F(25,10**6)
for label,value in [('U22',U22),('B0',B0),('U23',U),('gap23',B0-U),('Ulow',Ulow),('gap_low',B0-Ulow)]:
    print(label, format(float(value),'.15f'))
print('PASS: exact rational inequalities; not a Lean verification')
