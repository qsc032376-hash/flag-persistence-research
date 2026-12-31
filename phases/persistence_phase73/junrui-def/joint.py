"""Exact integer graph states and rational window bounds. Python 3.10+."""
from itertools import combinations
from functools import cache
from math import comb, ceil, floor
from fractions import Fraction as F


def bits(s):
    while s:
        b=s & -s
        yield b
        s-=b


class Model:
    def __init__(self,n,edges,labels):
        self.n=n
        self.pairs=list(combinations(range(n),2))
        self.bit={e:1<<i for i,e in enumerate(self.pairs)}
        self.H=sum(self.bit[e] for e in set(edges))
        self.full=(1<<len(self.pairs))-1
        self.labels=labels
        self.h=self.H.bit_count()
        self.offset=comb(self.h+1,2)
        self.original=list(bits(self.H))
        self.end={v:k for k,v in self.bit.items()}
        self.witness={b:[self.edge(u,w)|self.edge(v,w) for w in range(n) if w not in (u,v)]
                      for b,(u,v) in self.end.items() if b & self.H}
        self.exceptional=sum(b for b in self.original if 'E' in {labels[x] for x in self.end[b]})
        self.cross=sum(b for b,(i,j) in self.end.items() if {labels[i],labels[j]}=={'A','B'})
        assert self.live(self.H)==self.H
        assert self.H & ~(self.cross|self.exceptional)==0

    def edge(self,u,v):
        return self.bit[min(u,v),max(u,v)]

    @cache
    def live(self,J):
        return sum(b for b in self.original if all(w & ~J for w in self.witness[b]))

    def audit(self,J):
        assert J & self.H==self.H
        n=self.n
        def adj(mask):
            rows=[set() for _ in range(n)]
            for b in bits(mask):
                u,v=self.end[b]
                rows[u].add(v)
                rows[v].add(u)
            return rows
        H=adj(self.H)
        G=adj(J)
        degrees=list(map(len,H))
        q=sum(d*d for d in degrees)
        sigma=sum(sum(v in H[u] for u,v in combinations(t,2))==1
                  for t in combinations(range(n),3))
        assert sigma==n*self.h-q
        var=sum((n*d-2*self.h)**2 for d in degrees)
        assert var+n*n*sigma==n**3*self.h-4*n*self.h**2
        holes=(self.cross & ~self.H).bit_count()
        assert self.h==self.cross.bit_count()-holes+self.exceptional.bit_count()
        live=self.live(J)
        used=slack=retired=0
        for b in self.original:
            u,v=self.end[b]
            common=G[u]&G[v]
            assert bool(b & live)==(not common)
            if not common:
                used+=len(G[u]-H[u])+len(G[v]-H[v])
                slack+=n-len(G[u])-len(G[v])
            else:
                retired+=n-degrees[u]-degrees[v]
        assert min(used,slack,retired)>=0 and used+slack+retired==sigma
        for w in range(n):
            N=G[w]
            assert all(not (v in N and u in N) for u,v in map(self.end.get,bits(live)))
        return q,sigma,var

    @cache
    def exact(self,J):
        return max((self.live(J|b).bit_count()+self.exact(J|b)
                    for b in bits(self.full^J)),default=0)

    def arc(self,J,B):
        k=B.bit_count()
        new=J|B
        dead=self.live(J)^self.live(new)
        end=k*self.live(new).bit_count()
        old=k*self.live(J).bit_count()
        expectation=F(end)
        for b in bits(dead):
            masks=[w & B for w in self.witness[b] if not w & ~new]
            singles=sum(m.bit_count()==1 for m in masks)
            pairs=len(masks)-singles
            assert singles+2*pairs<=k
            old-=len(masks)
            expectation+=mean(k,singles,pairs)
        # Separate maxima by layer. Only one actual subset per layer for all originals.
        maxima=[0]*(k+1)
        S=B
        while S:
            i=S.bit_count()
            maxima[i]=max(maxima[i],self.live(J|S).bit_count())
            S=(S-1)&B
        upper=sum(maxima)
        assert end<=expectation<=upper<=old
        assert upper-expectation<=(k-1)*dead.bit_count()
        return expectation,upper,old,end

    def focused(self,J,B):
        E=self.exceptional
        maxima=[0]*(B.bit_count()+1)
        @cache
        def path(S):
            if not S:
                return 0,0
            live=self.live(J|S)
            e=(live&E).bit_count()
            i=S.bit_count()
            maxima[i]=max(maxima[i],e)
            c0,e0=max(path(S^b) for b in bits(S))
            return c0+(live&~E).bit_count(),e0+e
        core,reward=path(B)
        upper=core+sum(maxima)
        lower=core+reward
        dead=(self.live(J)^self.live(J|B))&E
        assert 0<=upper-lower<=(B.bit_count()-1)*dead.bit_count()
        return lower,upper

    def solve(self,K,scale=None):
        assert K>=1
        unit=F(self.n**4,scale) if scale else None
        @cache
        def dp(J):
            if J==self.full:
                return (0,)*6
            remain=self.full^J
            k=min(K,remain.bit_count())
            best=[0]*6
            for subset in combinations(bits(remain),k):
                B=sum(subset)
                nxt=dp(J|B)
                scores=self.arc(J,B)
                a,b=self.focused(J,B)
                a,b=max(a,scores[0]),min(b,scores[1])
                if unit:
                    a,b=floor(a/unit)*unit,ceil(b/unit)*unit
                for i,w in enumerate((*scores,a,b)):
                    best[i]=max(best[i],w+nxt[i])
            return tuple(best)
        ans=tuple(self.offset+v for v in dp(self.H))
        assert ans[1]-ans[0]<=(K-1)*self.h
        windows=((self.full^self.H).bit_count()+K-1)//K
        assert ans[5]-ans[4]<=(K-1)*self.exceptional.bit_count()+2*windows*(unit or 0)
        dp.cache_clear()
        return ans


