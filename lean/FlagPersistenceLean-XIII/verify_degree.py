"""Independent finite checks of graph inequalities; no floating-point arithmetic."""
from itertools import combinations,product
from random import Random
from functools import lru_cache
from fractions import Fraction as F
from math import isqrt

def degrees(n,E):
    a=[set() for _ in range(n)]
    for u,v in E:a[u].add(v);a[v].add(u)
    return a,[len(x) for x in a]

def matching(n,E):
    a,_=degrees(n,E)
    @lru_cache(None)
    def go(m):
        if not m:return 0
        u=(m&-m).bit_length()-1;r=m^(1<<u)
        return max([go(r)]+[1+go(r^(1<<v)) for v in a[u] if r>>v&1])
    return go((1<<n)-1)

def check(n,H,G):
    ha,hd=degrees(n,H);ga,gd=degrees(n,G);g=[b-a for a,b in zip(hd,gd)]
    assert all(not ha[u]&ha[v] for u,v in H)
    L={e for e in H if not ga[e[0]]&ga[e[1]]};la,ld=degrees(n,L)
    h,t,l=len(H),len(G),len(L);sigma=n*h-sum(x*x for x in hd)
    assert all(g[u]+g[v]<=n-hd[u]-hd[v] for u,v in L)
    assert sum(x*y for x,y in zip(ld,g))<=sigma
    assert n*sigma<=n*n*h-4*h*h
    robust=0;cores=0
    for D in range(1,n//2+1):
        R={v for v in range(n) if hd[v]<D}
        if len(R)>n-D:continue
        assert max(hd)<=n-D
        LL={e for e in L if not (set(e)&R)}
        S={v for e in LL for v in e};s=len(S);k=matching(n,LL);ell=len(LL);eps=n-2*D
        assert ell<=k*(s-k) and 2*k<=s
        assert l-ell<=sum(hd[v] for v in R)
        assert sum(g[v] for v in S)<=eps*(s-k)
        assert sum(g[v] for v in S)<=(n-D)*n-2*h-eps*k
        assert sum(gd[v] for v in S)<=(n-D)*s-eps*k
        b=min(h+eps*s,(n-D)*n-h)
        assert 2*t<= (n-s)**2+2*b-2*eps*k
        assert 2*(t+ell)<=(n-s)**2+2*(n-D)*s-2*eps*k
        if not R:assert 2*t<=(n-s)**2+2*b-2*eps*k-(n-s)*max(0,D-s)
        robust+=1
    for p in range(1,n//2+1):
        S=set(range(n));
        while True:
            bad=next((v for v in S if len(la[v]&S)<p),None)
            if bad is None:break
            S.remove(bad)
        s=len(S);LL={e for e in L if set(e)<=S}
        assert l-len(LL)<=p*(n-s)
        assert p*sum(g[v] for v in S)<=sigma
        dh=sum(hd[v] for v in S)
        assert (n*dh-2*h*s)**2 <= s*(n-s)*(n*n*h-4*h*h)
        assert 2*p*(t-h)<=p*(n-s)**2+2*sigma
        assert 2*p*(t+len(LL))<=p*(n-s)**2+2*p*dh+2*sigma
        cores+=1
    return robust,cores

def main():
    states=robust=cores=0
    n=5;E=list(combinations(range(n),2))
    for colors in product(range(3),repeat=len(E)):
        H={e for e,c in zip(E,colors) if c==1};G={e for e,c in zip(E,colors) if c};a,_=degrees(n,H)
        if any(a[u]&a[v] for u,v in H):continue
        x,y=check(n,H,G);states+=1;robust+=x;cores+=y
    rnd=Random(20261206); wedges=0
    for i in range(1000):
        n=rnd.randrange(5,13);E=list(combinations(range(n),2));rnd.shuffle(E);H=set();a=[set() for _ in range(n)]
        for u,v in E:
            if not a[u]&a[v] and rnd.random()<.7:H.add((u,v));a[u].add(v);a[v].add(u)
        rest=[e for e in E if e not in H];rnd.shuffle(rest);G=set(H);w=0
        for f in rest:
            G.add(f);ga,_=degrees(n,G)
            w+=sum(bool(set(e)&set(f)) and not(ga[e[0]]&ga[e[1]]) for e in H)
        _,hd=degrees(n,H);assert w<=n*len(H)-sum(x*x for x in hd);wedges+=1
        G=H|set(rest[:rnd.randrange(len(rest)+1)])
        x,y=check(n,H,G);states+=1;robust+=x;cores+=y
    # Independent one-dimensional integer optimizer check: for each integer support,
    # cap on k and V, the continuous upper returned by crossing formula dominates enumeration.
    tests=0
    for s in range(2,25,2):
        for eps in range(1,8):
            cap=s*s//4
            for A in range(0,eps*s+1):
                for V in range(1,cap+eps*s//2+2):
                    K=min(s//2,-(-A//eps))
                    if V<cap+eps*s//2:K=min(K,-(-(s+eps-isqrt((s+eps)**2-4*V))//2))
                    U=min(cap,K*(s-K),V)
                    exact=max([0]+[min(k*(s-k),V-eps*k) for k in range(s//2+1) if eps*k<=A])
                    assert U>=exact;tests+=1
    print('graph states',states,'robust threshold checks',robust,'core checks',cores,'full suffix wedge checks',wedges,'integer optimization checks',tests,'all PASS')
if __name__=='__main__':main()
