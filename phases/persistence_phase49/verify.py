from itertools import combinations
from random import Random
from math import comb
from fractions import Fraction
from pathlib import Path
import csv
out=Path(__file__).parent
rng=Random(4901)
def cross(X,Y):return {tuple(sorted((x,y))) for x in X for y in Y}
def instance(sizes):
 g=[];n=0
 for k in sizes:g.append(set(range(n,n+k)));n+=k
 A,B,C,D,E=g;H=set().union(*(cross(g[i],g[(i+1)%5]) for i in range(5)))
 J=cross(A,D)|cross(C,E)|set(combinations(sorted(D),2))|set(combinations(sorted(E),2))
 I=set(combinations(sorted(A|C),2))|set(combinations(sorted(B),2));U=cross(B,D|E)
 return n,g,H,J,I,U
class Trace:
 def __init__(self,n,H):
  self.adj=[0]*n;self.live=[0]*n;self.T=len(H);self.score=self.T*(self.T+1)//2
  for u,v in H:self.adj[u]|=1<<v;self.adj[v]|=1<<u
  self.live=self.adj[:]
 def step(self,f):
  u,v=f;common=self.adj[u]&self.adj[v];assert common and not(self.adj[u]>>v&1)
  for x in (u,v):
   dead=self.live[x]&common;self.live[x]^=dead;self.T-=dead.bit_count()
   while dead:
    low=dead&-dead;dead^=low;self.live[low.bit_length()-1]^=1<<x
  self.adj[u]|=1<<v;self.adj[v]|=1<<u;self.score+=self.T
  return self.T
 def count(self,X,Y):
  mask=sum(1<<y for y in Y);return sum((self.live[x]&mask).bit_count() for x in X)
 def edgecount(self,X,Y):
  mask=sum(1<<y for y in Y);return sum((self.adj[x]&mask).bit_count() for x in X)
def score(n,H,order):
 tr=Trace(n,H)
 for f in order:tr.step(f)
 return tr.score
