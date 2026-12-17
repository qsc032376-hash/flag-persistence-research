from fractions import Fraction as F
s,l,Y,Yplus,h=map(F,(".422",".078",".515",".49",".25"))
assert (1-F(".234")/s)/2>F(".22")
assert 1/F(".22")/s<11
assert 2/(Y-l)<5
assert 22+2*l*22/s<31 and 1/s<31 and 31*F(".075")>1
assert 31*h/(2*s)<10
assert h/(2*s*Y*Yplus)+10/Y+1/(2*s)<23
assert (F(".075")+2*F(".578")+2*F(".079"))**2<8*F(".2439")
print("moment-face stability: exact constants 10 and 34 verified")

from itertools import product
from math import isqrt
def trial(w, E, s):
    H=sum(w[i]*w[j] for i,j in E)
    f=[sum(w[j] if i==k else w[k] if i==j else 0 for k,j in E) for i in range(len(w))]
    sigma=H-sum(wi*fi**2 for wi,fi in zip(w,f))
    hstar=F(".4326")*(1-F(".4326"))
    assert abs(H-hstar)+sigma<=F(".0015")
    assert s*(1-s)<=H
    # Extreme fixed-mass cuts. Pairwise transfers maximize a convex quadratic.
    max_cross=F(0)
    for k in range(len(w)):
        ii=[i for i in range(len(w)) if i!=k]
        for mask in product((0,1), repeat=len(ii)):
            a=[F(0)]*len(w)
            for i,b in zip(ii,mask): a[i]=w[i]*b
            a[k]=s-sum(a)
            if 0<=a[k]<=w[k]:
                max_cross=max(max_cross,sum(a[i]*(w[j]-a[j])+a[j]*(w[i]-a[i]) for i,j in E))
    # Unrestricted sizes and isolates. Minimization in each class has an
    # affine part and nonnegative same-cell left×right term; pure assignments suffice.
    best=H
    for v in product((0,1,2), repeat=len(w)):
        p=sum(wi for wi,c in zip(w,v) if c==1)
        q=sum(wi for wi,c in zip(w,v) if c==2)
        c=sum(w[i]*w[j] for i,j in E if {v[i],v[j]}=={1,2})
        best=min(best,H+p*q-2*c)
    S=1-sigma/H
    r=S*S-4*H
    scale=10**22
    sq_hi=F(isqrt(r.numerator*scale**2//r.denominator)+1,scale)
    eps_lo=2*max_cross-s*(S+sq_hi)
    assert best==0 or (eps_lo>=0 and best<=10*eps_lo)
    print("rounded root lower gap",float(eps_lo),"exact biclique+isolates edit",float(best))
trial(list(map(F,(".437",".562",".001"))),[(0,1)],F(".4326"))
trial(list(map(F,(".437",".562",".001"))),[(0,1),(0,2)],F(".4326"))
trial(list(map(F,(".437",".561",".0005",".0015"))),[(0,1),(0,2),(1,3)],F(".4326"))
trial(list(map(F,(".43",".56",".007",".001",".002"))),[(0,1),(1,2),(0,4),(2,4),(2,3)],F(".422"))
print("independent exact template cut checks passed")

assert F(".91")**4*F(".64")**2/7 > F(".046")*F("6.08")*F(".36")**2+F(".00101")
assert F("6.06")+(1+F(".01")**3)*F(".09")**2 < F("6.08")
assert F(".136")/(2*F(".432")*F(".567"))<F(".28")
assert 2*34/(F(".01")*F(".432"))<16000
assert F(".28")*(1+F("1e-6"))+F(".016")<F(".36")
assert F(".01")/(1-F(".004")/F(".432"))<F(".02")
print("stationary moment-face exclusion constants passed")
