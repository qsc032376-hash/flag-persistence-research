"""Exact new calculations only. Python standard library. Does not verify the upstream analytical inputs."""
from fractions import Fraction as F

def primitive(z): return z*z/2-z**3/3
def second(z): return z**3/3-z**4/2+z**5/5
p=F(3,4)
g=F(3,16)
assert primitive(p)==p*g and p*(1-p)==g
assert (g,F(-1,2),F(1,3))==(p*p/3,-2*p/3,F(1,3))
J=p*g*g+second(F(1))-second(p)
assert J==F(229,7680)
lo=F('.4325840424700965')
hi=F('.4325840424700966')
def coeff(a):
    k=2/(a*(1-a))
    assert g/k<a
    return k*a*a/2+a/6-J/(2*k)
# a/(1-a)+a/6-J*a*(1-a)/4 has derivative at least 1+1/6-J/4 > 0
assert F('.83264314532')<coeff(lo)<coeff(hi)<F('.83264314533')
assert 27*F('.16024224802')**2<coeff(lo)**2<coeff(hi)**2<27*F('.16024224804')**2
print('pooled square',J,'loss/t^3',float(coeff(lo)))
a=lo
k=2/(a*(1-a))
def verify(n):
    # Pool the exact cell means without supplying the split point.
    vals=[n*(primitive(F(i+1,n))-primitive(F(i,n))) for i in range(n)]
    blocks=[]
    for z in vals:
        blocks.append((z,1))
        while len(blocks)>1:
            z1,c1=blocks[-2];z2,c2=blocks[-1]
            if z1*c2>=z2*c1:break
            blocks[-2:]=[(z1+z2,c1+c2)]
    assert blocks[0]==(g*n*p,n*p)
    mean=[z/c for z,c in blocks for _ in range(c)]
    assert mean==[g]*(3*n//4)+vals[3*n//4:]
    C=[a-z/k for z in mean]
    assert 0<C[0]<=C[-1]<=a
    ordinary=sum(c*z for c,z in zip(C,vals))/n
    # Integrate each burst of A contacts in reference rank order.
    contact=F(0)
    old=F(0)
    for i,c in enumerate(C+[a]):
        s=F(i,n)
        contact+=a*s*(c-old)+(1-s)*(c*c-old*old)/2
        old=c
    assert contact==a*a/2+sum((a-c)**2 for c in C)/(2*n)
    loss=ordinary+k*contact
    assert loss==k*a*a/2+a/6-sum(z*z for z in mean)/(2*k*n)
    assert 0<loss-coeff(a)<1/(2*k*n*n)
    print('grid',n,'loss/t^3',float(loss),'excess',float(loss-coeff(a)))
    return loss
v=[verify(n) for n in (8,32,128,512,2048)]
assert all(x>y for x,y in zip(v,v[1:]))
print('PASS')
