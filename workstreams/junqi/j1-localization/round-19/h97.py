#!/usr/bin/env python3
"""Exact finite guard-chain incidence and atomless C5 arithmetic controls."""
from fractions import Fraction as Q
from itertools import combinations,product


def masks():
    pairs=list(combinations(range(4),2))
    edge=lambda a,b:tuple(sorted((a,b)))
    cases=levels=isolated=checks=0
    for mask in range(1<<len(pairs)):
        W={e for i,e in enumerate(pairs) if mask>>i&1}
        if not W or any(all(e in W for e in combinations(t,2))
                        for t in combinations(range(4),3)):continue
        E=[e for e in pairs if e not in W]
        for rvals in product((1,2),repeat=len(W)):
            ranks=dict(zip(sorted(W),rvals))
            triples=[(r,edge(i,k),edge(j,k)) for (i,j),r in ranks.items()
                     for k in range(4) if k not in (i,j)]
            floors={e:0 for e in E}
            for r,e,f in triples:
                if e in W:floors[f]=max(floors[f],r)
                if f in W:floors[e]=max(floors[e],r)
            for vals in product(*[range(floors[e],3) for e in E]):
                p=dict(zip(E,vals))
                if any(max(p.get(e,0),p.get(f,0))<r for r,e,f in triples):continue
                cases+=1
                for u in (Q(1,2),Q(1)):
                    high={e for e in E if p[e]>u}
                    guard={e:max(u,floors[e]) for e in high}
                    for r,e,f in triples:
                        if r>u:
                            if e in high and p.get(f,0)<=u:guard[e]=max(guard[e],r)
                            if f in high and p.get(e,0)<=u:guard[f]=max(guard[f],r)
                    X=sum(p[e]-guard[e] for e in high)
                    B=sum(max(0,r-max(guard[e],guard[f])) for r,e,f in triples
                          if r>u and e in high and f in high)
                    def K(w,v):
                        out=set()
                        for r,e,f in triples:
                            if r>v:
                                if p.get(f,0)<=w:out.add(e)
                                if p.get(e,0)<=w:out.add(f)
                        return out
                    integX=integB=Q(0)
                    split=sorted({u,Q(2)}|{Q(i) for i in (1,2) if i>u})
                    for a,b in zip(split,split[1:]):
                        v=(a+b)/2
                        H={e for e in E if p[e]>v}
                        Kv=K(u,v)
                        assert Kv<=(H if H else set())
                        assert Kv=={e for e in high if guard[e]>v}
                        Qv=sum(r>v and e not in Kv and f not in Kv for r,e,f in triples)
                        exact=sum(r>v and e in high and f in high and
                                  guard[e]<=v and guard[f]<=v for r,e,f in triples)
                        assert Qv==exact and Qv<=4*len(H-Kv)
                        integX+=(b-a)*len(H-Kv)
                        integB+=(b-a)*Qv
                        for w in (u,(u+v)/2,v):
                            Kw=K(w,v)
                            assert Kv<=Kw<=H
                            if X==0:assert Kw==Kv==H
                            checks+=1
                        levels+=1
                    assert integX==X and integB==B and B<=4*X
                    if X==0:isolated+=1
    print("finite feasible rank-price masks",cases,
          "threshold level controls",levels,"isolated cutoff controls",isolated,
          "guard-chain persistence/containment checks",checks)


def intF(a,b,t):
    """Average of maximum-uniform CDF on [0,t]."""
    z=Q(0)
    pts=sorted({Q(0),min(a,t),min(b,t),t})
    for l,r in zip(pts,pts[1:]):
        m=(l+r)/2;k=int(m<a)+int(m<b)
        d=(a if m<a else 1)*(b if m<b else 1)
        z+=(r**(k+1)-l**(k+1))/(d*(k+1))
    return z/t


def intI(a,b,t):
    """E[1-(1-Z/t)_+^2] for the maximum of two scaled uniforms."""
    z=Q(0)
    pts=sorted({Q(0),min(a,t),min(b,t),t})
    for l,r in zip(pts,pts[1:]):
        m=(l+r)/2;k=int(m<a)+int(m<b)
        d=(a if m<a else 1)*(b if m<b else 1)
        z+=2/t*((r-l)-(r*r-l*l)/(2*t)
                 -(r**(k+1)-l**(k+1))/(d*(k+1))
                 +(r**(k+2)-l**(k+2))/(d*t*(k+2)))
    return z


