"""Independent checks of the two-piece integral decomposition, no packages."""
from itertools import combinations
from verify import matrix, unit_smith
from random import Random

def check(n, E):
    adj=[{i} for i in range(n)]
    for i,j in E:
        adj[i].add(j)
        adj[j].add(i)
    centers=next(((i,j) for i,j in combinations(range(n),2)
                  if len(adj[i]|adj[j])==n),None)
    if centers is None:
        return False
    a,b=centers
    A=adj[a]-{b}
    B=set(range(n))-A
    cross={(i,j) for i in A for j in B if j in adj[i]}
    c=0
    while cross:
        stack=[cross.pop()]
        c+=1
        while stack:
            i,j=stack.pop()
            follow={(x,y) for x,y in cross if
                    (x==i and y in adj[j]) or (y==j and x in adj[i])}
            cross-=follow
            stack.extend(follow)
    d,cols=matrix(n,E)
    units,rest=unit_smith(d,cols)
    assert all(not any(row) for row in rest)
    assert d-units==max(0,c-1)
    return True

if __name__=='__main__':
    assert __debug__
    for n in range(2,7):
        edges=list(combinations(range(n),2))
        count=sum(check(n,[e for j,e in enumerate(edges) if mask>>j&1])
                  for mask in range(1<<len(edges)))
        print(n,count,'dominated labeled graphs checked')
    rng=Random(1314)
    for n in range(7,16):
        for _ in range(50):
            E={(rng.randrange(2),j) for j in range(2,n)}
            E.update(e for e in combinations(range(n),2) if rng.randrange(3)==0)
            assert check(n,E)
    print('450 further seeded examples passed')
