"""Exact rational checks of proof constants and weighted capacity on actual graphs."""
from fractions import Fraction as F
from itertools import combinations
from random import Random
from math import isqrt
import csv
from pathlib import Path
PTH=Path(__file__).parent
K=65536; L=1024; t=F(1,10**8); S0=F(1,256); C=F(32768,3)
checks={
'early_quadratic': S0/2-2*t>=F(1,1024),
'early_smoothing': F(3,16)*F(2,5)**2-4*t>=F(1,64),
'early_sorting': 7*16*t**3<=F(9,51200),
'early_tail_interval': F(1,32)<F(2,5)/4,
'late_horizontal_sorting': (L-12)*F(1,32)>=28,
'late_vertical_sorting': F(K,128)>=28,
'late_pair_weight': L<=F(K,32),
'late_vertical_weight': 12<=F(K,64),
'late_activation': K*t<=F(1,5),
'early_terminal_disjoint': 4*t<F(1,5),
'late_slack': F(6,25)-t*t-t-(12*K*t*t+t)>=F(1,5),
'late_charge': 8*(K+12)*t<F(1,5),
'strict_all_ratios': 2*C*t*t<F(1,10),
'late_protection': 10*t<=F(1,2),
'small_weight_for_smoothing': t<=F(1,64),
'sorting_budget': F(6,7)<1,
'canonical_weight_plateau': F(3,16)*F(2,5)>=F(1,16),
}
assert all(checks.values()), checks
rng=Random(20261205)
rows=[]
for a,b,c,e in [(2,3,1,1),(4,5,1,2),(4,4,3,1),(7,8,1,1),(12,13,2,3),(20,22,1,4)]:
 n=a+b+c+e; A=set(range(a)); Cc=set(range(a,a+c)); B=set(range(a+c,a+c+b)); E=set(range(a+c+b,n)); left=A|Cc; right=B|E
 prefix=[(u,v) for u in left for v in right if not (u in Cc and v in E)]
 others=list(combinations(sorted(left),2))+list(combinations(sorted(right),2))+[(u,v) for u in Cc for v in E]
 tested=0; late=0; weighted_nonzero=0
 for trial in range(30):
  adj=[set() for _ in range(n)]
  def add(edge):
   u,v=edge; adj[u].add(v); adj[v].add(u)
  for edge in prefix:add(edge)
  pending=others[:]; rng.shuffle(pending)
  while pending:
   k=next(k for k,(u,v) in enumerate(pending) if adj[u]&adj[v]); add(pending.pop(k))
   W=F(sum(v not in adj[u] for u in Cc for v in E),n*n)
   for AA,CC,EE,side,opp in [(A,Cc,E,left,right),(B,E,Cc,right,left)]:
    active={u for u in side if adj[u]&side}; inactive_opp={u for u in opp if not adj[u]&opp}; x=F(len(active),n); Y=F(len(inactive_opp),n)
    i=F(sum(len(adj[u]&side) for u in side),2*n*n)
    protected={u for u in AA&active if not adj[u]&AA}
    alive={u:{v for v in EE&inactive_opp if v in adj[u] and not adj[u]&adj[v]} for u in protected}
    ell=F(sum(map(len,alive.values())),n*n)
    P=F(len(protected),n)
    assert 2*i<=x*x-P*P
    if not Y: assert not ell; continue
    theta={u:F(len(alive[u]),n)/Y for u in protected}
    pe=sum(theta.values(),F(0))/n
    de=sum((theta[u]*len(adj[u]&CC) for u in protected),F(0))/(n*n)
    assert 2*i <= (x-pe)**2+2*de
    assert Y*de<=F(len(AA),n)*W
    assert pe*Y==ell
    for u in protected:
     assert all(z not in adj[v] for v in alive[u] for z in adj[u]&CC)
    # Exact rational upper bound for sqrt(2i), to certify positive-surplus estimate.
    scale=10**12
    num=(2*i).numerator*scale**2; den=(2*i).denominator
    root=isqrt(num//den)
    hi=min(x,F(root+1,scale))
    # If exact u is >= side mass /2, certify ell - delta*Y <= 4W.
    if 2*i>=F(len(side),2*n)**2:
     assert ell-(x-hi)*Y<=4*W+F(1,scale)
     late+=1
    weighted_nonzero+=int(de>0)
    tested+=1
 rows.append(dict(n=n,a=a,b=b,c=c,e=e,trials=30,weighted_checks=tested,late_checks=late,nonzero_weighted_capacity=weighted_nonzero))
with (PTH/'results.csv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
print('Exact constant inequalities:',len(checks),'/',len(checks))
print('Random legal complete suffixes:',sum(r['trials'] for r in rows))
for key in ['weighted_checks','late_checks','nonzero_weighted_capacity']:print(key,sum(r[key] for r in rows))
print('All checks passed. The late check has an explicit 1e-12 rational enclosure error; not a formal proof.')
