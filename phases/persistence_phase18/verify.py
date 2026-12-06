"""Independent direct triangle detection for the interleaved rectangle construction."""
from itertools import combinations
from math import comb
from pathlib import Path
import csv

ROOT=Path(__file__).parent

def loss(a,b,c,e):
    p=a+c; l=c*e
    return l*(l+1)//2 + c*e*p + c*a*e*(e+1)//2 + c*comb(e+1,3) - c*(c+1)//2

def orders(a,b,c,e):
    A=list(range(a)); C=list(range(a,a+c)); B=list(range(a+c,a+c+b)); E=list(range(a+c+b,a+b+c+e)); L=A+C; R=B+E
    edge=lambda x,y:tuple(sorted((x,y)))
    H=[edge(x,y) for x,y in [(x,y) for x in L for y in B]+[(x,y) for x in A for y in E]]
    M=[edge(x,y) for y in E for x in C]
    # Start the right clique with B[0], E[0], ..., E[e-1].
    K=H+M; P=H.copy()
    for j,y in enumerate(E):
        f=edge(B[0],y); K.append(f);P.append(f)
        P.extend(edge(x,y) for x in C)
        for z in E[:j]:
            f=edge(y,z);K.append(f);P.append(f)
    # Arbitrary common completion; all remaining edges are internal.
    used=set(K)
    rest=[f for f in combinations(range(a+b+c+e),2) if f not in used]
    K.extend(rest);P.extend(rest)
    assert len(K)==len(P)==comb(a+b+c+e,2) and len(set(K))==len(K) and set(K)==set(P)
    return H,M,K,P

def direct(n,order,prefix,require_normal=True):
    adj=[0]*n; live=set(); score=0
    for i,(u,v) in enumerate(order):
        common=adj[u]&adj[v]
        if i<len(prefix):
            assert not common
            live.add((u,v))
        else:
            if require_normal: assert common, (i,u,v)
            while common:
                bit=common&-common; common-=bit;w=bit.bit_length()-1
                live.discard(tuple(sorted((u,w))));live.discard(tuple(sorted((v,w))))
        adj[u]|=1<<v;adj[v]|=1<<u
        # Independent invariant: compare with direct scanning of all prefix edges seen so far.
        assert live=={(x,y) for x,y in prefix[:i+1] if not adj[x]&adj[y]}
        score+=len(live)
    return score

def main():
    rows=[]
    for n in range(4,15):
        for a in range(1,n-2):
            for b in range(1,n-a-1):
                for c in range(1,n-a-b):
                    e=n-a-b-c
                    H,M,K,P=orders(a,b,c,e)
                    qk=direct(n,K,H+M);qp=direct(n,P,H)
                    d=loss(a,b,c,e)
                    assert qk-qp==d,(a,b,c,e,qk,qp,d)
                    rows.append((n,a,b,c,e,qk,qp,d))
    with (ROOT/'results.csv').open('w') as f:
        w=csv.writer(f);w.writerow(['n','a','b','c','e','complete_score','P4_score','exact_loss']);w.writerows(rows)
    print(f'PASS: {len(rows)} positive integer quadruples, n=4..14; direct triangle detection, normal suffix legality, exact loss identity.')
    print('The shared completion is arbitrary; these finite scores are not asserted globally optimal.')
    print('Large-size examples use the proved formula, not enumeration:')
    for n in (1000,10000,100000):
        p=round(.43258404247*n);s=n//100;a=p-s;b=n-p-s
        d=loss(a,b,s,s);print(n,a,b,s,s,d,d/n**4)
if __name__=='__main__':main()
