from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import sys,subprocess
R=10**9
def floor(x):return x.numerator//x.denominator
def ceil(x):return -floor(-x)
def sqrt_hi(q):
 assert q>=0
 return F(isqrt(floor(q*R*R))+1,R)
def sqrt_lo(q):
 assert q>=0
 return F(isqrt(floor(q*R*R)),R)
def repair_bound(D,p,two):
 if two:
  assert 4*D<=p*p
  Z=p-sqrt_lo(p*p-4*D)
 else:Z=2*D/p
 assert not two or Z<=p
 best=F(0)
 for k in range(200):
  l=Z*k/200;r=Z*(k+1)/200
  g=max(F(0),D-p*l/2+(l*l/4 if two else 0))
  best=max(best,r*sqrt_hi(g)+r*r/4)
 return F(ceil(best*R),R)
def repair_joint(e,two):
 # Bound the actual imbalance s in [0,sqrt(e)], retaining D<=e-s^2.
 # For the initial maximum-degree cut D<=2*(delta-s^2).
 S=sqrt_hi(e); best=F(0)
 for j in range(32):
  l=S*j/32;r=S*(j+1)/32
  D=max(F(0),e-l*l)*(1 if two else 2)
  p=F(1,2)-r if two else max(F(1,2)-r,F(1,2)-2*e)
  best=max(best,repair_bound(D,p,two))
 return best

def repair(d):
 I=min(d,repair_joint(d,False))
 for _ in range(8):
  e=d+I;p=F(1,2)-sqrt_hi(e)
  assert 4*e/p<=F(1,2) and 16*e<=1
  I=min(I,repair_bound(e,F(1,2),True))
 return I
def env(u):return (u**4-u*u+2*u)/(2*(1+u*u)**2),u/(1+u*u)**2
def main():
 d=F(sys.argv[1]) if len(sys.argv)>1 else F(1,400)
 I=repair(d);e=d+I;q=F(1,2)+sqrt_hi(e)
 print('d',d,'I',I,float(I),'e',e,'q',q,flush=True)
 area=F(0);boxes=0;rows=[];queries=[];metadata=[]
 for u in range(2000,3600,5):
  t0,_=env(F(u,1000));t1,E=env(F(u+5,1000))
  for gap in map(F,['.0004','.0003','.0002','.0001','.00005','.000025','.00001','.000005']):
   L=E-gap-I
   queries.append(' '.join(map(str,[floor(t0*R),floor(L*R),ceil(e*R),ceil(q*R)])))
   metadata.append((u,gap,t1-t0))
 exe=Path(__file__).with_name('box')
 result=subprocess.run([str(exe)],input='\n'.join(queries)+'\n',text=True,capture_output=True,check=True)
 seen=set()
 assert len(result.stdout.splitlines())==len(metadata)
 for (u,gap,dt),line in zip(metadata,result.stdout.splitlines()):
  ok,k=map(int,line.split());boxes+=k
  if ok and u not in seen:
   seen.add(u);area+=dt*gap;rows.append((u,str(gap),k))
 print('RESULT',d,I,'rows',len(rows),'boxes',boxes,'area',float(area),'area_lower',floor(area*10**12),'required',float(d*d/2),'PASS',area>d*d/2,flush=True)
 print('rows',rows,flush=True)
if __name__=='__main__':main()
