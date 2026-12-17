from fractions import Fraction as F

d=F(1,2000000); tau=F(1,700); s=F(71,100000)
c=F(1,2)+s; z=4*d/tau; w=c*z
r=F(141421356,100000000)
assert s*s>d and r*r<2
I=F(23,32)-r/2
U=F(1,32)+(d+w)/4+(F(1,4)+d)*(d+w+tau)+(2*c)**4*I
assert U==F(95522405583297279266758487,2187500000000000000000000000)
assert U<F(43668,1000000)
p=F(7,16); q=1-p; k=F(1,2)
assert 0<k<q
B=(p*q)**2/2+p*(q*k*k/2-k**3/3)+(q-k)*p**3/6
assert B==F(2863,65536)
assert B-U>F(18,1000000)
print('U =',U, float(U))
print('B =',B,float(B))
print('Gap =',B-U,float(B-U))
print('PASS: exact rational parameter certificate; analytic derivation not machine-checked')
