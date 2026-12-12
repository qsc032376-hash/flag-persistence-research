"""Integer torsion certificates and finite checks of the packing construction."""
from itertools import combinations,product
from collections import defaultdict
from math import gcd,comb
from verify import matrix,unit_smith,beta
from pathlib import Path
import json

def gadget(k,r):
    m=k*r
    cross=[(i,m+j) for i in range(m) for j in range(k+1) if i%k!=j]
    def cycle(start,size):
        return [tuple(sorted((i+start,(i+1)%size+start))) for i in range(size)]
    return m+k+1,cross,cycle(m,k)+cycle(0,m)

def certificate(n,E):
    dim,cols=matrix(n,E)
    pivots,rest=unit_smith(dim,cols)
    assert len(rest)<=1
    return dim-pivots,gcd(*(rest[0] if rest else []))

def check():
    for k,r in [(4,2),(4,3),(4,4),(4,5),(5,2),(6,3),(7,2)]:
        n,H,S=gadget(k,r)
        assert certificate(n,H+S)==(1,r)
        print('k,r,n,edges,cyclic order',k,r,n,len(H+S),r)
        if (k,r)!=(4,2):
            continue
        assert all(certificate(n,[e for e in H+S if v not in e])==(1,0) for v in range(n))
        prefix=H+S+[(0,8)]
        order=prefix+[e for e in combinations(range(n),2) if e not in prefix]
        adj=[set() for _ in range(n)]
        for i,(a,b) in enumerate(order):
            assert bool(adj[a]&adj[b])==(i>=len(H))
            adj[a].add(b)
            adj[b].add(a)
        profiles={str(p):[beta(n,order[:i],p) for i in range(1,len(order)+1)] for p in (0,2,3)}
        diff=[i+1 for i,(x,y) in enumerate(zip(profiles['2'],profiles['0'])) if x!=y]
        assert diff==[44] and profiles['0']==profiles['3']
        totals={p:sum(v) for p,v in profiles.items()}
        print('all 13 deletions have H1=Z. Totals',totals,'sensitive stages',diff)
        Path(__file__).with_name('winding13.json').write_text(json.dumps(dict(
            order=order,profiles=profiles,totals=totals),indent=2)+'\n')

def packing():
    k=13
    for d,m in [(2,3),(3,3),(4,3),(3,5)]:
        B=k*m
        spheres=defaultdict(list)
        for v in product(range(m),repeat=d):
            spheres[sum(x*x for x in v)].append(sum(x*B**i for i,x in enumerate(v)))
        D=max(spheres.values(),key=len)
        for a,b in combinations(range(1,k),2):
            assert all((a*x+(b-a)*y)%b or (a*x+(b-a)*y)//b not in D
                       for x in D for y in D if x!=y)
        print('d,m,slopes,blocks',d,m,len(D),len(D)*B**d)
    # Explicit nontrivial miniature packing, every triangle inspected.
    slopes=[1,39]
    adj=defaultdict(set)
    owner={}
    for x in range(60):
        for a in slopes:
            block=[(i,x+i*a) for i in range(k)]
            for u,v in combinations(block,2):
                assert (u,v) not in owner
                owner[u,v]=(x,a)
                adj[u].add(v)
                adj[v].add(u)
    t=0
    for (u,v),o in owner.items():
        for w in adj[u]&adj[v]:
            if v<w:
                assert owner[u,w]==owner[v,w]==o
                t+=1
    assert t==120*comb(k,3)
    print('explicit complete block packing:',len(adj),'vertices,',len(owner),'edges,',t,'triangles')
if __name__=='__main__':
    assert __debug__
    check()
    packing()
    print('PASS')