@cache
def mean(k,s,p):
    # Generating polynomial (1+z)^(k-s-2p) (1+2z)^p for safe prefixes.
    r=k-s-2*p
    return sum((F(sum(comb(p,j)*2**j*comb(r,i-j)
                      for j in range(min(i,p)+1)),comb(k,i)) for i in range(1,k+1)),F(0))


def exact_layers(model,K):
    lo,hi,old,end,left,right=model.solve(K)
    actual=model.offset+model.exact(model.H)
    assert end<=lo<=left<=actual<=right<=hi<=old
    return str(lo),actual,hi,old,end,str(left),right


def ghost():
    # Two disjoint pentagons and a single new common witness.
    H=[tuple(sorted((i+j,i+(j+1)%5))) for i in (0,5) for j in range(5)]
    m=Model(11,H,'ABABEABABEE')
    star=sum(m.edge(i,10) for i in range(10))
    print('ghost moments Q*n^3, sigma*n^3, V*n^5',m.audit(m.H))
    print('holes, exceptional originals',(m.cross&~m.H).bit_count(),m.exceptional.bit_count())
    best=[0]*11
    for s in range(11):
        for chosen in combinations(range(10),s):
            J=m.H|sum(m.edge(i,10) for i in chosen)
            m.audit(J)
            best[s]=max(best[s],m.live(J).bit_count())
    assert best==[10,10,10,10,10,9,8,6,4,2,0]
    x=[F(1,2)]*10
    assert sum(x)==5 and all(x[u]+x[v]<=1 for u,v in H)
    assert sum(x[u]+x[v] for u,v in H)<=m.audit(m.H)[1]
    print('star layer maxima including zero',best)
    lo,hi,old,end=m.arc(m.H,star)
    @cache
    def star_dp(S):
        return max((m.live(m.H|S|b).bit_count()+star_dp(S|b)
                    for b in bits(star^S)),default=0)
    actual=star_dp(0)
    print('star batch mean, exact, layer upper, mask upper',lo,actual,hi,old)
    assert lo<=actual<=hi<old


if __name__=='__main__':
    assert __debug__
    ghost()
    m=Model(6,[(0,1),(0,4),(1,2),(1,5),(2,3),(3,4),(4,5)],'BAEBAB')
    print('six vertices K mean-lower exact joint-upper mask-upper endpoint-lower focused-lo focused-hi')
    for K in (1,2,3,4,8):
        print(K,*exact_layers(m,K))
    for scale in (100,10000,1000000):
        l,u=m.solve(3,scale)[-2:]
        assert l<=41<=u
        print('rounded scale, lower, upper in counts',scale,l,u)
