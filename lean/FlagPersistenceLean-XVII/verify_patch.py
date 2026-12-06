from itertools import combinations, permutations
from random import Random
from math import comb, isqrt
from collections import Counter
from fractions import Fraction
import csv
rng=Random(1717)

def edge(u,v):return (min(u,v),max(u,v))
def insert(adj,f):
 u,v=f; adj[u]|=1<<v;adj[v]|=1<<u

def live(adj,H):return {f for f in H if not(adj[f[0]]&adj[f[1]])}
def score(n,H,order):
 adj=[0]*n
 for f in H:insert(adj,f)
 h=len(H);q=h*(h+1)//2
 for f in order:insert(adj,f);q+=len(live(adj,H))
 return q

def beta(Vj,Vl,H,k):
 return max((sum(all(edge(w,v) not in H for w in W) for v in Vl) for W in combinations(Vj,k)),default=0)

def compare(V,H,J,patch,order,st):
 n=sum(map(len,V));m=len(V);ix={u:j for j,W in enumerate(V) for u in W};h=len(H);D=J-H;M=comb(n,2)-len(J)
 assert H<=J and set(order)==set(combinations(range(n),2))-H
 # Check actual triangle-free target and coverage of all additions.
 adj=[0]*n
 for f in J:insert(adj,f)
 assert len(live(adj,J))==len(J)
 for u,v in D:assert (ix[u],ix[v]) in patch
 for j,l in patch:
  assert j!=l and all(edge(u,v) in J for u in V[j] for v in V[l])
 dest={j:[l for l in range(m) if (j,l) in patch or (l,j) in patch] for j in range(m)}
 B={(j,l,k):beta(V[j],V[l],H,k) for j in range(m) for l in dest[j] for k in range(1,len(V[j])+2)}
 deg={(u,l):sum(edge(u,v) in H for v in V[l] if u!=v) for u in range(n) for l in range(m)}
 # Retention thresholds may depend on the endpoint and direction.
 avail={(u,j):sum(edge(u,v) not in J for v in V[j] if v!=u) for u in range(n) for j in range(m)}
 def cost(u,j,k):return h*min(k-1,avail[u,j])+M*sum(min(deg[u,l],B[j,l,k]) for l in dest[j])
 # A threshold above all possible incidences means no retained event in this direction.
 def cap(u,j,k):return 0 if k>avail[u,j] else sum(min(deg[u,l],B[j,l,k]) for l in dest[j])
 def cost(u,j,k):return h*min(k-1,avail[u,j])+M*cap(u,j,k)
 K={(u,j):min(range(1,avail[u,j]+2),key=lambda k:cost(u,j,k)) for u in range(n) for j in range(m)}
 qh=score(n,H,order)
 for mode in ['one','uniform','optimized','random']:
  if mode=='one':T={(u,j):1 for u in range(n) for j in range(m)}
  elif mode=='uniform':
   r=1+max((min(k,B[j,l,k]) for j in range(m) for l in dest[j] for k in range(1,len(V[j])+1)),default=0)
   T={(u,j):r if dest[j] else 1 for u in range(n) for j in range(m)}
  elif mode=='optimized':T=K
  else:T={(u,j):rng.randint(1,avail[u,j]+1) if dest[j] else 1 for u in range(n) for j in range(m)}
  # Cap beta for k>available before lookup.
  R=sum(min(k-1,avail[u,j]) for (u,j),k in T.items())
  E=sum(cap(u,j,k) for (u,j),k in T.items())
  old=[0]*n;new=adj.copy()
  for f in H:insert(old,f)
  inc=Counter();kept=[];dropped=[];old_cross_loss=0;lost=0;qj=len(J)*(len(J)+1)//2
  for f in order:
   u,v=f;insert(old,f);L=live(old,H)
   if f in D:old_cross_loss+=h-len(L);continue
   j,l=ix[v],ix[u];inc[u,j]+=1;inc[v,l]+=1
   if inc[u,j]<T[u,j] or inc[v,l]<T[v,l]:dropped.append(f);continue
   kept.append(f);insert(new,f);LJ=live(new,J);qj+=len(LJ)
   bad=L-LJ;lost+=len(bad);assert len(bad)<=E
   # Independently certify the mechanism of each new death.
   for x,y in bad:
    found=False
    for a,b in [(x,y),(y,x)]:
     for w in range(n):
      if w in (a,b):continue
      if edge(a,w) in kept and edge(w,b) in D:
       jj,ll=ix[w],ix[b];assert inc[a,jj]>=T[a,jj]
       W={z for z in V[jj] if z!=a and edge(a,z) not in J and old[a]>>z&1}
       assert len(W)>=T[a,jj] and all(edge(z,b) not in H for z in W)
       assert (jj,ll) in patch or (ll,jj) in patch
       found=True
    assert found
   st['retained_events']+=1
  for f in dropped:insert(new,f);qj+=len(live(new,J))
  assert qj==score(n,J,kept+dropped)
  assert len(dropped)<=R
  assert qh-qj<=-len(D)*(len(D)+1)//2-old_cross_loss+h*len(dropped)+lost
  assert qh-qj<=-len(D)*(len(D)+1)//2+h*R+M*E
  st['threshold_checks']+=1;st['dropped_events']+=len(dropped);st['checked_lost_edges']+=lost
  if mode=='uniform':uniform=h*R+M*E
  if mode=='optimized':
   assert h*R+M*E<=uniform
   if h*R+M*E<uniform:st['optimized_strictly_better']+=1
   if -len(D)*(len(D)+1)//2+h*R+M*E<0:st['signed_certificate']+=1
 st['orders']+=1

