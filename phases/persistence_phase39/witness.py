from itertools import combinations
from math import comb
from pathlib import Path
import csv

def score(n,H,order):
    adj=[0]*n; live=[0]*n
    for u,v in H:
        adj[u]|=1<<v;adj[v]|=1<<u
        live[u]|=1<<v;live[v]|=1<<u
    T=len(H);Q=T*(T+1)//2
    for u,v in order:
        w=adj[u]&adj[v];assert w
        for x in (u,v):
            killed=live[x]&w
            T-=killed.bit_count();live[x]^=killed
            while killed:
                bit=killed&-killed;killed^=bit;y=bit.bit_length()-1
                live[y]^=1<<x
        adj[u]|=1<<v;adj[v]|=1<<u
        Q+=T
    return Q,T

def witness(p,b):
    # C,D,E are singleton classes. A* is the last vertex of A.
    a=p-1;n=p+b+2
    A=list(range(a));B=list(range(a,a+b));C=[a+b];D=[a+b+1];E=[a+b+2];v=A[-1]
    def cross(X,Y):return [tuple(sorted((x,y))) for x in X for y in Y]
    H=set(cross(A,B)+cross(B,C)+cross(C,D)+cross(D,E)+cross(E,A))
    early=cross(C,E)+cross(A[:-1],D)
    core=list(combinations(sorted(A[:-1]+C),2))+list(combinations(B,2))
    late=cross([v],D)
    orig=early+core+late;packed=early+late+core
    s1,t1=score(n,H,orig);s2,t2=score(n,H,packed)
    assert t1==t2==0
    expected=comb(p-1,2)+comb(b,2)-p*b
    assert s1-s2==expected and expected>0
    return [n,p,b,a,1,1,1,len(core),p*b,s1,s2,s1-s2]
rows=[witness(p,b) for p,b in [(4,9),(40,58),(173,225),(433,565)]]
with (Path(__file__).parent/'witness.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['n','p','b','a','c','d','e','core_events','core_prefix_edges','original_score','packed_score','original_advantage']);w.writerows(rows)
for row in rows:print(row)
print('All explicit witness formulas independently verified by bitset triangle detection.')
