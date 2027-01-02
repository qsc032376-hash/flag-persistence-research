#!/usr/bin/env python3
"""Exact arithmetic controls for the A3 fractional-prefix transfer."""
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random


def rectangle(W,w,x,y):
    return sum(W[i][j]*w[i]*w[j]*x[i]*y[j]
               for i in range(len(w)) for j in range(len(w)))


def cut_norm(Z,w):
    sets=list(product((0,1),repeat=len(w)))
    return max(abs(rectangle(Z,w,x,y)) for x in sets for y in sets)


def actual_cut(W,w,x):
    ones=[1]*len(w);y=[1-v for v in x]
    a=sum(v*z for v,z in zip(w,x));b=1-a
    score=rectangle(W,w,ones,ones)/2+a*b-2*rectangle(W,w,x,y)
    mm=a*b-rectangle(W,w,x,y)
    ii=(rectangle(W,w,x,x)+rectangle(W,w,y,y))/2
    assert score==mm+ii
    return score


def kernel_pair(rng,n):
    A=[[Q(0)]*n for _ in range(n)]
    for i in range(n):
        for j in range(i,n):
            A[i][j]=A[j][i]=Q(rng.randrange(5),4)
    return A


def continuity():
    rng=Random(301)
    w=[Q(1,7),Q(2,7),Q(4,7)]
    n=len(w)
    grid=list(product((Q(0),Q(1,4),Q(1,2),Q(3,4),Q(1)),repeat=n))
    checked=groups=0
    for _ in range(100):
        U=kernel_pair(rng,n);W=kernel_pair(rng,n)
        Z=[[U[i][j]-W[i][j] for j in range(n)] for i in range(n)]
        norm=cut_norm(Z,w)
        bymass={}
        for x in grid:
            y=[1-v for v in x]
            a=sum(v*z for v,z in zip(w,x))
            dU=actual_cut(U,w,x);dW=actual_cut(W,w,x)
            four=(rectangle(Z,w,x,x)+rectangle(Z,w,y,y)
                  -rectangle(Z,w,x,y)-rectangle(Z,w,y,x))/2
            assert dU-dW==four
            assert abs(dU-dW)<=2*norm
            old=bymass.get(a,(dU,dW))
            bymass[a]=(min(old[0],dU),min(old[1],dW))
            checked+=1
        assert all(abs(dU-dW)<=2*norm for dU,dW in bymass.values())
        groups+=len(bymass)
    print("four-rectangle continuity fixed fractional cuts",checked,
          "prescribed-mass minima",groups)


def support_bounds():
    rng=Random(302)
    w=[Q(1,4)]*4
    n=len(w)
    pairs=list(combinations(range(n),2))
    grid=list(product((Q(0),Q(1,2),Q(1)),repeat=n))
    count=masks=0
    for bits in range(1<<len(pairs)):
        support={e for i,e in enumerate(pairs) if bits>>i&1}
        if any(all(e in support for e in combinations(t,2))
               for t in combinations(range(n),3)):continue
        masks+=1
        S=[[Q(int(tuple(sorted((i,j))) in support)) for j in range(n)] for i in range(n)]
        W=[[Q(0)]*n for _ in range(n)]
        for i,j in support:
            W[i][j]=W[j][i]=Q(rng.randrange(1,5),4)
        T=[[S[i][j]-W[i][j] for j in range(n)] for i in range(n)]
        mu=rectangle(T,w,[1]*n,[1]*n)/2
        for x in grid:
            y=[1-v for v in x]
            a=sum(v*z for v,z in zip(w,x));b=1-a
            if not a or not b:continue
            m=a*b-rectangle(W,w,x,y)
            IA=rectangle(S,w,x,x)/2;IB=rectangle(S,w,y,y)/2
            assert b*IA<=a*m and a*IB<=b*m
            DW=actual_cut(W,w,x);DS=actual_cut(S,w,x)
            assert DW-DS==rectangle(T,w,x,y)-(rectangle(T,w,x,x)+rectangle(T,w,y,y))/2
            assert abs(DW-DS)<=mu
            cap=(1+a/b+b/a)*m
            assert DS<=cap and mu<=cap
            count+=1
    print("triangle-free weighted support masks",masks,"actual fractional cut tests",count)


def weighted_family():
    tests=0
    for a,x,r,theta in [
        (Q(2,5),Q(1,50),Q(1,100),Q(1,2)),
        (Q(43,100),Q(1,100),Q(1,50),Q(1,3)),
        (Q(43,100),Q(1,200),Q(1,200),Q(3,4)),
    ]:
        A=a+x;B=1-A
        assert B-theta*r>A>a and B-r>a and A/2<a
        mu=A*theta*r
        # For exact controls choose a grid containing all relevant class masses.
        from math import lcm
        n=lcm(a.denominator,A.denominator,B.denominator,r.denominator)
        k=int(a*n);mA=int(A*n);mB=int((B-r)*n);mR=int(r*n)
        best=Q(0)
        for ip in range(min(k,mA)+1):
            for iz in range(min(mR,k-ip)+1):
                iq=k-ip-iz
                if not 0<=iq<=mB:continue
                p=Q(ip,n);q=Q(iq,n);z=Q(iz,n)
                L=p*(B-theta*r)+(A-2*p)*(q+(1-theta)*z)
                assert L<=a*(B-theta*r)
                # Independent direct cross original calculation.
                value=p*(B-r-q)+(A-p)*q+(1-theta)*(p*(r-z)+(A-p)*z)
                assert L==value
                best=max(best,L);tests+=1
        assert best==a*(B-theta*r)
        h=A*(B-theta*r)
        exact=h+a*(1-a)-2*best
        DS=A*B+a*(1-a)-2*a*B
        assert DS==x-x*x
        assert exact==DS+mu-2*x*theta*r
        assert DS<exact<DS+mu
        print("weighted skew case",a,x,"missing support",mu,"actual edit",exact)
    K=Q("0.4697960858865")
    a=Q("0.43258404247009655");theta=Q(1,2)
    c=K/(2*(1+K))
    assert Q("0.1598167563505")<c<Q("0.1598167563508")
    degraded=c/(1+2*c)
    assert Q("0.121106924620")<degraded<Q("0.121106924623")
    for exponent in (4,8,12,16):
        x=Q(1,10**exponent);A=a+x
        mu=K*x;r=mu/(theta*A)
        D=x-x*x+mu-2*x*theta*r
        leading=K*x*x/2+mu*mu/2
        survival=mu*r*r/2
        # Test scalar convergence of the quadratic leading ratio and
        # its explicit cubic survival allowance, not Taylor F itself.
        assert abs(leading/(D*D)-c)<10*x
        assert survival/(D*D)<10*x
    print("mixed skew-cut cases",tests,"curvature and survival scalar controls",4)


def diagonal():
    c=Q("0.1598")
    for k in range(2,21):
        d=Q(1,10**k)
        error=d**3
        # Realizing binary edit/score error at most d^3 each.
        # Certified fractional deficit divided by d^2 from the
        # binary inequality is c(1-d^2)^2-d (using nonnegative c).
        transferred=c*(d-error)**2-error
        assert transferred/(d*d)==c*(1-d*d)**2-d
        assert abs(transferred/(d*d)-c)<=2*d
    print("diagonal error controls",19)


if __name__=="__main__":
    continuity()
    support_bounds()
    weighted_family()
    diagonal()
