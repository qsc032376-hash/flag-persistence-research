"""Exact Q-homology check using spanning-tree cycle coordinates and rational elimination."""
from verify import order, profile
from itertools import combinations
from fractions import Fraction

def beta(n,E):
    # A spanning forest gives a basis of cycle space indexed by nonforest edges.
    parts=[{i} for i in range(1,n+1)];forest=set()
    for u,v in sorted(E):
        A=next(s for s in parts if u in s);B=next(s for s in parts if v in s)
        if A is not B:
            parts.remove(A);parts.remove(B);parts.append(A|B);forest.add((u,v))
    chords=sorted(E-forest);ix={e:i for i,e in enumerate(chords)};basis={}
    for u,v,w in combinations(range(1,n+1),3):
        tri=[((u,v),1),((v,w),1),((u,w),-1)]
        if not all(e in E for e,c in tri):continue
        x={ix[e]:Fraction(c) for e,c in tri if e in ix}
        while x:
            j=min(x);a=x[j]
            if j not in basis:
                basis[j]={k:v/a for k,v in x.items()};break
            for k,v in basis[j].items():
                z=x.get(k,0)-a*v
                if z:x[k]=z
                else:x.pop(k,None)
    return len(chords)-len(basis)

for n in (12,14,21):
    for u in (False,True):
        E=set();p=[0]
        for e in order(n,u)[0]:E.add(e);p.append(beta(n,E))
        assert p==profile(n,u)
        print(n,'unbalanced' if u else 'balanced',sum(p),'exact Q profile verified')
