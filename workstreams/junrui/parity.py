"""Compare projected triangle ranks with the orientation-reversal formula."""
from itertools import combinations,product
from verify import rank
from random import Random

def check(n,G,F):
    edges=sorted(F)
    idx={e:i for i,e in enumerate(edges)}
    cols=[]
    directed={z:set() for a,b in F for z in [(a,b),(b,a)]}
    forced=set()
    for a,b,c in combinations(range(n),3):
        tri={(a,b),(a,c),(b,c)}
        if not tri<=G:
            continue
        live=tri&F
        if len(live)==3:
            return None
        if not live:
            continue
        col=[0]*len(F)
        for e in live:
            col[idx[e]]=-1 if e==(a,c) else 1
        cols.append(col)
        if len(live)==1:
            forced.update(live)
        else:
            e,f=live
            y,=set(e)&set(f)
            x,=set(e)-{y}
            z,=set(f)-{y}
            for u,v in [((x,y),(z,y)),((y,x),(y,z))]:
                directed[u].add(v)
                directed[v].add(u)
    pending=set(F)
    reversals=0
    free=0
    while pending:
        u,v=min(pending)
        stack=[(u,v)]
        seen=set(stack)
        while stack:
            for z in directed[stack.pop()]-seen:
                seen.add(z)
                stack.append(z)
        component={tuple(sorted(x)) for x in seen}
        pending-=component
        if not component&forced:
            free+=1
            reversals+=(v,u) in seen
    r0=rank(cols)
    assert r0==rank(cols,3)==rank(cols,5)
    assert len(F)-rank(cols,2)==free
    assert r0-rank(cols,2)==reversals
    return reversals

if __name__=='__main__':
    assert __debug__
    n=5
    pairs=list(combinations(range(n),2))
    total=0
    for states in product(range(3),repeat=len(pairs)):
        G={e for e,s in zip(pairs,states) if s}
        F={e for e,s in zip(pairs,states) if s==2}
        total+=check(n,G,F) is not None
    print('five vertices, all ternary assignments, valid projections',total)
    for n in range(7,22):
        F={tuple(sorted((i,(i+1)%n))) for i in range(n)}
        G=F|{tuple(sorted((i,(i+2)%n))) for i in range(n)}
        assert check(n,G,F)==n%2
    print('cycle squares n=7..21: parity verified')
    rng=Random(203)
    for n in range(6,16):
        for _ in range(100):
            G=set()
            F=set()
            for u,v in combinations(range(n),2):
                if rng.randrange(2):
                    G.add((u,v))
                    if rng.randrange(2) and not any((w,u) in F and (w,v) in F for w in range(u)):
                        F.add((u,v))
            assert check(n,G,F) is not None
    print('1000 seeded projections passed')
