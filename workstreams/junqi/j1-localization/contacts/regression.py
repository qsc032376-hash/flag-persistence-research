"""Small finite checks of the capacity bound. Independent of the proof."""
from itertools import combinations
from fractions import Fraction as Q
from functools import lru_cache

if not __debug__:
    raise RuntimeError("enable assertions")


@lru_cache(None)
def cap(dead,k):
    # Multiply G_{k/n}(dead/n^2) by n^2.
    v=k*k
    if dead*5<=4*v:
        return Q(dead*dead,2*v)
    if dead<=v:
        return 3*dead-2*v
    return Q(2*dead*dead,v)-dead


def test(n):
    edges=list(combinations(range(n),2))
    bit={e:1<<i for i,e in enumerate(edges)}
    triangles=[sum(bit[p] for p in combinations(t,2))
               for t in combinations(range(n),3)]
    full=1<<len(edges)
    dead=[]
    for g in range(full):
        d=0
        for tri in triangles:
            if tri&g==tri:
                d|=tri
        dead.append(d)
    graphs=states=checks=nonzero=0
    for h in range(full):
        if dead[h]:
            continue
        graphs+=1
        adjacency=[set() for _ in range(n)]
        for (u,v),b in bit.items():
            if h&b:
                adjacency[u].add(v)
                adjacency[v].add(u)
        strong=[sum(b for (u,v),b in bit.items()
                    if len(adjacency[u]&adjacency[v])>=k)
                for k in range(1,n-1)]
        extra=full-1-h
        sub=extra
        while True:
            states+=1
            y=(dead[h|sub]&h).bit_count()
            for k,mask in enumerate(strong,1):
                assert not h&mask
                count=(mask&sub).bit_count()
                checks+=1
                nonzero+=int(count>0)
                assert count<=cap(y,k)
            if not sub:
                break
            sub=(sub-1)&extra
    assert graphs+states+checks>0 and nonzero>0
    print("rank regression n, prefixes including empty, states, comparisons, positive",
          n,graphs,states,checks,nonzero)


for n in range(3,6):
    test(n)
