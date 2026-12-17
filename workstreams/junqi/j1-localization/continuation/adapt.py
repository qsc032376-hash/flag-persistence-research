"""L14. Exact six-label obstruction for ADAPT with an unpaid internal original."""
from itertools import combinations
from functools import lru_cache
if not __debug__:
    raise RuntimeError('enable assertions')
V=range(6)
E=tuple(combinations(V,2))
def total(H):
    H=frozenset(H)
    @lru_cache(None)
    def live(J):
        G=[set() for _ in V]
        for x,y in J:
            G[x].add(y)
            G[y].add(x)
        return sum(not (G[x]&G[y]) for x,y in H)
    @lru_cache(None)
    def best(J):
        if not live(J):
            return 0,()
        return max((live(J|{e})+best(J|{e})[0],(e,)+best(J|{e})[1])
                   for e in E if e not in J)
    q,path=best(H)
    return q+len(H)*(len(H)+1)//2,path+tuple(e for e in E if e not in H and e not in path)
cuts=[{e for e in E if len(set(e)&S)==1} for m in range(1,4) for S in map(set,combinations(V,m))]
K={p:total({(x,y) for x,y in E if x<p<=y})[0] for p in range(1,4)}
print('full cuts',K)
cycle={(0,1),(1,2),(2,3),(3,4),(0,4)}
for extra in [(),(0,),(0,2)]:
    H=cycle|{(i,5) for i in extra}
    q,p=total(H)
    vals=[]
    for C in cuts:
        m=len(C-H)
        vals.append((K[{5:1,8:2,9:3}[len(C)]]-m*(m+1)//2,len(H-C),len(C)))
    print('extra',extra,'score',q,'ADAPT,internal,size',max(vals),'order',p)
    if q>max(vals)[0]:
        break
else:
    raise AssertionError('missing obstruction')
