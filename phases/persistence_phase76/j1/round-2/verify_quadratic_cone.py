"""Exact rational checks for the row laws and numerical enclosures, not verification of PR 14."""
from fractions import Fraction as F

def evaluate(rows, diffuse, r):
    u = diffuse + sum(x*j for x,j in rows)
    Z = sum(x*x*j for x,j in rows)
    L = F(0)
    for x,j in sorted(rows, reverse=True):
        m=min(j,r)
        L+=x*m
        r-=m
    return (u,Z,L)

def laws(a,u,Z,r):
    cap=([(a,Z/a**2)],u-Z/a)
    one=([(Z/u,u**2/Z)],F(0))
    small=cap if r>=u/a else one
    if r>=u*u/Z:
        big=one
    elif a*a*r<=Z:
        big=cap
    else:
        # At the radical upper bound check squared identities separately.
        big=None
        assert r*Z<=min(u,a*r)**2 and r>0
    assert evaluate(*small,r)==(u,Z,Z*min(1/a,r/u))
    if big:
        U,V,L=evaluate(*big,r)
        assert U==u and V==Z and L**2==min(u*u,a*a*r*r,r*Z)
    return big is not None

n=rad=0
for i in range(1,9):
    a=F(i,17)
    for j in range(1,15):
        u=F(j,15)
        for k in range(1,13):
            Z=a*u*k/12
            for t in range(18):
                r=u/a*t/11
                n+=1
                rad+=not laws(a,u,Z,r)
                # Force the radical case by choice: r Z is a square, r in [Z/a²,u²/Z].
                x=(Z/u)+(a-Z/u)*t/17
                r=Z/(x*x)
                rows=([(x,r)], u-x*r)
                assert evaluate(*rows,r)==(u,Z,x*r)
                assert (x*r)**2==min(u*u,a*a*r*r,r*Z)
print('Row-law tests:',n,'grid points;',rad,'radical optima; plus',n,'radical witnesses.')

for a in [F('.4325840424700965'),F('.4325840424700966')]:
    c=1-2*a
    for K in [F('.469796085886'),F('.469796085887')]:
        assert F('.18945459619')<(K+c*c)/(2*(1+c)**2)<F('.18945459620')
        assert F('-.22789839628')<(c-K)/(1+K)<F('-.22789839627')
        assert F('-.41136862913')<-(c+K)/(1+K)<F('-.41136862912')
        for i in range(1001):
            d=-1+(1-c)*F(i,1000)
            r=max((1+d)/(1-c),-c*d/(K+c*c))
            u=-d-c*r
            L=(u+r-1)/2
            assert 0<=L<=min(u,a*r)
            assert 1==u+r-2*L
            assert 0<=u<=1
print('Density and tilt checks: OK. Analytic dependencies are not tested.')

