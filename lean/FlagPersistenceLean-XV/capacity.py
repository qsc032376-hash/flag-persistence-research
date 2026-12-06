from itertools import combinations
from functools import lru_cache
import networkx as nx

def analyze(H):
 n=len(H); V=range(n); E={tuple(sorted(e)) for e in H.edges}; R=sorted(set(combinations(V,2))-E); m=len(E); M=len(R)
 N=[set(H.neighbors(v)) for v in V]
 W=[sorted(set(V)-N[v]-{v}) for v in V]
 costs=[]; simple=[]
 for v in V:
  costs.append([min(sum(a in U and b in U for a,b in E) for S in combinations(W[v],k) for U in [N[v]|set(S)]) for k in range(len(W[v])+1)])
  c=sorted(len(N[v]&N[u]) for u in W[v]); simple.append([sum(c[:k]) for k in range(len(c)+1)])
 def cap(C,r):return sum(max(k for k,c in enumerate(row) if c<=r) for row in C)//2
 # Global singleton capacity inequality using sorted codegrees and dead-edge budgets.
 c=sorted(len(N[a]&N[b]) for a,b in R); q=sorted((len(N[a])+len(N[b])-2 for a,b in E),reverse=True)
 def glob(r):return max(j for j in range(M+1) if 2*sum(c[:j])<=sum(q[:r]))
 A=sum(min(cap(simple,r),glob(r)) for r in range(m)); B=sum(min(cap(costs,r),glob(r)) for r in range(m))
 # Independent exact DP on suffix sets.
 witnesses=[]
 idx={e:i for i,e in enumerate(R)}
 for u,v in E:
  witnesses.append([sum(1<<idx[e] for e in (tuple(sorted((u,w))),tuple(sorted((v,w)))) if e in idx) for w in V if w not in (u,v)])
 @lru_cache(None)
 def live(s):return sum(not any(s&w==w for w in ws) for ws in witnesses)
 @lru_cache(None)
 def dp(s):
  if live(s)==0:return 0
  return max((live(s|1<<i)+dp(s|1<<i) for i in range(M) if not s>>i&1),default=0)
 opt=dp(0)
 assert opt<=B<=A<=m*M
 return A,B,opt
if __name__=='__main__':
 rows=[]
 for H in nx.graph_atlas_g():
  if not 3<=len(H)<=6 or not nx.is_connected(H) or any(nx.triangles(H).values()):continue
  H=nx.convert_node_labels_to_integers(H);rows.append(analyze(H))
 print('connected triangle-free atlas graphs n=3..6:',len(rows))
 print('strict improvement:',sum(b<a for a,b,o in rows),'exact:',sum(b==o for a,b,o in rows),'old exact:',sum(a==o for a,b,o in rows))
 print('sum old bound, new bound, exact:',*[sum(r[i] for r in rows) for i in range(3)])
