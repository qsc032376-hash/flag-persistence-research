"""Independent finite graph audit. No upstream modules or executables."""
from fractions import Fraction as Q
from itertools import combinations
from functools import lru_cache
import json


@lru_cache(None)
def paired(n, z):
    lam, c, p = Q(7, 2), Q(1, 3), Q(1, 5)
    def A(x, b):
        return min((x-z+b+lam*(Q(k,n)-c)**2)/Q(k,n)
                   for k in range(1,n+1) if Q(k,n)<=1-x)
    return min(A(Q(j,2*n),b)+A(1-Q(j,2*n),p-b)
               for j in range(max(2,int(z*2*n)),n+1) for b in (0,p))


def run():
    counts = dict(prefixes=0, snapshots=0, thinned=0, zero_variance=0,
                  paired_checks=0, diagonal_cover_checks=0)
    for n in range(2,6):
        edges=list(combinations(range(n),2)); full=(1<<len(edges))-1
        for H in range(full+1):
            hn=[0]*n
            for i,(u,v) in enumerate(edges):
                if H>>i&1: hn[u]|=1<<v; hn[v]|=1<<u
            if any(H>>i&1 and hn[u]&hn[v] for i,(u,v) in enumerate(edges)):
                continue
            counts['prefixes']+=1
            f=[Q(x.bit_count(),n) for x in hn]; h=Q(H.bit_count(),n*n)
            sig=Q(sum(sum(bool(H>>edges.index(e)&1) for e in combinations(t,2))==1
                      for t in combinations(range(n),3)),n**3)
            V=sum((x-2*h)**2 for x in f)/n
            assert V==h-4*h*h-sig
            missing=full^H; extra=missing
            while True:
                J=H|extra; jn=[0]*n
                for i,(u,v) in enumerate(edges):
                    if J>>i&1: jn[u]|=1<<v; jn[v]|=1<<u
                live=[(u,v) for i,(u,v) in enumerate(edges)
                      if H>>i&1 and not jn[u]&jn[v]]
                m=[Q(n-x.bit_count(),n) for x in jn]
                mu=sum(m)/n; r=min(m); root=m.index(r)
                cover=[not bool(jn[root]>>v&1) for v in range(n)]
                assert Q(sum(cover),n)==r
                for u,v in live:
                    assert m[u]+m[v]>=1
                    assert cover[u] or cover[v]
                for v in range(n):
                    C=[u for u in range(n) if not jn[v]>>u&1]
                    assert v in C  # diagonal omission is essential
                    assert all(u in C or w in C for u,w in live)
                    assert sum(f[u] for u in C)/n>=Q(len(live),n*n)
                    counts['diagonal_cover_checks']+=1
                counts['snapshots']+=1
                counts['zero_variance']+=V==0
                z=min(r,Q(n-1,2*n))
                K=paired(n,z)
                for theta in (Q(0),Q(1,2),Q(1)):
                    L=theta*Q(len(live),n*n)
                    g=[theta*Q(sum(v in e for e in live),n) for v in range(n)]
                    assert all(0<=g[v]<=f[v]<=1-m[v] for v in range(n))
                    assert sum(g[v]*m[v] for v in range(n))/n>=L
                    R=L+2*r*(h-L)
                    efm=sum(f[v]*m[v] for v in range(n))/n
                    assert efm>=R
                    B=mu*(1-mu)-R-r*(1-mu-2*h)
                    varm=sum((x-mu)**2 for x in m)/n
                    assert 0<=varm<=B
                    assert max(Q(0),R-2*h*mu)**2<=V*B
                    assert L*K<=mu-z+Q(1,5)*r+Q(7,2)*(V+(2*h-Q(1,3))**2)
                    counts['paired_checks']+=1; counts['thinned']+=1
                if extra==0: break
                extra=(extra-1)&missing
    print(json.dumps(counts,sort_keys=True))
    print('PASS: exact finite snapshot identities, covers, covariance and finite-degree paired bounds')
    print('Production high-tail replay: NOT performed; full residual annulus: OPEN')


if __name__=='__main__':
    if not __debug__: raise SystemExit('Assertions must be enabled')
    run()
