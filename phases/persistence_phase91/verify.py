from itertools import combinations
from pathlib import Path
import ctypes,csv,networkx as nx,random
P=Path(__file__).parent
lib=ctypes.CDLL(str(P/'exact.so'));lib.order.argtypes=[ctypes.c_int,ctypes.c_uint64,ctypes.POINTER(ctypes.c_int)];lib.order.restype=ctypes.c_int

def stats(n,H,O):
 adj=[0]*n;alive=set();success=[];death=[]
 for f in O:
  i,j=f;before=alive.copy();adj[i]|=1<<j;adj[j]|=1<<i
  if f in H:alive.add(f)
  alive={e for e in alive if not adj[e[0]]&adj[e[1]]}
  success.extend((e,f) for e in alive);death.extend((e,f) for e in before-alive)
 return success,death

def canon(i,j):return tuple(sorted((i,j)))
def clone(n,H,O,u,v):
 J=set();Z=[]
 for f in O:
  if v in f:continue
  Z.append(f)
  if f in H:J.add(f)
  if u in f:
   g=canon(v,f[0] if f[1]==u else f[1]);Z.append(g)
   if f in H:J.add(g)
 Z.append(canon(u,v))
 assert len(Z)==len(set(Z))==n*(n-1)//2 and set(Z[:len(J)])==J
 return J,Z

def check(n,H,O,u,v,original):
 S,D=original;R=[f for f in O if v not in f];H0={e for e in H if v not in e};s,d=stats(n,H0,R)
 a=sum(u in e or u in f for e,f in s);b=sum(u in e and u in f for e,f in s);k=sum(u in e and u in f for e,f in d);deg=sum(u in e for e in H0)
 formula=len(s)+a+2*b-deg+k
 J,Z=clone(n,H,O,u,v);actual=len(stats(n,J,Z)[0]);assert formula==actual,(n,H,u,v,formula,actual)
 A=sum(u in e+f and v not in e+f for e,f in S);V=sum(v in e+f and u not in e+f for e,f in S);B=sum(u in e+f and v in e+f for e,f in S)
 W=sum(u in e and u in f and v not in e+f for e,f in S);K=sum(u in e and u in f and v not in e+f for e,f in D)
 bound=len(S)+A-V-B+2*W-deg+K
 assert actual>=bound
 return bound,actual,len(s)-sum(v not in e+f for e,f in S)

def main():
 rng=random.Random(951);rtests=0
 for _ in range(500):
  n=rng.randrange(3,13);edges=list(combinations(range(n),2));rng.shuffle(edges);H=set();adj=[set() for _ in range(n)]
  for i,j in edges:
   if rng.random()<.7 and not adj[i]&adj[j]:H.add((i,j));adj[i].add(j);adj[j].add(i)
  O=list(H)+[e for e in edges if e not in H];S=stats(n,H,O)
  for u,v in rng.sample([e for e in edges if e not in H],min(5,len(edges)-len(H))):
   for a,b in [(u,v),(v,u)]:check(n,H,O,a,b,S);rtests+=1
 print('random exact formula tests',rtests,flush=True)
 rows=[];tested=0
 graphs=[g for g in nx.graph_atlas_g() if 3<=len(g)<=7 and nx.is_connected(g) and not any(nx.triangles(g).values())]
 graphs += [g for g in (nx.from_graph6_bytes(x.strip()) for x in open(P/'graphs8.g6','rb')) if nx.is_connected(g)]
 for g in graphs:
  n=len(g);H={canon(*e) for e in g.edges()};E=list(combinations(range(n),2));mask=sum(1<<i for i,e in enumerate(E) if e in H);buf=(ctypes.c_int*(len(E)-len(H)))();q=lib.order(n,mask,buf);O=sorted(H)+[E[i] for i in buf];S=stats(n,H,O);assert len(S[0])==q
  best=bestb=-1;cnt=0;resc=0
  for u,v in nx.non_edges(g):
   if set(g[u])==set(g[v]):continue
   for a,b in [(u,v),(v,u)]:
    if g.degree(a)<g.degree(b):continue
    J,Z=clone(n,H,O,a,b);G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(J)
    if not nx.is_connected(G):continue
    bnd,val,r=check(n,H,O,a,b,S);best=max(best,val);bestb=max(bestb,bnd);cnt+=1;resc+=r;tested+=1
  rows.append([n,nx.to_graph6_bytes(g,header=False).decode().strip(),len(H),q,cnt,bestb,best,resc])
 with open(P/'constructive.csv','w') as f:
  w=csv.writer(f);w.writerow(['n','g6','h','optimal','directions','best_direct_bound','best_constructed','resurrected_pairs_sum']);w.writerows(rows)
 for n in range(3,9):
  x=[r for r in rows if r[0]==n and r[4]];print(n,'noncomplete',len(x),'direct strict',sum(r[5]>r[3] for r in x),'construct strict',sum(r[6]>r[3] for r in x),'construct equal',sum(r[6]==r[3] for r in x),'directions',sum(r[4] for r in x),flush=True)
 print('total directions',tested,'all assertions passed',flush=True)
if __name__=='__main__':main()