def pentagon():
    w=[Q(49,100),Q(49,100)]+[Q(1,150)]*3
    orig=lambda i,j:(i-j)%5 in (1,4)
    scale=lambda i,j:Q(1) if {i,j} in ({0,1},{1,2}) else Q(1,2)
    h=sum(w[i]*w[(i+1)%5] for i in range(5))
    m1=w[0]*w[1]+w[1]*w[2];m2=h-m1
    assert (h,m1,m2)==(Q(4441,18000),Q(7301,30000),Q(151,45000))
    assert Q(245,1000)<h<Q(248,1000) and m1/4>Q(45,1000)
    phi=lambda s:m1*(1-max(0,1-s)**2)+m2*(1-max(0,1-2*s)**2)
    assert phi(0)==0 and phi(1)==h and h-phi(Q(1,2))==m1/4
    coeff={}
    for i,j in product(range(5),repeat=2):
        if orig(i,j):continue
        cc=[k for k in range(5) if orig(i,k) and orig(j,k)]
        coeff[i,j]=max(scale(i,k) for k in cc)
    rawp=lambda i,x,j,y:0 if orig(i,j) else max(coeff[i,j]*x,coeff[j,i]*y)
    states=[(i,x) for i in range(5) for x in (Q(1,8),Q(1,3),Q(2,3),Q(1))]
    triples=blockers=0
    for i,x in states:
        for j,y in states:
            if not orig(i,j):continue
            r=scale(i,j)*min(x,y)
            for k,z in states:
                assert max(rawp(i,x,k,z),rawp(j,y,k,z))>=r
                triples+=1
            if y<x:i0,x0,j0,y0=j,y,i,x
            else:i0,x0,j0,y0=i,x,j,y
            k=i0
            if {i,j}=={0,4} and i0==0:k=3
            if {i,j}=={2,3} and i0==2:k=4
            z=x0/2
            assert max(rawp(i0,x0,k,z),rawp(j0,y0,k,z))==r
            blockers+=1
    M={}
    for i in range(5):
        for j in range(i,5):
            if orig(i,j):continue
            ab=tuple(sorted((coeff[i,j],coeff[j,i]),reverse=True))
            M[ab]=M.get(ab,0)+w[i]*w[j]/(2 if i==j else 1)
    assert M=={(Q(1),Q(1)):Q(4381,18000),(Q(1),Q(1,2)):Q(49,7500),
               (Q(1,2),Q(1,2)):Q(151,45000)}
    expected={(Q(1),Q(1)):(Q(5,6),Q(23,24)),
              (Q(1),Q(1,2)):(Q(35,48),Q(11,12)),
              (Q(1,2),Q(1,2)):(Q(13,24),Q(5,6))}
    P=Q(0)
    for (a,b),mass in M.items():
        i=intI(a,b,Q(1));j=intI(a,b,Q(1,2))
        assert (i,j)==expected[a,b]
        P+=mass*(m1*i+m2*j)
    q=h*(1-h)/2-P
    assert P==Q(1006496023,19440000000)
    assert q==Q(799969547,19440000000)<Q("0.04372729422144104836")
    bavg=lambda a:sum(mass*intF(s,t,a) for (s,t),mass in M.items())
    phavg=lambda a:m1*(a-a*a/3)+m2*(1-(1-max(0,1-2*a)**3)/(6*a))
    assert bavg(Q(1))==Q(3109,36000)
    assert bavg(Q(1,2))==Q(24289,1080000)
    assert phavg(Q(1))==Q(44561,270000)
    assert phavg(Q(1,2))==Q(111931,1080000)
    f0=w[1]+w[4]
    J0=h*f0+(w[0]+w[2])*(h-phavg(Q(1)))+w[3]*(h-phavg(Q(1,2)))
    J1=h*f0+w[1]*bavg(Q(1))+w[4]*bavg(Q(1,2))+w[3]*(h-phi(Q(1,2)))
    assert J0==Q(2953099,18000000) and J1==Q(26796613,162000000)
    assert J1-J0==Q(109361,81000000)>0
    print("atomless C5 rank mass",h,"late path mass",m1/4,
          "triple checks",triples,"tight witnesses",blockers)
    print("fixed-rank price",P,"old score",q,
          "root endpoints",J0,J1,"root discrepancy",J1-J0)

if __name__=="__main__":
    masks()
    pentagon()
