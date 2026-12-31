"""Independent adjacency scoring, exhaustive small graphs and schedule checks."""
from itertools import combinations, permutations, product
from math import comb
from fractions import Fraction
from joint import Model, exact_layers, mean


def check_mean():
    cases=0
    for k in range(1,8):
        for p in range(k//2+1):
            for s in range(k-2*p+1):
                total=count=0
                masks=[{i} for i in range(s)]+[{s+2*i,s+2*i+1} for i in range(p)]
                for order in permutations(range(k)):
                    seen=set()
                    count+=1
                    for x in order:
                        seen.add(x)
                        if any(m<=seen for m in masks):
                            break
                        total+=1
                assert mean(k,s,p)==Fraction(total,count)
                cases+=1
    print('mask profiles k<=7',cases)


def check_graphs(n):
    edges=list(combinations(range(n),2))
    counts=[0]*5
    for mask in range(1<<len(edges)):
        H={e for i,e in enumerate(edges) if mask>>i&1}
        if any(set(combinations(t,2))<=H for t in combinations(range(n),3)):
            continue
        labels=min((''.join(c) for c in product('ABE',repeat=n)
                    if all(c[i]!=c[j] or c[i]=='E' for i,j in H)),
                   key=lambda c:c.count('E'))
        m=Model(n,H,labels)
        counts[0]+=1
        J=m.H
        while True:
            m.audit(J)
            counts[1]+=1
            if J==m.full:
                break
            J=(J+1)|m.H
        for K in sorted({1,2,3,len(edges)-len(H)}):
            lo,actual,hi,old,end,left,right=exact_layers(m,K)
            counts[2]+=1
            counts[3]+=hi<old
            counts[4]+=right-Fraction(left)<hi-Fraction(lo)
        m.live.cache_clear()
        m.exact.cache_clear()
    print('n, prefixes, states, DP tests, improved upper, tightened width',n,*counts)


def score(n,H,suffix):
    G=[set() for _ in range(n)]
    assert len(H)+len(suffix)==comb(n,2)
    live=set()
    total=0
    for i,(u,v) in enumerate(sorted(H)+suffix):
        assert v not in G[u]
        G[u].add(v)
        G[v].add(u)
        if i<len(H):
            live.add((u,v))
        live={e for e in live if G[e[0]].isdisjoint(G[e[1]])}
        total+=len(live)
    return total


def rectangles():
    cases=0
    for a,b in product(range(3,9),range(2,9)):
        n=a+b
        X,Y=range(a),range(a,n)
        full=set(product(X,Y))
        for r in range(2,a):
            for s in range(b+1):
                lost=set(product(range(r),range(a,a+s)))
                thin=full-lost
                d=len(lost)
                for t in (range(r),Y):
                    first=sorted(combinations(t,2),key=lambda e:e[1])
                    tail=sorted(set(combinations(range(n),2))-full-set(first))
                    baseline=score(n,full,first+tail)
                    if t==Y:
                        if s!=b:
                            continue
                        actual=score(n,thin,first+tail+sorted(lost))
                        gap=d*(2*a*b-d+1)//2+r*comb(b,3)
                    else:
                        actual=score(n,thin,sorted(lost)+first+tail)
                        gap=comb(d+1,2)+s*comb(r,3)
                    assert baseline-actual==gap
                    cases+=1
    print('paired rectangle schedules',cases)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('assertions required')
    check_mean()
    rectangles()
    for n in range(3,6):
        check_graphs(n)
