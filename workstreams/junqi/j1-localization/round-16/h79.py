"""Exact independent Hall / shared-anchor omission controls, stdlib."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

def subsets(xs):
    return [tuple(x for x, take in zip(xs, bits) if take)
            for bits in product((0, 1), repeat=len(xs))]

def mass(xs, w):
    return sum((w[x] for x in xs), F(0))

def caps(P, Q, edges, w):
    H = sum((w[p]*w[q] for p in P for q in Q if (p,q) not in edges), F(0))
    a = max((mass([q for q in Q if (p,q) not in edges],w)
             for p in P if w[p]), default=F(0))
    d = max((mass([p for p in P if (p,q) not in edges],w)
             for q in Q if w[q]), default=F(0))
    return H,a,d

def S(P,Q,a,d,H,z):
    return max(0, min(P,d,z)-Q+min(a,Q), min(P,z)-Q)

def L(P,Q,a,d,H,z):
    return P-Q+(0 if z>=d else min(a,H/z,Q))

def independent_def(P1,P2,Q1,Q2,edges,w):
    e0=d0=F(0)
    for X in subsets(P1):
        for Y in subsets(P2):
            N1=[q for q in Q1 if any((p,q) in edges for p in X)]
            N2=[q for q in Q2 if any((p,q) in edges for p in Y)]
            val=mass(X+Y,w)-mass(N1+N2,w)
            d0=max(d0,val)
            if not any((p,q) in edges for p in X for q in Y):
                e0=max(e0,val)
    return e0,d0

def cover_min(vertices, edges, w):
    # Independent oracle: exact enumeration of genuine weighted covers.
    return min(mass(S,w) for S in subsets(vertices)
               if all(a in S or b in S for a,b in edges))

def check(P1,P2,Q1,Q2,edges,w):
    A,D,B,E=map(lambda xs:mass(xs,w),(P1,P2,Q1,Q2))
    H1,a1,d1=caps(P1,Q1,edges,w)
    H2,a2,d2=caps(P2,Q2,edges,w)
    H0,a0,d0=caps(P1,P2,edges,w)
    S1=lambda z:S(A,B,a1,d1,H1,z)
    S2=lambda z:S(D,E,a2,d2,H2,z)
    e,d=independent_def(P1,P2,Q1,Q2,edges,w)
    assert e==A+D-cover_min(P1+P2+Q1+Q2,edges,w)
    Kcap=max(S1(A),S2(D),S1(d0)+S2(a0))
    assert e<=Kcap and e<=S1(A)+S2(D)
    for z1 in (F(1,9),F(1,2),F(1)):
        z2=max(F(1,9),H0/z1)
        K=max(S1(z1)+S2(z2),
              L(A,B,a1,d1,H1,z1)+S2(min(z2,a0)),
              S1(min(z1,d0))+L(D,E,a2,d2,H2,z2),
              S1(A),S2(D),0)
        assert e<=K
    # Verify explicit product transportation individually, with actual
    # capacity incidence not a mere matching algorithm output.
    M=F(0)
    for P,Q,p,q,H in ((P1,Q1,A,B,H1),(P2,Q2,D,E,H2)):
        G={(i,j):w[i]*w[j]/max(p,q) for i in P for j in Q
           if (i,j) in edges and max(p,q)>0}
        for i in P: assert sum(v for (a,b),v in G.items() if a==i)<=w[i]
        for j in Q: assert sum(v for (a,b),v in G.items() if b==j)<=w[j]
        m=sum(G.values(),F(0))
        assert m==(min(p,q)-H/max(p,q) if max(p,q) else 0)
        M+=m
    assert e<=A+D-M
    return e,d,Kcap

P1=(0,1);P2=(2,3);Q1=(4,5);Q2=(6,7)
allowed=list(product(P1,Q1))+list(product(P2,Q2))+list(product(P1,P2))
rng=Random(79016)
for k in range(600):
    w={v:F(rng.randrange(1,10), 10) for v in range(8)}
    edges={p for p in allowed if rng.randrange(4)!=0}
    check(P1,P2,Q1,Q2,edges,w)
# sharp exact normalized control
w={0:F(1,10),2:F(1,10),4:F(9,100),6:F(9,100)}
e,d,K=check((0,),(2,),(4,),(6,),{(0,4),(2,6),(0,2)},w)
assert e==K==F(1,100) and d==F(1,50)
assert F(3,200)-K==F(1,200)
print("PASS 600 exact weighted incidence laws, exhaustive independent covers, threshold and product transport")
print("sharp gap",e,"ordinary",d,"certified target margin",F(3,200)-K)
