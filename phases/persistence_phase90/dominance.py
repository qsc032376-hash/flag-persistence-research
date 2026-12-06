"""Exact residual-witness dominance DP for arbitrary triangle-free prefixes."""
from functools import lru_cache
from itertools import combinations
from pathlib import Path
from ctypes import CDLL,c_int,c_uint64
import csv,networkx as nx
P=Path(__file__).parent
lib=CDLL(str(P/'exact.so'));lib.solve.argtypes=[c_int,c_uint64];lib.solve.restype=c_int

def bits(s):
 while s:
  b=s&-s;s^=b;yield b

def problem(n,H):
 H=set(H);E=list(combinations(range(n),2));M=[e for e in E if e not in H];idx={e:1<<i for i,e in enumerate(M)}
 witnesses=[tuple(idx.get(tuple(sorted((u,z))),0)|idx.get(tuple(sorted((v,z))),0) for z in range(n) if z not in (u,v)) for u,v in sorted(H)]
 assert all(all(w for w in ws) for ws in witnesses)
 full=(1<<len(M))-1
 @lru_cache(None)
 def live(s):
  return sum(1<<j for j,ws in enumerate(witnesses) if all(w&s!=w for w in ws))
 return M,full,live

def solve(n,H,prune=True,return_order=False):
 M,full,live=problem(n,H);tested=removed=branches=0;choices={}
 @lru_cache(None)
 def dp(s):
  nonlocal tested,removed,branches
  L=live(s)
  if not L:return 0
  rem=list(bits(full^s));L1={f:live(s|f) for f in rem}
  if prune:
   # f is safer than g iff the live set after f contains that after g,
   # even in the presence of any third remaining edge h.
   L2={(f,g):live(s|f|g) for f,g in combinations(rem,2)}
   def l2(f,g):return L2[min(f,g),max(f,g)]
   def safer(f,g):
    nonlocal tested
    tested+=1
    return not (L1[g]&~L1[f]) and all(not(l2(g,h)&~l2(f,h)) for h in rem if h!=f and h!=g)
   cand=[]
   for g in rem:
    if any(safer(f,g) and (f<g or not safer(g,f)) for f in rem if f!=g):removed+=1
    else:cand.append(g)
   assert cand
  else:cand=rem
  branches+=len(cand)
  val,f=max((L1[f].bit_count()+dp(s|f),f) for f in cand)
  if return_order:choices[s]=f
  return val
 q=len(H)*(len(H)+1)//2+dp(0)
 order=[];s=0
 if return_order:
  while s in choices:
   f=choices[s];order.append(M[f.bit_length()-1]);s|=f
  order.extend(M[f.bit_length()-1] for f in bits(full^s))
 return q,dp.cache_info().currsize,tested,removed,branches,order

def main():
 rows=[]
 Gs=[G for G in nx.graph_atlas_g() if 3<=len(G)<=7 and nx.is_connected(G) and not any(nx.triangles(G).values())]
 for G in Gs:
  n=len(G);H={tuple(sorted(e)) for e in G.edges()};E=list(combinations(range(n),2));mask=sum(1<<i for i,e in enumerate(E) if e in H)
  ref=lib.solve(n,mask);q,states,tests,removed,branches,_=solve(n,H)
  assert q==ref,(n,H,q,ref)
  rows.append((n,nx.to_graph6_bytes(G,header=False).decode().strip(),len(H),q,states,1<<(len(E)-len(H)),tests,removed,branches))
 with open(P/'dominance.csv','w') as f:
  out=csv.writer(f);out.writerow(['n','graph6','prefix','q','visited_states','full_slots','comparisons','pruned_branches','retained_branches']);out.writerows(rows)
 print('dominance tests',len(rows),'visited states',sum(r[4] for r in rows),'full slots',sum(r[5] for r in rows),'comparisons',sum(r[6] for r in rows),'pruned',sum(r[7] for r in rows),'retained',sum(r[8] for r in rows))
 w=[1,1,2,2,2];g=[i for i in range(5) for _ in range(w[i])];H={(i,j) for i,j in combinations(range(8),2) if (g[i]-g[j])%5 in (1,4)}
 q,states,tests,removed,branches,order=solve(8,H,return_order=True)
 assert q==142
 M,full,live=problem(8,H);s=0;counts=[]
 for e in order:
  s|=1<<M.index(e);counts.append(live(s).bit_count())
 assert len(H)*(len(H)+1)//2+sum(counts)==q
 print('C5 witness',sorted(H),'suffix',order,'live',counts,'Q',q)
if __name__=='__main__':main()
