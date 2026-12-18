"""Exact scan of K_{p,q} minus hole sets with prescribed maximum missing degrees.
Enumerates hole sets with every row missing <= rA and every column <= rB, up to
row/column permutation (canonical form via sorted bipartite adjacency), for m <= mmax.
Usage: python3 scan_caps.py p q rA rB mmax"""
import sys, itertools
from common import qstar_batch, biclique_Q, bip_edges

def canon(p,q,M):
    """Exact canonical form up to row and column permutations: for each row
    permutation the multiset of column signatures determines the matrix up to
    column permutation; take the minimum over row permutations."""
    best=None
    for pr in itertools.permutations(range(p)):
        cols=tuple(sorted(tuple(sorted(pr[i] for i,j in M if j==c)) for c in range(q)))
        if best is None or cols<best: best=cols
    # rebuild a representative hole set from the canonical column signatures
    return tuple(sorted((i,c) for c,sig in enumerate(best) for i in sig))

p,q,rA,rB,mmax=map(int,sys.argv[1:6])
BQ=biclique_Q(p,q)
cells=[(i,j) for i in range(p) for j in range(q)]
worst=None; count=0
for m in range(1,mmax+1):
    seen=set(); insts=[]; Ms=[]
    for M in itertools.combinations(cells,m):
        if max(sum(1 for i,j in M if i==a) for a in range(p))>rA: continue
        if max(sum(1 for i,j in M if j==b) for b in range(q))>rB: continue
        c=canon(p,q,M)
        if c in seen: continue
        seen.add(c); insts.append((p+q,bip_edges(p,q,c),[(i,p+j) for i,j in c])); Ms.append(c)
    res=qstar_batch(insts)
    for c,r in zip(Ms,res):
        Q,V0,Vf=r; h=p*q-m
        FF=h*(h+1)//2+m*h+Vf; base=BQ-m*(m+1)//2
        count+=1
        print(f"m={m} Q*={Q} FF={FF} base={base} excess={Q-base} FFgap={Q-FF} M={list(c)}")
        if worst is None or Q-base>worst[0]: worst=(Q-base,c)
print("# p q rA rB",p,q,rA,rB,"instances",count,"max excess",worst)
