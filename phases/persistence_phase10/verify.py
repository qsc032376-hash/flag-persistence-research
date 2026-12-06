from fractions import Fraction as F
import csv,itertools,functools
from pathlib import Path
import networkx as nx
P=Path(__file__).parent
# Exact density certificate, with right-endpoint lower Riemann sum.
h=F(389,2000); L=(F(1,4)-h)**2/2;t0=F(1,4)
for i in range(1001,1231):
 u=F(i,1000);t=(u**4-u**2+2*u)/(2*(1+u*u)**2);e=u/(1+u*u)**2
 assert t>t0
 L+=(t-t0)*max(F(0),e-h);t0=t
U=F(1,48)+F(355,113*128)-L
assert U<F(437272,10**7)
print('density threshold',h,'loss',float(L),'upper',float(U))
# Twin merging obstruction, two vs three types with equal total partition masses.
merged=F(1,32)+F(1,8)*F(1,4)/3
split=F(1,32)+F(9,128)*F(1,8)+F(1,8)*F(1,16)/3
assert merged==F(1,24) and split==F(131,3072) and split-merged==F(1,1024)
print('twin merge',merged,split,split-merged)
# Independent implementation: use graph adjacency directly rather than triangle requirement masks.
rows=list(csv.DictReader((P/'prefix_results.csv').open())); count=0
for r in rows:
 n=int(r['n']);
 if n>6:continue
 H=nx.from_graph6_bytes(r['graph6'].encode()); prefix=frozenset(tuple(sorted(e)) for e in H.edges()); allE=frozenset(itertools.combinations(range(n),2)); h=len(prefix)
 def tri(e,g):
  u,v=e;return any(tuple(sorted((u,w))) in g and tuple(sorted((v,w))) in g for w in range(n) if w not in e)
 @functools.lru_cache(None)
 def future(g):
  if g==allE:return 0
  vals=[]
  for e in allE-g:
   if tri(e,g):
    nxt=g|{e};v=future(nxt)
    if v>=0:vals.append(sum(not tri(f,nxt) for f in nxt)+v)
  return max(vals,default=-1)
 assert h*(h+1)//2+future(prefix)==int(r['exact_normal_suffix_Q']);count+=1
print('independent exact prefix checks',count)
