"""Exact bookkeeping on finite proper prefixes; continuum formulas in H89."""
from fractions import Fraction as F
from itertools import combinations,product
from random import Random
rng=Random(89018)
A=tuple(range(3)); B=tuple(range(3,6)); V=A+B
I=tuple(combinations(A,2))+tuple(combinations(B,2))
cross=tuple(product(A,B))
def pair(i,j):return tuple(sorted((i,j)))
def pget(p,i,j):return p.get(pair(i,j),0)

def law():
    W={e:rng.randint(1,8) for e in cross if rng.randrange(3)}
    Fholes=[e for e in cross if e not in W]
    T={i:max((r for e,r in W.items() if i in e),default=0) for i in V}
    cap={e:max(T[e[0]],T[e[1]]) for e in I}
    floor={}
    for i,k in I:
        floor[i,k]=max((max(pget(W,i,j),pget(W,k,j)) for j in V
                         if pget(W,i,j) and pget(W,k,j)),default=0)
    p={e:rng.randint(floor[e],cap[e]) for e in I}
    reqs=[]
    for g,r in W.items():
        i,j=g
        for k in V:
            if k in g:continue
            e,f=(pair(i,k),pair(j,k)) if k in A else (pair(j,k),pair(i,k))
            if f in Fholes:reqs.append((e,f,r))
    for f in Fholes:
        lower=max((r for e,g,r in reqs if g==f and p[e]<r),default=0)
        p[f]=rng.randint(lower,8)
    return W,Fholes,cap,p,reqs

def comp(x,p,reqs):
    q={e:p[e] for e in I}
    for e,f,r in reqs:
        if x[f]<r:q[e]=max(q[e],r)
    return q

def cost(q,p):return sum(q[e]-p[e] for e in I)
def check(W,Fholes,cap,p,reqs):
    x={f:rng.randint(0,p[f]) for f in Fholes}
    y={f:rng.randint(0,p[f]) for f in Fholes}
    q=comp(x,p,reqs); qy=comp(y,p,reqs)
    qxy=comp({f:min(x[f],y[f]) for f in Fholes},p,reqs)
    assert all(qxy[e]==max(q[e],qy[e]) for e in I)
    assert cost(qxy,p)==cost(q,p)+cost(qy,p)-sum(min(q[e],qy[e])-p[e] for e in I)
    assert sum(sum(p[e]<=t<q[e] for t in range(8)) for e in I)==cost(q,p)
    # Independently verify each minimal integer feasible internal price.
    for e in I:
        assert q[e]==next(z for z in range(p[e],9)
                         if all(z>=r or x[f]>=r for ee,f,r in reqs if ee==e))
    for c in range(9):
        z={f:min(p[f],c) for f in Fholes}
        actual=comp(z,p,reqs)
        expected={e:(cap[e] if cap[e]>c else p[e]) for e in I}
        assert actual==expected
        assert cost(actual,p)==sum(cap[e]-p[e] for e in I if cap[e]>c)
    # Partial compensation: real threshold and reduced-rank debit.
    zz={e:rng.randint(p[e],q[e]) for e in I}; new={**zz,**x}
    tau={g:min(max(pget(new,g[0],k),pget(new,g[1],k))
               for k in V if k not in g) for g in W}
    rho={g:min(W[g],tau[g]) for g in W}
    virtual=sum(new[e]<r for g,r in W.items() for e in new)
    reduced=sum(new[e]<rho[g] for g in W for e in new)
    debit=sum(rho[g]<=new[e]<r for g,r in W.items() for e in new)
    assert virtual-reduced==debit
    L=sum(new[e]-p[e] for e in new)
    full=sum(q[e]-p[e] for e in I)-sum(p[f]-x[f] for f in Fholes)
    assert L==full-sum(q[e]-zz[e] for e in I)

for _ in range(800):check(*law())
h=F(1,8); b=F(1,16)
for i in range(101):
    w=F(i,100)
    R=b*2*h/3*(1-w**3); D=2*b*h*(1-w)
    assert R-D==b*h*(1-w)*(F(2,3)*(1+w+w*w)-2)
    if w<1:assert R-D<0
    else:assert R==D==0
print("PASS 800 exact finite request/union/layer/cutoff/reduced-rank laws; 7200 cutoff checks")
print("PASS 101 exact continuum cutoff arithmetic controls")