def ceildiv(a,b):return -(-a//b)
def penalty(tr,g,Lact,Bact):
 A,B,C,D,E=g;A0=A-Lact;C0=C-Lact;B0=B-Bact
 dm=sum(1<<z for z in D);em=sum(1<<z for z in E)
 BD={v for v in B0 if tr.adj[v]&dm};BE={v for v in B0 if tr.adj[v]&em}
 def rectangle(X,Y,Z):
  m=len(X);k=len(Y);r=len(Z)
  x=tr.edgecount(X,Z);y=tr.edgecount(Y,Z)
  coarse=max(0,ceildiv(k*x+m*y-m*k*r,r))
  xm=sum(1<<v for v in X);ym=sum(1<<v for v in Y)
  products=[(tr.adj[z]&xm).bit_count()*(tr.adj[z]&ym).bit_count() for z in Z]
  stronger=max([coarse,ceildiv(sum(products),r),*products])
  return coarse,stronger
 a0,c0=len(A0),len(C0);base=a0*len(BE)+c0*len(BD)
 ab=rectangle(A0,B0-BE,D);cb=rectangle(C0,B0-BD,E)
 coarse=base+ab[0]+cb[0];strong=base+ab[1]+cb[1]
 exact=(a0+c0)*len(B0)-tr.count(A0|C0,B0)
 assert 0<=coarse<=strong<=exact,(coarse,strong,exact)
 return coarse,strong,exact

def check_random(sizes,order):
 n,g,H,J,I,U=instance(sizes);A,B,C,D,E=g
 end=max(i for i,f in enumerate(order) if f in J);pre=order[:end+1];tail=order[end+1:]
 tr=Trace(n,H);clean=Trace(n,H);LA=set();BA=set();bad=[];removed=0;pen=[0,0,0];states=0;improved=0
 for f in pre:
  unsafe=f in U and next(v for v in f if v in B) not in BA
  tr.step(f)
  if unsafe:bad.append(f);removed+=tr.T;continue
  clean.step(f)
  if f in I:(BA if f[0] in B else LA).update(f)
  z=penalty(tr,g,LA,BA);assert clean.count(A|C,B)==(len(A|C)-len(LA))*(len(B)-len(BA))
  assert clean.T-tr.T>=z[2]
  for j in range(3):pen[j]+=z[j]
  improved+=z[1]>z[0];states+=1
 relocated=0
 for f in bad:relocated+=clean.step(f)
 assert tr.adj==clean.adj
 for f in tail:tr.step(f);clean.step(f)
 gap=tr.score-clean.score;bounds=[removed-relocated-p for p in pen]
 assert gap<=bounds[2]<=bounds[1]<=bounds[0]<=len(H)*len(bad)
 return [*sizes,n,len(bad),states,improved,removed,relocated,*pen,gap,*bounds]

def check_batch(sizes,batch,Jorder,tail):
 n,g,H,J,I,U=instance(sizes);A,B,C,D,E=g;a,b,c,d,e=sizes
 assert set(Jorder)==J and set(batch)<=U and set(tail)==I|(U-set(batch))
 BD={v for f in batch for v in f if v in B and any(z in D for z in f)};BE={v for f in batch for v in f if v in B and any(z in E for z in f)}
 r=len(batch);rD=sum(any(v in BD-BE for v in f) for f in batch)
 s0=a*e+c*d+d*e
 upper=r*(a*len(BD)+c*len(BE)+s0)-a*len(BE)*len(J)-a*(a+1)//2*rD
 actual=score(n,H,batch+Jorder+tail)-score(n,H,Jorder+batch+tail)
 assert actual<=upper,(sizes,actual,upper)
 if d==e and a*len(BD)+c*b+s0<=Fraction(a*a,2):assert upper<=0
 return [*sizes,n,r,len(BD),len(BE),rD,actual,upper]

def witness(n,p,t):
 sizes=(p-t,n-p-2*t,t,t,t);a,b,c,d,e=sizes
 n,g,H,J,I,U=instance(sizes);A,B,C,D,E=g
 batch=[tuple(sorted((v,z))) for v in sorted(B) for z in sorted(D)]
 # All AD rows first in J, then the O(t^2) other repair edges.
 jorder=[tuple(sorted((v,z))) for v in sorted(A) for z in sorted(D)]
 jorder+=sorted(J-set(jorder));tail=sorted(I|(U-set(batch)))
 row=check_batch(sizes,batch,jorder,tail)
 gap=row[-2]
 lead=Fraction(a*b*d*(b-a),2)
 # Small-edge scores at batch and J differ by at most small mass per event;
 # CB and late non-AD events add further losses.
 s0=a*e+c*d+d*e;err=s0*(len(batch)+len(J))+b*c*len(J)+a*b*(len(J)-a*d)
 assert abs(gap-lead)<=err
 return [*row,str(lead),err,float(Fraction(gap,n**4)),float(Fraction(gap,n**3*t))]

def write(name,header,rows):
 with (out/name).open('w') as f:w=csv.writer(f);w.writerow(header);w.writerows(rows)
def main():
 rows=[]
 for k in range(600):
  sizes=(rng.randint(2,9),rng.randint(2,10),rng.randint(1,4),rng.randint(1,4),rng.randint(1,4));n,g,H,J,I,U=instance(sizes)
  order=sorted(J|I|U);rng.shuffle(order);rows.append(check_random(sizes,order))
 write('penalties.csv',['a','b','c','d','e','n','unsafe','states','stronger_states','removed_score','relocated_score','coarse_penalty','strong_penalty','exact_core_penalty','actual_gap','coarse_bound','strong_bound','exact_core_bound'],rows)
 print('Random full suffixes:',len(rows),'retained states:',sum(r[7] for r in rows),'stronger rectangle states:',sum(r[8] for r in rows))
 print('Strictly improved over h*unsafe:',sum(r[6]>0 and r[-2]<(r[0]*r[1]+r[1]*r[2]+r[2]*r[3]+r[3]*r[4]+r[4]*r[0])*r[6] for r in rows))
 print('Certified nonpositive cleaning bound:',sum(r[6]>0 and r[-2]<=0 for r in rows),'actual nonpositive:',sum(r[6]>0 and r[-4]<=0 for r in rows))
 batches=[]
 for k in range(500):
  sizes=(rng.randint(2,12),rng.randint(2,12),rng.randint(1,4),rng.randint(1,4),rng.randint(1,4));n,g,H,J,I,U=instance(sizes)
  batch=sorted(U);rng.shuffle(batch);batch=batch[:rng.randint(1,len(batch))];jorder=sorted(J);rng.shuffle(jorder);tail=sorted(I|(U-set(batch)));rng.shuffle(tail);batches.append(check_batch(sizes,batch,jorder,tail))
 for n,p,t in [(100,43,2),(200,86,4),(400,173,8)]:
  sizes=(p-t,n-p-2*t,t,t,t);_,g,H,J,I,U=instance(sizes);A,B,C,D,E=g
  # all BE and a bounded positive fraction of B rows of BD
  batch=sorted(cross(B,E)|cross(set(sorted(B)[:(p-t)//4]),D));rng.shuffle(batch);jorder=sorted(J);rng.shuffle(jorder);tail=sorted(I|(U-set(batch)))
  batches.append(check_batch(sizes,batch,jorder,tail))
 write('batches.csv',['a','b','c','d','e','n','batch_size','BD_support','BE_support','BD_only_edges','actual_gap','upper_gap'],batches)
 print('Initial-batch tests:',len(batches),'certified nonpositive:',sum(r[-1]<=0 for r in batches))
 print('Structured mixed batch tests:',batches[-3:])
 w=[witness(n,p,t) for n,p,t in [(100,43,1),(200,86,1),(400,173,2),(800,346,2)]]
 write('witness.csv',['a','b','c','d','e','n','batch_size','BD_support','BE_support','BD_only_edges','actual_gap','upper_gap','leading_gap','error_bound','normalized_gap','gap_over_t'],w)
 assert all(r[10]>0 for r in w)
 print('Positive exchange-obstruction witnesses:',w)
 print('All assertions passed.')
if __name__=='__main__':main()
