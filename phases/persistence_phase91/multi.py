from verify import *
from math import comb
import ast
# r copies of u in place of u, using fresh labels and delaying all internal clone edges.
def duplicate(n,H,O,u,r):
 copies=[u]+list(range(n,n+r-1));J=set();Z=[]
 for f in O:
  if u not in f:es=[f]
  else:es=[canon(c,f[0] if f[1]==u else f[1]) for c in copies]
  Z.extend(es)
  if f in H:J.update(es)
 Z.extend(combinations(copies,2));Z=[canon(*f) for f in Z]
 assert len(Z)==len(set(Z))==comb(n+r-1,2)
 return J,Z
rng=random.Random(9191);checks=0;events=0
for _ in range(400):
 n=rng.randrange(3,11);E=list(combinations(range(n),2));rng.shuffle(E);H=set();adj=[set() for _ in range(n)]
 for a,b in E:
  if rng.random()<.7 and not adj[a]&adj[b]:H.add((a,b));adj[a].add(b);adj[b].add(a)
 O=list(H)+[e for e in E if e not in H];S,D=stats(n,H,O);u=rng.randrange(n)
 R=sum(u in e+f for e,f in S);B=sum(u in e and u in f for e,f in S);K=sum(u in e and u in f for e,f in D);d=len(adj[u]);vals=[]
 for r in range(1,6):
  J,Z=duplicate(n,H,O,u,r);val=len(stats(n+r-1,J,Z)[0]);assert val==len(S)+(r-1)*R+comb(r,2)*(2*B-d+K);vals.append(val);checks+=1;events+=len(Z)
 assert all(vals[i+2]-2*vals[i+1]+vals[i]==2*B-d+K>=0 for i in range(3))
print('multiplicity tests',checks,'insertion events',events,'all assertions passed')
row=list(csv.DictReader(open(P/'ties.csv')))[-1];g=nx.from_graph6_bytes(row['g6'].encode());n=len(g);perm,u,v,h,suf=ast.literal_eval(row['witness']);H={canon(perm[i],perm[j]) for i,j in g.edges()};O=sorted(H)+suf;J,Z=clone(n,H,O,u,v);q=len(stats(n,J,Z)[0]);assert q==155 and len(J)==16
best=q;swap=None;tries=0
for i,j in combinations(range(len(J),len(Z)),2):
 T=Z.copy();T[i],T[j]=T[j],T[i];s=len(stats(n,J,T)[0]);tries+=1
 if s>best:best=s;swap=(i,j,Z[i],Z[j]);order=T
print('last tie clone prefix',len(J),'before',q,'after best swap',best,'swap',swap,'checked',tries)
if swap:
 print('explicit improved suffix',order[len(J):])
