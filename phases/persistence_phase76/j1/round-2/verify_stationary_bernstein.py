from sympy import symbols, Poly, Rational as F
from math import comb
E,S=symbols("E S")
B=F(".0437272942214410")
U=F(".185557")
def proof(d,H,i,n,N=14):
    s0,s1=d*i/n,d*(i+1)/n
    y0=(s0+s1)/2
    e0=(d-y0)/2
    a=(1-e0-y0)/2;b=a+y0
    u0=(b*b-a*a)*a*a/(2*(a*a+b*b))
    v=min(1,e0*a/u0)
    beta=max(0,H-a*b-v*u0)
    s=s0*E+s1*S
    e=(d*(E+S)-s)/2
    x=(1-e-s)/2;y=x+s;z=x*y
    w=x*x+y*y;g=y*y-x*x;u=g*x*x/2
    A=((1-4*e)*w+g*(4*x-2))*B-z*z*w/2-2*z**3*U
    p=(A+w*(beta*(H-z)-F(".000004"))-(1-v)*u*e*x)*w-(beta*w+v*u)**2/2
    return bern(p,N)
def bern(p,N):
    t=Poly(p,E,S).terms()
    assert all(l+k<=N for (l,k),c in t)
    return min(sum(c*F(comb(i,l)*comb(j,k),comb(N,l)*comb(N-l,k))
                   for (l,k),c in t if l<=i and k<=j)
               for i in range(N+1) for j in range(N-i+1))
for d,H,n in ((F(".105"),0,8),(F(".11"),F(".24"),11)):
    vals=[proof(d,H,i,n) for i in range(n)]
    print(d, H, [round(float(z)*1e6,5) for z in vals])

    assert min(vals)>0
x=F(".451")+F(".042")*E
y=F(".5")+F(".042")*S
e=1-x-y;z=x*y;w=x*x+y*y;g=y*y-x*x
p=F(".24")-z-e*e/4-F(".001")
bet=F(".27")*e
A=((1-4*e)*w+g*(2-4*y))*B-z*z*w/2-2*z**3*U
V=A+w*(bet*p-bet*bet/2-F(".000004"))+g*(p*x*x/2-e*x*z-F(".001")*(x*x+z))
print(float(bern(V,14)))
assert bern(V,14)>0

