"""Direct rank proof for one connected n=8 instance; no action-subset DP."""
from itertools import combinations
if not __debug__: raise RuntimeError("Do not run with -O.")
H=[tuple(map(int,w)) for w in "03 04 05 06 07 12 14 15 16 17 23".split()]
actions=sorted(set(combinations(range(8),2))-set(H))
idx={a:1<<i for i,a in enumerate(actions)}
def bit(u,v):return idx.get(tuple(sorted((u,v))),0)
F=[[bit(u,w)|bit(v,w) for w in range(8) if w not in (u,v)] for u,v in H]
assert all(all(row) and sum(row)==sum(set(row)) for row in F)
for row in F:
    for a,b in combinations(row,2):assert not a&b
def kappa(S):
    U=0; fam=[R for i,R in enumerate(F) if (S>>i)&1]
    for R in fam:
        for m in R:
            if m.bit_count()==1:U|=m
    used=U; best=greedy=0
    for R in fam:
        best=max(best,sum(1 for m in R if not m&U))
        for m in R:
            if not m&used:
                used|=m;greedy+=1
    return U.bit_count()+max(best,greedy)
D=[0]
for S in range(1,1<<len(H)):
    D.append(kappa(S)+min(D[S^(1<<j)] for j in range(len(H)) if (S>>j)&1))
print("rank table",len(D),"entries, lower bound",D[-1])
assert D[-1]==138 and 17*11-D[-1]==49
order=[tuple(map(int,w)) for w in "27 26 13 67 37 36 02 57 56 35 25 47 46 45 34 24 01".split()]
assert sorted(order)==actions
adj=[set() for _ in range(8)]
def put(u,v):
    adj[u].add(v);adj[v].add(u)
for e in H:put(*e)
assert all(not(adj[u]&adj[v])for u,v in H)
path=[]
for e in order:
    put(*e)
    path.append(sum(not(adj[u]&adj[v])for u,v in H))
print("live path",path,"sum",sum(path))
assert sum(path)==49
print("PASS: optimum",66+sum(path))
