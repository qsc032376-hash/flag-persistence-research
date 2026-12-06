from itertools import combinations
from math import comb
import random

def check(n,H,G):
    V=range(n); R=set(combinations(V,2))-H; S=G-H
    nh=[set() for _ in V]; ng=[set() for _ in V]
    for u,v in H: nh[u].add(v);nh[v].add(u)
    for u,v in G: ng[u].add(v);ng[v].add(u)
    L={ (u,v) for u,v in H if not ng[u]&ng[v]}; dead=H-L
    m=len(H); j=len(S); r=len(dead)
    c={f:len(nh[f[0]]&nh[f[1]]) for f in R}
    q={e:len(nh[e[0]])+len(nh[e[1]])-2 for e in H}
    # Exact one-prefix-witness count, and dead-edge degree-square bound.
    wedges=sum(c[f] for f in S)
    dd=[sum(v in e for e in dead) for v in V]
    assert 2*wedges <= sum(q[e] for e in dead)
    assert wedges <= sum(comb(x,2) for x in dd)
    assert sum(sorted(c.values())[:j]) <= wedges
    assert sum(q[e] for e in dead)<=sum(sorted(q.values(),reverse=True)[:r])
    # Every prefix edge in the induced G-neighborhood is dead.
    degcaps=[]
    for v in V:
        vals=sorted(len(nh[v]&nh[u]) for u in V if u!=v and u not in nh[v])
        k=len(ng[v]-nh[v]); val=sum(vals[:k]);
        assert val<=sum(u in ng[v] and w in ng[v] for u,w in H)<=r
        degcaps.append(max(i for i in range(len(vals)+1) if sum(vals[:i])<=r))
    assert 2*j<=sum(degcaps)
    # Independent exact lower envelopes of the local induced-neighborhood cost.
    caps=[]
    for v in V:
        W=sorted(set(V)-nh[v]-{v})
        costs=[]
        for k in range(len(W)+1):
            costs.append(min(sum(u in U and w in U for u,w in H) for T in combinations(W,k) for U in [nh[v]|set(T)]))
        assert costs[len(ng[v]-nh[v])]<=r
        caps.append(max(k for k,z in enumerate(costs) if z<=r))
    assert 2*j<=sum(caps)
    return int(sum(caps)<sum(degcaps))

def run():
    count=strict=0
    n=5; E=list(combinations(range(n),2)); tri=[set(combinations(t,2)) for t in combinations(range(n),3)]
    for mask in range(1<<len(E)):
        H={e for i,e in enumerate(E) if mask>>i&1}
        if any(t<=H for t in tri):continue
        R=list(set(E)-H)
        for sub in range(1<<len(R)):
            G=H|{e for i,e in enumerate(R) if sub>>i&1}
            strict+=check(n,H,G);count+=1
    print('exact labeled H subset G states:',count,'strictly tighter local degree-cap sums:',strict)
    # Local mixed-support classification (A,B,C,E). A,C are left, B,E right.
    # Every core-to-opposite-side pair is fixed; only C-E pairs optional.
    import itertools
    counts=0
    for types in itertools.product(range(4),repeat=4):
        if 2 not in types or 3 not in types:continue
        P=set(combinations(range(4),2)); optional={e for e in P if {types[e[0]],types[e[1]]}=={2,3}}
        base={e for e in P-optional if (types[e[0]]%2)!=(types[e[1]]%2)}
        for bits in range(1<<len(optional)):
            H=base|{e for i,e in enumerate(sorted(optional)) if bits>>i&1}
            best=0
            for order in itertools.permutations(P-H):
                G=set(H); score=sum(1 for e,f in combinations(H,2) if not set(e)&set(f))
                for f in order:
                    G.add(f)
                    score+=sum(not set(e)&set(f) and not any(tuple(sorted((e[0],w))) in G and tuple(sorted((e[1],w))) in G for w in range(4) if w not in e) for e in H)
                best=max(best,score)
            cap=2
            if types.count(2)==types.count(3)==1 and types.count(0)==2 and optional<=H:cap=1
            if types.count(2)==types.count(3)==1 and types.count(1)==2 and optional<=H:cap=1
            assert best<=cap,(types,H,best,cap)
            counts+=1
    print('mixed four-vertex patterns verified:',counts)
if __name__=='__main__':run()
