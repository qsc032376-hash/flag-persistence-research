"""Independent Python replay of afc_counterexample.cpp (different data structures:
integer bitsets, recomputing every live original from scratch at each step)."""
import sys
from common import Sstar
s,c,e,v=map(int,sys.argv[1:5]); n=s+c+e+v; p=s+c; q=e+v
X=range(0,s); C=range(s,p); Y=range(p,p+e); U=range(p+e,n)
adj=[0]*n
H=[(a,b) for a in range(p) for b in range(p,n) if not (a<s and b<p+e)]
for a,b in H: adj[a]|=1<<b; adj[b]|=1<<a
h=len(H); Q=h*(h+1)//2
order=[]
order+=[(Y[i],Y[j]) for i in range(e) for j in range(i)]
order+=[(U[i],Y[j]) for i in range(v) for j in range(e)]
order+=[(C[i],C[j]) for i in range(c) for j in range(i)]
order+=[(U[i],U[j]) for i in range(v) for j in range(i)]
order+=[(a,b) for a in range(n) for b in range(a+1,n)]
seen=set((min(a,b),max(a,b)) for a,b in H)
alive=set(H)
for a,b in order:
    key=(min(a,b),max(a,b))
    if key in seen: continue
    seen.add(key); adj[a]|=1<<b; adj[b]|=1<<a
    alive={(x,y) for (x,y) in alive if not (adj[x]&adj[y])}
    Q+=len(alive)
m=s*e; KQ=p*q*(p*q+1)//2+Sstar(p,q)
print("Q",Q,"AFC",KQ-m*(m+1)//2,"diff",Q-(KQ-m*(m+1)//2))
