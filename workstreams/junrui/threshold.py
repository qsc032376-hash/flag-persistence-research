"""Exact checks of the no-dominating-pair density constructions."""
from itertools import combinations


def check(parts, pairs, expected):
    n=sum(parts)
    adj=[0]*n
    for u,v in pairs:
        assert u!=v
        adj[u]|=1<<v
        adj[v]|=1<<u
    assert sum(x.bit_count() for x in adj)==2*expected
    for u,v in combinations(range(n),2):
        assert (adj[u]|adj[v]|1<<u|1<<v)!=(1<<n)-1
        if adj[u]>>v&1:
            assert not adj[u]&adj[v]
    seen=1
    while True:
        old=seen
        for i in range(n):
            if seen>>i&1:
                seen|=adj[i]
        if seen==old:
            break
    assert seen==(1<<n)-1

def pentagon(n):
    x=n//2
    parts=[2,n-2-x,x-2,1,1]
    group=[i for i,c in enumerate(parts) for _ in range(c)]
    check(parts,((u,v) for u,v in combinations(range(n),2)
                 if (group[u]-group[v])%5 in (1,4)),(n-1)**2//4+1)

def holes(p,q):
    k=min(p,(p+q)//3)
    a,b=p-k,q-k
    # Each of k components starts with a private left-right edge.
    # Add left leaves at some centers and right leaves at all remaining centers.
    t=min(a,k-1)
    assert b>=k-t
    missing={(i,i) for i in range(k)}
    missing.update((k+i,i%t) for i in range(a))
    missing.update((t+i%(k-t),k+i) for i in range(b))
    check([p,q],((i,p+j) for i in range(p) for j in range(q) if (i,j) not in missing),
          p*q-max(q,(2*(p+q)+2)//3))

def stars(p,q):
    missing={(i,i%2) for i in range(p)}
    check([p,q],((i,p+j) for i in range(p) for j in range(q) if (i,j) not in missing),
          p*q-p)

if __name__=='__main__':
    assert __debug__
    total=star_count=0
    for n in range(8,81):
        pentagon(n)
        for p in range(3,n//2+1):
            if p>=4:
                stars(p,n-p)
                star_count+=1
            if min(p,n//3)>=3:
                holes(p,n-p)
                total+=1
    print('one-sided stars',star_count)
    print('PASS: 73 pentagon blow-ups and',total,'bipartite constructions')