def main():
 st=Counter()
 # All bipartite H on a 2+2 cut, all possible suffix orders, selected full target block.
 V=[[0,1],[2,3]];J={(u,v) for u in V[0] for v in V[1]};E=list(combinations(range(4),2))
 for mask in range(1<<len(J)):
  H={f for i,f in enumerate(sorted(J)) if mask>>i&1}
  for s in permutations([f for f in E if f not in H]):compare(V,H,J,{(0,1)},s,st)
 print('exhaustive n=4:',dict(st),flush=True)
 # Random arbitrary subgraphs and partial completion of triangle-free templates.
 for z in range(900):
  k=rng.randint(2,6);sizes=[rng.randint(1,3) for _ in range(k)];V=[];n=0
  for a in sizes:V.append(list(range(n,n+a)));n+=a
  template=[];A=[set() for _ in V];pairs=list(combinations(range(k),2));rng.shuffle(pairs)
  for i,j in pairs:
   if not(A[i]&A[j]) and rng.random()<.75:template.append((i,j));A[i].add(j);A[j].add(i)
  patch={f for f in template if rng.random()<.6};H=set();J=set()
  for i,j in template:
   p=rng.random()
   for u in V[i]:
    for v in V[j]:
     f=(u,v)
     if rng.random()<p:H.add(f)
     if f in H or (i,j) in patch:J.add(f)
  s=[f for f in combinations(range(n),2) if f not in H];rng.shuffle(s);compare(V,H,J,patch,s,st)
 print('all random/exhaustive:',dict(st),flush=True)
 # Orthogonality rectangle bound: exhaust all nonempty subset pairs for d<=3.
 ortho=0
 for d in range(1,4):
  N=2**d
  for a in range(1,1<<N):
   for b in range(1,1<<N):
    if all((u&v).bit_count()%2==0 for u in range(N) for v in range(N) if a>>u&1 and b>>v&1):
     assert a.bit_count()*b.bit_count()<=N;ortho+=1
 print('orthogonal rectangle checks:',ortho,flush=True)
 # Explicit finite C5 example, one patched block, no graph construction needed.
 with open('deterministic.csv','w') as file:
  w=csv.writer(file);w.writerow(['dimension','N','n','D','repair_upper','negative_gap_lower','normalized_gap_lower'])
  for d in range(4,33,2):
   N=2**d;n=5*N;D=(N*N+N)//2;R=isqrt(N);h=5*N*N-D;M=comb(n,2)-5*N*N
   repair=2*n*(h+M)*R;gap=D*(D+1)//2-repair
   w.writerow([d,N,n,D,repair,gap,str(Fraction(gap,n**4))])
   if gap>0:print('deterministic certificate d=',d,'normalized gap >=',float(Fraction(gap,n**4)),flush=True)
 print('all assertions passed')
if __name__=='__main__':main()
