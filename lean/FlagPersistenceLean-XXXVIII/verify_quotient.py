from itertools import combinations
from functools import lru_cache
from collections import Counter

@lru_cache(None)
def pairs(n):return tuple(combinations(range(n),2))
@lru_cache(None)
def idx(n):return {e:i for i,e in enumerate(pairs(n))}
@lru_cache(None)
def tris(n):return tuple(sum(1<<idx(n)[e] for e in combinations(t,2)) for t in combinations(range(n),3))
def get(n,G,u,v):return (G>>idx(n)[tuple(sorted((u,v)))])&1

def restrict(n,G,U):
    return sum(get(n,G,u,v)<<i for i,(u,v) in enumerate(combinations(U,2)))
def project(t,U):return sum(((t>>u)&1)<<i for i,u in enumerate(U))
def reduce_state(n,G,L,counts):
    U=sorted({v for i,e in enumerate(pairs(n)) if L>>i&1 for v in e})
    W=[v for v in range(n) if v not in U]
    # All edges among old inactive vertices are already present.
    free=sum(not get(n,G,u,v) for u,v in combinations(W,2))
    free+=sum(num*sum(not (t>>v&1) for v in W) for t,num in counts.items())
    new=Counter()
    for t,num in counts.items():new[project(t,U)]+=num
    for v in W:new[sum(get(n,G,v,u)<<i for i,u in enumerate(U))]+=1
    return free,(len(U),restrict(n,G,U),restrict(n,L,U),tuple(sorted(new.items())))

def live_after(n,G,L,counts):
    for t in tris(n):
        if G&t==t:L&=~t
    for t,num in counts.items():
        if not num:continue
        for i,(u,v) in enumerate(pairs(n)):
            if (t>>u&1) and (t>>v&1):L&=~(1<<i)
    return L

@lru_cache(None)
def value(n,G,L,hist):
    if not L:return 0
    counts=dict(hist);best=0
    def trial(G2,counts2):
        L2=live_after(n,G2,L,counts2)
        free,state=reduce_state(n,G2,L2,counts2)
        return (1+free)*L2.bit_count()+value(*state)
    for i,e in enumerate(pairs(n)):
        if not G>>i&1:best=max(best,trial(G|(1<<i),counts))
    for t,num in hist:
        for u in range(n):
            if t>>u&1:continue
            updated=Counter(counts);updated[t]-=1
            if not updated[t]:del updated[t]
            updated[t|(1<<u)]+=1
            best=max(best,trial(G,updated))
    return best

def quotient(n,H):
    free,state=reduce_state(n,H,H,{})
    return free*H.bit_count()+value(*state)

def brute(n,H):
    m=((1<<len(pairs(n)))-1)^H
    @lru_cache(None)
    def visit(J):
        best=0;missing=m&~J
        while missing:
            f=missing&-missing;missing-=f;K=J|f;L=H
            for t in tris(n):
                if K&t==t:L&=~t
            best=max(best,L.bit_count()+visit(K))
        return best
    result=visit(H);return result,visit.cache_info().currsize

def test():
    for n,minh in [(3,1),(4,1),(5,1),(6,6)]:
        graphs=raw=compressed=0;best=None
        for H in range(1,1<<len(pairs(n))):
            if H.bit_count()<minh or any(H&t==t for t in tris(n)):continue
            target,states=brute(n,H)
            value.cache_clear();got=quotient(n,H);qstates=value.cache_info().currsize
            assert got==target,(n,H,got,target)
            graphs+=1;raw+=states;compressed+=qstates
            if best is None or states/qstates>best[0]:best=(states/qstates,H,states,qstates,target)
        print(n,graphs,raw,compressed,best,flush=True)
if __name__=='__main__':test()
