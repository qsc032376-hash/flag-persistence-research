import csv, itertools, random, math
from pathlib import Path
from collections import Counter
from fractions import Fraction
P=Path(__file__).resolve().parent
rng=random.Random(5570)
def rows(f): return list(csv.DictReader((P/f).open()))
def key(r): return tuple(int(r[k]) for k in 'abcde')
def canon(w): return min(tuple(z[i:]+z[:i]) for z in (w,w[::-1]) for i in range(5))
# Verify coverage and all numerical gaps; benchmark independently computed.
def bip(n):
 def one(p,q):
  a=p*(p-1)//2;b=q*(q-1)//2
  # Simpler independent minimal-support table.
  x=[0]+[next(v for v in range(2,p+1) if v*(v-1)//2>=i) for i in range(1,a+1)]
  y=[0]+[next(v for v in range(2,q+1) if v*(v-1)//2>=i) for i in range(1,b+1)]
  dp=[[0]*(b+1) for _ in range(a+1)]
  for i in range(a,-1,-1):
   for j in range(b,-1,-1):
    dp[i][j]=(p-x[i])*(q-y[j])+max(dp[i+1][j] if i<a else 0,dp[i][j+1] if j<b else 0)
  return p*q*(p*q-1)//2+dp[0][0]
 return max(one(p,n-p) for p in range(1,n//2+1))
old=rows('prior/profile_grid.csv'); exact=rows('prior/exact.csv')+rows('prior/target11.csv')
expected=set()
for n in range(5,16):
 for cuts in itertools.combinations(range(1,n),4):
  a=(0,)+cuts+(n,);expected.add(canon(tuple(a[i+1]-a[i] for i in range(5))))
assert set(map(key,old))==expected and len(old)==len(expected)==347
bench={n:bip(n) for n in range(5,41)}
for f in ['prior/profile_grid.csv','prior/exact.csv','prior/target11.csv','intersection_recheck.csv','masks1_recheck.csv','double_recheck.csv','deficit_all.csv','near_deficit.csv','small_deficit.csv']:
 for r in rows(f):
  assert int(r['bip_best'])==bench[int(r['n'])]
  val=int(r['upper'] if 'upper' in r else r['Q']);assert int(r['gap'])==int(r['bip_best'])-val
cert={key(r) for r in old+exact if int(r['gap'])>0};assert len(cert)==311
missing=expected-cert
new=set();counts=[]
for f in ['intersection_recheck.csv','masks1_recheck.csv','double_recheck.csv']:
 rr=rows(f);added={key(r) for r in rr if int(r['gap'])>0}-cert-new;new|=added;counts.append((f,len(added),sum(int(r['states']) for r in rr)))
assert new==missing and len(new)==36
rr=rows('deficit_all.csv');assert {key(r) for r in rr}==missing and all(int(r['gap'])>0 for r in rr)
# Independently test graph-state inequalities, including directional masks.
def graph(w):
 g=[i for i,a in enumerate(w) for _ in range(a)];n=len(g);parts=[{v for v in range(n) if g[v]==i} for i in range(5)]
 H=[(u,v) for u,v in itertools.combinations(range(n),2) if (g[u]-g[v])%5 in (1,4)]
 R=[(u,v) for u,v in itertools.combinations(range(n),2) if (g[u]-g[v])%5 not in (1,4)]
 return parts,H,R

def profile(parts,H,S,mode=0):
 w=list(map(len,parts));n=sum(w);adj=[set() for _ in range(n)];suf=[set() for _ in range(n)]
 for u,v in H+S:adj[u].add(v);adj[v].add(u)
 for u,v in S:suf[u].add(v);suf[v].add(u)
 X=[];Y=[]
 for i in range(5):
  X.append({v for v in parts[i] if suf[v]&(parts[i]|parts[(i+2)%5])})
  Y.append({v for v in parts[i] if suf[v]&(parts[i]|parts[(i-2)%5])})
 x=list(map(len,X));y=list(map(len,Y));z=[len(X[i]&Y[i]) for i in range(5)]
 C=sum(x[i]*y[(i+2)%5]+min(x[i],y[i])*(min(x[i],y[i])-1)//2 for i in range(5))
 L=sum((w[i]-x[i])*(w[(i+1)%5]-y[(i+1)%5]) for i in range(5))
 T=sum(not(adj[u]&adj[v]) for u,v in H);D=C-len(S);assert D>=0 and L>=T
 loss=0
 for i in range(5):
  j=(i+1)%5;k=(i+3)%5;p=max(0,y[i]-x[i]);q=max(0,x[j]-y[j]);r=max(0,x[k]+y[k]-w[k])
  if r:loss+=max(0,p*q-max(p,q)*D//r)
 assert L-loss>=T
 # Generic intersection and singleton bound.
 c=sum(x[i]*y[(i+2)%5]+z[i]*(z[i]-1)//2 for i in range(5));l=L
 for i in range(5):
  if w[(i+3)%5]==1:l-=(y[i]-z[i])*(x[(i+1)%5]-z[(i+1)%5])
 assert c>=len(S) and l>=T
 if mode:
  # Track one vertex in class 1 for pair 3,4; optionally class 4 for pair 1,2.
  specs={3:(1,True),4:(1,False)}
  if mode==2:specs.update({1:(4,True),2:(4,False)})
  masks={};caps={}
  for i,(r,killx) in specs.items():
   K=X[i] if killx else Y[i];O=Y[i] if killx else X[i];tracked=min(parts[r]);mask={v for v in O-K if tracked in suf[v]};masks[i]=len(mask)
   caps[i]=[len(K&O)*t+sum(min(t,int(v in mask)+w[r]-1) for v in O-K) for t in range(w[r]+1)]
  cc=sum(z[i]*(z[i]-1)//2 for i in range(5))
  for i in range(5):
   j=(i+2)%5;u=x[i]*y[j]
   if i in specs and not specs[i][1]:u=min(u,caps[i][y[j]])
   if j in specs and specs[j][1]:u=min(u,caps[j][x[i]])
   cc+=u
  ll=L
  for i in range(5):
   if i==3 or (mode==2 and i==1):ll-=masks[i]*masks[(i+1)%5]
   elif w[(i+3)%5]==1:ll-=(y[i]-z[i])*(x[(i+1)%5]-z[(i+1)%5])
  assert cc>=len(S) and ll>=T
  return cc,ll
 return c,l

states=0
for case in range(300):
 w=[rng.randint(1,5) for _ in range(5)];w[1]=rng.randint(2,5);w[4]=rng.randint(2,5)
 parts,H,R=graph(w);rng.shuffle(R);last=[(0,len(H))]*3
 for j in range(len(R)+1):
  for mode in range(3):
   c,l=profile(parts,H,R[:j],mode);assert c>=last[mode][0] and l<=last[mode][1];last[mode]=(c,l)
  states+=1
# Independent exact graph DP for all five small cases.
for r in rows('small_deficit.csv'):
 w=key(r);parts,H,R=graph(w);n=sum(w);h=len(H);N=1<<len(R);v=[0]*N
 for s in range(N-1,-1,-1):
  adj=[0]*n
  for u,k in H+[R[i] for i in range(len(R)) if s>>i&1]:adj[u]|=1<<k;adj[k]|=1<<u
  T=sum(not(adj[u]&adj[k]) for u,k in H)
  v[s]=T+max((v[s|1<<i] for i in range(len(R)) if not s>>i&1),default=0)
 assert h*(h-1)//2+v[0]<=int(r['upper'])
# Test randomized-grid isolate repair on canonical core block paths.
repair_cases=0;offset_checks=0;safe_checks=0
for case in range(500):
 p=rng.randint(2,18);q=rng.randint(2,18);m=p+q;r=rng.randint(1,8)
 A=set(range(p));B=set(range(p,m));left=list(range(p));right=list(range(p,m));blocks=[];i=j=1
 while i<p or j<q:
  side=rng.choice(([0] if i<p else [])+([1] if j<q else []))
  if side==0:blocks.append((i,set(left[:2] if i==1 else [left[i]])));i+=1
  else:blocks.append((j,set(right[:2] if j==1 else [right[j]])));j+=1
 K=len(blocks);death={v:k for k,(_,vs) in enumerate(blocks,1) for v in vs}
 active=[(A.copy(),B.copy())]
 for _,vs in blocks:active.append((active[-1][0]-vs,active[-1][1]-vs))
 W=[len(a)*len(b) for a,b in active]
 times=[[rng.randrange(K+1) for v in range(m)] for z in range(r)]
 def neigh(t,z,j):return ({v for v in active[j][0] if t[z][v]<=j},{v for v in active[j][1] if t[z][v]<=j})
 pot=lambda t:sum(W[j] for row in t for j in row)
 L=0;Lz=[0]*r;ks=[[0]*K for _ in range(r)]
 for j,(ell,vs) in enumerate(blocks):
  killed=set()
  for z in range(r):
   a,b=neigh(times,z,j);ks[z][j]=min(len(a),len(b));a-=vs;b-=vs;pair=set(itertools.product(a,b));killed|=pair;Lz[z]+=ell*len(pair)
   assert ell*max(0,ks[z][j]-2)**2<=ell*len(pair)
  L+=ell*len(killed)
 assert sum(Lz)<=r*L
 eta=Fraction(rng.randint(1,10),10);small=[j for j,(ell,_) in enumerate(blocks) if ell<eta*m];large=[j for j in range(K) if j not in small]
 harm=sum((Fraction(1,blocks[j][0]) for j in large),Fraction(0))
 excess=max(Fraction(0),Fraction(sum(map(sum,ks)),r)-2*m-2*eta*m*m)
 assert excess**2<=L*harm
 H=rng.randint(1,K+2);mark_total=0;best=-1
 for off in range(1,H+1):
  boundaries=list(range(off,K,H))+[K];rounded=[[min(death[v],next(b for b in boundaries if b>=min(times[z][v],K))) for v in range(m)] for z in range(r)]
  # The min with death also moves originally late insertions to their death.
  assert pot(times)-pot(rounded)<=2*r*m*m*H
  marks=[set() for z in range(r)]
  for b in boundaries:
   for z in range(r):
    aa,bb=neigh(rounded,z,b);marks[z]|=aa if len(aa)<=len(bb) else bb
  mark_total+=sum(map(len,marks));fixed=[row[:] for row in rounded]
  for z in range(r):
   for v in marks[z]:fixed[z][v]=death[v]
  assert pot(rounded)-pot(fixed)<=m*m*sum(map(len,marks))
  for j in range(K+1):
   for z in range(r):aa,bb=neigh(fixed,z,j);assert not(aa and bb)
  best=max(best,pot(fixed));offset_checks+=1
 assert mark_total<=sum(sum(k[1:]) for k in ks)
 assert Fraction(pot(times)-best)<=2*r*m*m*H+Fraction(m*m*sum(sum(k[1:]) for k in ks),H)
 # Exact lossless scheduling DP: compare with the two full-side choices.
 PA=[0];PB=[0]
 for j,(_,vs) in enumerate(blocks,1):PA.append(PA[-1]+len(vs&A)*W[j]);PB.append(PB[-1]+len(vs&B)*W[j])
 dp=[0]*(K+1)
 for j in range(1,K+1):
  dp[j]=max(dp[i]+max((len(active[i][0])-len(active[j][0]))*W[i]-(PA[j]-PA[i]),(len(active[i][1])-len(active[j][1]))*W[i]-(PB[j]-PB[i]),0) for i in range(j))
 safe=max(p*W[0]+PB[-1],q*W[0]+PA[-1]);assert dp[-1]+PA[-1]+PB[-1]==safe and best<=r*safe
 repair_cases+=1;safe_checks+=1
print('All dihedral representatives:',len(expected),'old certificates:',len(cert),'new:',len(new))
for row in counts:print(*row)
print('Deficit independent certificates:',len(rr),'time-profile states:',sum(int(r['time_states']) for r in rr),'minimum gap:',min(int(r['gap']) for r in rr))
print('Near-degenerate n=20,30,40 certificates:',[(int(r['n']),int(r['gap'])) for r in rows('near_deficit.csv')])
print('Direct graph-state tests:',states,'(three profile variants per state)')
print('Independent exact subset DP:',len(rows('small_deficit.csv')),'small cases')
print('Random canonical repair cases:',repair_cases,'offset checks:',offset_checks,'lossless DP checks:',safe_checks)
print('ALL ASSERTIONS PASSED')
