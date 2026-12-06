"""Exact rational constants and finite GF(2) rank/cleaning checks.
The triangle-removal lemma and continuous proof are mathematical, not verified by these tests.
"""
from fractions import Fraction as F
from itertools import combinations
from random import Random
from pathlib import Path
import csv
P=Path(__file__).parent
K=300; tau=F(1,4000); sigma=F(1,10000); S0=F(1,64)
C=F(64,3)/(S0-2*tau)
checks={
 'early_threshold':S0>7*tau,
 'early_quadratic_denominator':S0>2*tau,
 'smoothing':(3*F(2,5)-16*tau)**2/48>=F(1,64),
 'smoothing_charge':tau<=F(1,64),
 'early_sorting':3*16*tau**3<=F(9,51200),
 'early_plateau':4*tau<3*F(2,5)/4,
 'g_squared_plateau':F(243,1024)*F(2,5)>=F(9,100),
 'g_squared_tail':3*F(2,5)/4>=F(9,100),
 'g_over_q_range':F(3,16)*F(3,5)**2<F(2,5)**2,
 'horizontal_cutoff':F(3,40)*K>=7*4*F(3,5),
 'horizontal_charge':F(3,80)*K>=3*F(7,2),
 'vertical_charge':F(9,320)*K-F(21,10)>=3*F(7,2)*F(3,5),
 'terminal_activation':K*tau<=F(1,5),
 'terminal_disjoint':F(2,5)-K*tau>4*tau,
 'terminal_weight':2*F(2,5)/(F(2,5)-K*tau)<=F(5,2),
 'terminal_slack':F(6,25)-(7*K+1)*tau**2-2*tau>=F(47,200),
 'terminal_charge':3*(K+7)*tau<F(47,200),
 'legal_strict':2*C*tau**2<F(1,10),
 'arbitrary_quartic':F(1,2)-2*C*sigma>=F(1,5),
}
assert all(checks.values()),checks
print('Exact rational constant checks:',len(checks),'/',len(checks))
print('C =',C,'=',float(C))
print('Legal radius:',tau,'arbitrary prefix-only radius:',sigma)
print('Terminal charge coefficient:',float(3*(K+7)*tau))
print('Arbitrary quartic coefficient:',float(F(1,2)-2*C*sigma))

def rank(rows):
    basis={}
    for x in rows:
        while x:
            b=x.bit_length()-1
            if b in basis:x^=basis[b]
            else:basis[b]=x;break
    return len(basis)

def edge(u,v):return (min(u,v),max(u,v))

def check_state(n,H,order,labels,base,threshold):
    G=H|set(order); adj=[set() for _ in range(n)]
    for u,v in G:adj[u].add(v);adj[v].add(u)
    common={f:adj[f[0]]&adj[f[1]] for f in G}
    heavy={f for f in G if len(common[f])>threshold}
    light=H-heavy
    # Greedy hitting sample, independent of the witness selection below.
    S=set(); pending=set(heavy)
    while pending:
        w=max(range(n),key=lambda x:sum(x in common[f] for f in pending))
        S.add(w);pending={f for f in pending if w not in common[f]}
    outside={f for f in G if not (set(f)&S)}
    ids={f:i for i,f in enumerate(sorted(G))}
    def tri(u,v,w):return sum(1<<ids[f] for f in [edge(u,v),edge(u,w),edge(v,w)])
    proj=sum(1<<ids[f] for f in outside)
    rows=[]
    for u,v in sorted(heavy&outside):
        w=min(common[(u,v)]&S);rows.append(tri(u,v,w)&proj)
    # Chronological triangle witnesses for every light suffix edge outside S.
    prior=set(H)
    for u,v in order:
        witnesses=[w for w in range(n) if w not in (u,v) and edge(u,w) in prior and edge(v,w) in prior]
        assert witnesses
        if (u,v) in outside-heavy:rows.append(tri(u,v,witnesses[0])&proj)
        prior.add((u,v))
    target=len(heavy&outside)+len((G-H)&(outside-heavy))
    assert rank(rows)==target
    triangles=[tri(u,v,w) for u,v,w in combinations(range(n),3) if all(f in G for f in (edge(u,v),edge(u,w),edge(v,w)))]
    r=rank(triangles)
    assert r>=target
    assert len(G)-r<=len(light)+len(G-outside)
    # Two-prefix triangle cleaning. For every (vertex, class) triggered by a light prefix edge,
    # remove its suffix edges into that class. Check that no remaining light edge has a two-prefix witness.
    triggers=set()
    for u,v in light:
        for x,y in [(u,v),(v,u)]:
            for k in range(max(labels)+1):
                if edge(labels[y],k) in base:triggers.add((x,k))
    D=set()
    for u,k in triggers:
        block={edge(u,w) for w in adj[u] if labels[w]==k}
        assert block.isdisjoint(H) and len(block)<=threshold
        D|=block
    assert len(D)<=len(triggers)*threshold
    clean=G-D
    for u,v in light:
        for w in common[(u,v)]:
            f,g=edge(u,w),edge(v,w)
            if (f in H)^(g in H):assert not (f in clean and g in clean)
    return len(rows),len(D),len(light),len(S)

rng=Random(20261205)
results=[]
for name,counts,base in [
 ('P4',(2,3,2,2),{(0,1),(1,2),(2,3)}),
 ('P4',(3,4,2,3),{(0,1),(1,2),(2,3)}),
 ('C5',(2,2,2,2,2),{(0,1),(1,2),(2,3),(3,4),(0,4)}),
 ('C5',(1,3,2,4,3),{(0,1),(1,2),(2,3),(3,4),(0,4)}),
 ('K2',(5,7),{(0,1)}),
 ('C7',(1,2,1,2,1,2,1),{(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(0,6)})]:
    labels=[i for i,c in enumerate(counts) for _ in range(c)];n=len(labels)
    all_edges=set(combinations(range(n),2));H={f for f in all_edges if edge(labels[f[0]],labels[f[1]]) in base}
    state_count=rank_rows=removed=nonzero=0; completed=0
    for trial in range(20):
        G=set(H);pending=sorted(all_edges-H);rng.shuffle(pending);order=[]
        while pending:
            ix=next((i for i,(u,v) in enumerate(pending) if any(w not in (u,v) and edge(u,w) in G and edge(v,w) in G for w in range(n))),None)
            if ix is None:break
            f=pending.pop(ix);G.add(f);order.append(f)
            for threshold in (1,2,3):
                r,d,l,s=check_state(n,H,order,labels,base,threshold)
                state_count+=1;rank_rows+=r;removed+=d;nonzero+=int(d>0)
        completed+=int(not pending)
    results.append(dict(family=name,n=n,counts=':'.join(map(str,counts)),trials=20,complete=completed,checks=state_count,independent_rank_rows=rank_rows,removed_suffix_edges=removed,nonzero_cleaning=nonzero))
with (P/'results.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=list(results[0]));w.writeheader();w.writerows(results)
for key in ('trials','complete','checks','independent_rank_rows','removed_suffix_edges','nonzero_cleaning'):
    print(key,sum(r[key] for r in results))
print('All checks passed. Finite tests are supplemental, not proof of the removal lemma or integral estimates.')
