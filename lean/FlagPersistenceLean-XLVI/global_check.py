from fractions import Fraction as F
from certify import env
R=10**12
D=list(map(F,['.00350','.00354','.00358','.00360','.00361']))
A=F(130321,20000000000)
late=[9407391,6284913,1341207,349264,10102]
h=F(1,4)-D[3]
early=F(0)
for i in range(300):
    a,_=env(1+F(i,10000));b,E=env(1+F(i+1,10000))
    early+=(b-a)*max(0,E-h)
early_lo=early.numerator*R//early.denominator
assert early_lo==30782
for i,v in enumerate(late):
    lower=F(v,R)+(D[i-1]**2/2 if i else 0)+(F(early_lo,R) if i==4 else 0)
    assert lower>A
    print('case',i+1,'lower deficit',str(lower),float(lower))
assert D[-1]**2/2==A
print('early floor',early_lo,'target',A,'all cases pass')
