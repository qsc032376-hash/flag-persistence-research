#!/usr/bin/env python3
"""Exact finite bookkeeping and continuous-type arithmetic controls of H92."""
from fractions import Fraction as Q
from itertools import combinations, product

def finite():
    n=4
    pairs=list(combinations(range(n),2))
    edge=lambda a,b: tuple(sorted((a,b)))
    masks=cases=minima=isolated=positive_moves=0
    for mask in range(1<<len(pairs)):
        W={e for i,e in enumerate(pairs) if mask>>i&1}
        if not W or any(all(e in W for e in combinations(t,2))
                        for t in combinations(range(n),3)): continue
        masks+=1
        E=[e for e in pairs if e not in W]; wlist=sorted(W)
        for rr in product((1,2),repeat=len(W)):
            rank=dict(zip(wlist,rr))
            late={e for e,v in rank.items() if v>1}
            if not late: continue
            cut=next((bits for bits in product((0,1),repeat=n)
                      if all(bits[i]!=bits[j] for i,j in late)),None)
            assert cut is not None
            triples=[(r,edge(i,k),edge(j,k)) for (i,j),r in rank.items()
                     for k in range(n) if k not in (i,j)]
            def feasible(p):
                return all(max(p.get(e,0),p.get(f,0))>=r for r,e,f in triples)
            floors={e:0 for e in E}
            for r,e,f in triples:
                if e in W: floors[f]=max(floors[f],r)
                if f in W: floors[e]=max(floors[e],r)
            legal=[]
            for pp in product(*[range(floors[e],3) for e in E]):
                p=dict(zip(E,pp))
                if feasible(p): legal.append((sum(pp),p))
            opt=min(v for v,p in legal)
            for v,p in legal:
                cases+=1
                high={e for e in E if p[e]>1}
                guard={e:max(1,floors[e]) for e in high}
                for r,e,f in triples:
                    if r>1:
                        if e in high and f in E and p[f]<=1:
                            guard[e]=max(guard[e],r)
                        if f in high and e in E and p[e]<=1:
                            guard[f]=max(guard[f],r)
                X=sum(p[e]-guard[e] for e in high)
                B=sum(max(0,r-max(guard[e],guard[f])) for r,e,f in triples
                      if r>1 and e in high and f in high)
                assert n*X>=B>=0
                if B==0:
                    trial=dict(p);trial.update(guard)
                    assert feasible(trial)
                if v==opt:
                    minima+=1
                    assert (X>0)==(B>0)
                    isolated+=X==0
                if X:
                    # Construct one-parity actual minimal compensation.
                    parity=lambda e: cut[e[0]]^cut[e[1]]
                    for q in (0,1):
                        lowered={e for e in high if parity(e)==q and p[e]>guard[e]}
                        if not lowered: continue
                        trial=dict(p)
                        for e in lowered: trial[e]=guard[e]
                        for r,e,f in triples:
                            if max(trial.get(e,0),trial.get(f,0))<r:
                                assert r>1 and e in high and f in high
                                assert (e in lowered) != (f in lowered)
                                other=f if e in lowered else e
                                trial[other]=max(trial[other],r)
                        assert feasible(trial)
                        assert all(trial[e]==p[e] for e in E if e not in high)
                        positive_moves+=1
    print("finite masks",masks,"feasible rank-price states",cases,
          "fixed-rank minima",minima,"isolated minima",isolated,
          "positive parity moves",positive_moves)
    # A sole original of rank 2, with both witness events nonoriginal:
    # old p(e)=2, p(f)=0 at u=1. Floor a(e)=0, frozen guard l(e)=2.
    assert max(1,0,2)==2 and max(1,0)<2
    print("frozen companion guard distinction: 1")

def types(high):
    w=[Q(49,100),Q(49,100)]+[Q(1,150)]*3
    cap=[Q(1) if i in high else Q(1,2) for i in range(5)]
    orig=lambda i,j:(i-j)%5 in (1,4)
    h=sum(w[i]*w[(i+1)%5] for i in range(5))
    assert Q(245,1000)<h<Q(248,1000) and sum(w)==1
    def phi(s):
        return sum(w[i]*w[(i+1)%5]*(1-max(0,1-s/cap[i])*max(0,1-s/cap[(i+1)%5]))
                   for i in range(5))
    u=phi(Q(1,2))
    late=sum(w[i]*w[(i+1)%5]/4 for i in range(5)
             if i in high and (i+1)%5 in high)
    assert h-u==late>Q(45,1000)
    nc={(i,j):max(cap[k] for k in range(5) if orig(i,k) and orig(j,k))
        for i,j in product(range(5),repeat=2) if not orig(i,j)}
    floor=lambda i,x,j,y: 0 if orig(i,j) else min(max(x,y),nc[i,j])
    price=floor if len(high)==3 else (lambda i,x,j,y: 0 if orig(i,j) else max(x,y))
    states=[(i,cap[i]*Q(k,4)) for i in range(5) for k in (1,2,3,4)]
    count=tight=0
    for i,x in states:
        for j,y in states:
            if not orig(i,j):continue
            r=min(x,y)
            for k,z in states:
                assert max(price(i,x,k,z),price(j,y,k,z))>=r
                count+=1
            # exact blocker with positive lower-coordinate own-class witnesses
            if x<=y:
                assert max(price(i,x,i,x/2),price(j,y,i,x/2))==r
            else:
                assert max(price(j,y,j,y/2),price(i,x,j,y/2))==r
            tight+=1
    assert len(high)==3 or len(high)==2
    assert nc[0,3]==Q(1,2)
    if len(high)==3:
        assert nc[1,3]==1
        for x in (Q(3,4),Q(1)):
            for y in (Q(1,4),Q(1,2)):
                assert price(0,x,3,y)==Q(1,2)
                assert floor(0,x,3,y)==Q(1,2)
                for z in (Q(3,4),Q(1)):
                    assert floor(1,z,3,y)>Q(1,2)
        assert w[0]*w[3]/2>0
        print("floor-isolated high path",h,"late mass",late,"shielded atom lower",w[0]*w[3]/2,
              "triple checks",count,"tight checks",tight)
    else:
        # Positive source: class0 raw in (1/2,3/4), class3 raw in [0,1/2].
        # No late companion of a class03 event is frozen below u.
        for x in (Q(5,8),Q(3,4)):
            for y in (Q(1,4),Q(1,2)):
                assert price(0,x,3,y)>Q(1,2)
                for z in (Q(3,4),Q(1)):
                    assert price(1,z,3,y)>=min(x,z)>Q(1,2)
        # On the substrip x in (5/8,3/4), exact positive slot lower.
        gain=w[0]*w[3]*Q(1,8)*(phi(Q(5,8))-u)
        assert gain>0
        print("positive terminal high edge",h,"late mass",late,"source lower",gain,
              "triple checks",count,"tight checks",tight)

if __name__=="__main__":
    finite()
    types({0,1,2})
    types({0,1})
