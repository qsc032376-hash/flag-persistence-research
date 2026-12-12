"""Small exact cover tables and the constant-size terminal certificate."""
from functools import cache

A,B,C=1,2,4
choose2=lambda x: x*(x-1)//2

def moves(o,p,q,c):
    if o:
        yield o-1,p+1,q,c
        yield o-1,p,q+1,c
    if p:
        yield o,p-1,q,c
    if q:
        yield o,p,q-1,c
    for b in (A,B,C):
        if not c&b:
            yield o,p,q,c|b

def local(o,p,q,c,nonempty_leaves):
    # Return the largest savings excluding absent leaf pairs.
    # y,z = membership of 02,13 in the reverse cover.
    # x = membership of 01.
    a,b,cc = (bool(c&j) for j in (A,B,C))
    g = 0 if a and b else 1 if (a or b or cc) else 2
    return max(
        3-x-y-z + p*(y and not b) + q*(z and not a) + g*o
        for x in (0,1) for y in (0,1) for z in (0,1)
        if (x or not nonempty_leaves)
        and (not a or (y and (x or z)))
        and (not b or (z and (x or y)))
        and (not cc or (y and z))
    )

@cache
def deficit(o,p,q,c):
    return choose2(o) + local(o,p,q,c,True)

@cache
def tail(o,p,q,c):
    return deficit(o,p,q,c) + max((tail(*v) for v in moves(o,p,q,c)), default=0)

# Rank 2k-6 at left. The call includes this rank's own weight.
starts = [(o,p,6+c.bit_count()-2*o-p,c)
          for c in range(8)
          for o in range((6+c.bit_count())//2+1)
          for p in range(6+c.bit_count()-2*o+1)]
best = max(tail(*v) for v in starts)
assert best == sum([11,7,7,4,4,2,2,1,0,0]) == 38
print("Unrestricted k>=10: max terminal savings =", best, "start cases =", len(starts))

def exact_small(k):
    @cache
    def J(o,p,q,c):
        ans=0
        for x in moves(o,p,q,c):
            z,u,v,b=x
            savings=choose2(z)+local(z,u,v,b,z<k)
            ans=max(ans,savings+J(*x))
        return ans
    h=2*k+3
    return h*(h+1)//2+J(k,0,0,0)

def greedy_score(n):
    H=[(0,3),(1,2),(2,3)]+[(u,i) for u in (0,1) for i in range(4,n)]
    adj=[0]*n
    for u,v in H:
        adj[u]|=1<<v
        adj[v]|=1<<u
    order=[(0,2),(1,3)]
    for i in range(4,n):
        order.extend([(2,i),(3,i)])
        order.extend((j,i) for j in range(4,i))
    order.append((0,1))
    assert len(H)+len(order)==n*(n-1)//2
    score=len(H)*(len(H)+1)//2
    living=H
    for u,v in order:
        assert not (adj[u]>>v)&1
        adj[u]|=1<<v
        adj[v]|=1<<u
        living=[(a,b) for a,b in living if not adj[a]&adj[b]]
        score+=len(living)
    return score

for n in range(5,14):
    assert exact_small(n-4)==greedy_score(n)==(n-3)*(n*n+5)//3
print("Exact small table n=5..13:",[exact_small(n-4) for n in range(5,14)])
for n in (14,30,100,200,300):
    q=greedy_score(n)
    assert q==(n-3)*(n*n+5)//3
    print("n =",n,"certified Q* =",q)
