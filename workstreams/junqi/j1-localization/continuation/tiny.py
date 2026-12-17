"""L19. Every suffix on K22 and one isolate, with actual post-state charges."""
from itertools import combinations, permutations
from collections import Counter
if not __debug__:
    raise RuntimeError("enable assertions")
H={(0,2),(0,3),(1,2),(1,3)}
suf=sorted(set(combinations(range(5),2))-H)
hist=Counter()
examples={}
for order in permutations(suf):
    A=[set() for i in range(5)]
    for x,y in H:
        A[x].add(y)
        A[y].add(x)
    total=10
    U,V,P,Q=set(),set(),set(),set()
    curve=[]
    prev=H
    for x,y in order:
        A[x].add(y)
        A[y].add(x)
        if y==4:
            (P if x<2 else Q).add(x)
        else:
            (U if x<2 else V).update([x,y])
        live={(i,j) for i,j in H if not A[i]&A[j]}
        assert live<=prev
        prev=live
        assert live=={(i,j) for i,j in H if i not in U and j not in V and not (i in P and j in Q)}
        curve.append(len(live))
        total+=len(live)
    hist[total]+=1
    examples.setdefault(total,(order,curve))
assert sum(hist.values())==720
print('histogram',sorted(hist.items()))
for k in (min(hist),max(hist)):
    print('score',k,'order,live counts',examples[k])
