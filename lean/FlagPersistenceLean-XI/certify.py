from fractions import Fraction as F
from math import isqrt
import csv,sys
from pathlib import Path
RDIR=Path(__file__).parent

def sqhi(q,N=10**10):
 return F(isqrt(q.numerator*N*N//q.denominator)+1,N)
def env(u):return (u**4-u*u+2*u)/(2*(1+u*u)**2),u/(1+u*u)**2

def repair(d):
 a=F(1,2)-sqhi(d);D=2*d
 assert F(77,100)**2>=F(16,27)
 I=F(77,100)*D*sqhi(D)/a+D*D/a**2
 for _ in range(4):
  D=d+I;p=F(1,2)-sqhi(D);assert p>0;D1=D+4*D*D/p**2
  I=min(I,F(77,100)*D1*sqhi(D1)/p+4*D*D/p**2)
  I=F(-(-I.numerator*10**12//I.denominator),10**12)
 return I

def quad(d,c,R):
 # use slightly enlarged radius, still a rigorous upper bound
 v=min(d/(2*c),sqhi(R))
 return d*v-c*v*v

def cert(t,eta,d,I,target,maxdepth=42):
 e=d+I;smax=sqhi(e);p=F(1,2)+smax
 stack=[(F(0),p,F(0),p,0)];boxes=0;deep=0
 while stack:
  l,r,L,U,k=stack.pop();boxes+=1;deep=max(deep,k)
  if r<L or l+L>1:continue
  W=l+L;V=min(r+U,F(1));K=(r*r+U*U)/2-t+F(1,4)+eta*(1-W)
  if K<0:continue
  R=min(e,K);diff=r-L
  b=max((F(1,2)-x)*(F(1,2)-y) for x in (l,r) for y in (L,U))+I
  b1=b+V*R/eta+quad(diff,1+W/eta,R)
  if b1<=target:continue
  if l>0:
   c=(1-2*smax)/r;C=(1+2*smax)/l
   q=max(F(0),1+U/eta-c);q0=max(F(0),1+L/eta-C)
   b2=b+C*K+q*R+quad(diff,1+c+q0,R)
   if b2<=target:continue
  if k>=maxdepth:return False,boxes,deep
  if r-l>=U-L:
   m=(l+r)/2;stack.extend([(l,m,L,U,k+1),(m,r,L,U,k+1)])
  else:
   m=(L+U)/2;stack.extend([(l,r,L,m,k+1),(l,r,m,U,k+1)])
 return True,boxes,deep

if __name__=='__main__':
 d=F(sys.argv[1]) if len(sys.argv)>1 else F(65,100000)
 I=repair(d);loss=F(0);rows=[]
 # heuristic parameter choices are never used as certificates without interval checking
 for start,eta in [(2600,3816),(2620,3816),(2640,4063),(2660,4063),(2680,4311),(2700,4311),(2720,4558),(2740,4558),(2760,4558),(2780,4805),(2800,4805)]:
  t0,_=env(F(start,1000));t1,E=env(F(start+4,1000));gap=F(1,5000) if d<=F(65,100000) else F(1,10000)
  ok,boxes,depth=cert(t0,F(eta,100000),d,I,E-gap)
  print(start,'eta',eta,'pass',ok,'boxes',boxes,'depth',depth,flush=True)
  if ok:loss+=(t1-t0)*gap;rows.append([start,start+4,eta,str(t0),str(t1),str(E-gap),str(gap),boxes,depth])
  if loss>d*d/2:break
 print('delta',str(d),'I',str(I),'area',float(loss),'required',float(d*d/2),'PASS',loss>d*d/2,flush=True)
 with (RDIR/f'joint_certificate_{d.numerator}_{d.denominator}.csv').open('w') as f:
  w=csv.writer(f);w.writerow(['u_milli_start','u_milli_end','eta_1e5','t0','t1','upper','gap','boxes','depth']);w.writerows(rows)
