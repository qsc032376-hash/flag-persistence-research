"""Exact integer suffix DP for connected triangle-free atlas graphs n=3..7."""
import csv,itertools,networkx as nx
from pathlib import Path
P=Path(__file__).parent

def solve(g):
 n=len(g); H={tuple(sorted(e)) for e in g.edges}; E=list(itertools.combinations(range(n),2)); missing=[e for e in E if e not in H]; bit={e:1<<i for i,e in enumerate(missing)}; m=len(missing); full=(1<<m)-1; h=len(H)
 def req(e):
  u,v=e
  return [bit.get(tuple(sorted((u,w))),0)|bit.get(tuple(sorted((v,w))),0) for w in range(n) if w not in e]
 kills=[req(e) for e in sorted(H)]; direct=[sum(set(t for t in r if t and t&(t-1)==0)) for r in kills]; pairs=[[t for t in r if t&(t-1)] for r in kills]; birthreq=[req(e) for e in missing]
 pref=h*(h+1)//2; exact=[-1]*(full+1); relax=[-1]*(full+1); exact[0]=relax[0]=pref
 for s in range(1,full+1):
  r=sum(not (s&d) for d in direct)
  b=r-sum(not(s&d) and any(s&t==t for t in ps) for d,ps in zip(direct,pairs))
  t=s; best=-1; bestR=-1
  while t:
   x=t&-t; t-=x; prev=s^x; i=x.bit_length()-1
   if relax[prev]>bestR:bestR=relax[prev]
   if exact[prev]>best and any(prev&v==v for v in birthreq[i]):best=exact[prev]
  relax[s]=bestR+r
  if best>=0:exact[s]=best+b
 sat=all(0 in r for r in birthreq)
 bip=nx.is_bipartite(g)
 complete=bip and (lambda ab:len(ab[0])*len(ab[1])==h)(nx.bipartite.sets(g))
 return h,bip,complete,sat,exact[-1],relax[-1],nx.to_graph6_bytes(g,header=False).decode().strip()

def main():
 rows=[]
 for n in range(3,8):
  graphs=[g for g in nx.graph_atlas_g() if len(g)==n and nx.is_connected(g) and not any(nx.triangles(g).values())]
  for g in graphs:rows.append((n,*solve(g)))
  a=[r for r in rows if r[0]==n];print(n,len(a),'global',max(r[5] for r in a),'complete bip',max(r[5] for r in a if r[3]),'nonbip',max((r[5] for r in a if not r[2]),default=None),'nonbip relaxed',max((r[6] for r in a if not r[2]),default=None),flush=True)
 with (P/'prefix_results.csv').open('w') as f:
  w=csv.writer(f);w.writerow(['n','prefix_edges','bipartite','complete_bipartite','saturated','exact_normal_suffix_Q','relaxed_Q_upper','graph6']);w.writerows(rows)
if __name__=='__main__':main()
