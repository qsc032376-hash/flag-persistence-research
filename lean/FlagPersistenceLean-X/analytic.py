from fractions import Fraction as F
from math import isqrt
import csv
from pathlib import Path
R=Path(__file__).parent

def sqrtbounds(q,N=10**10):
 k=isqrt(q.numerator*N*N//q.denominator)
 return F(k,N),F(k+1,N)
def env(u): return (u**4-u*u+2*u)/(2*(1+u*u)**2), u/(1+u*u)**2

def repair(d):
 a=F(1,2)-sqrtbounds(d)[1];D=2*d
 # 4/(3 sqrt(3)) < 77/100, rigorously
 assert F(16,27)<F(77,100)**2
 return F(77,100)*D*sqrtbounds(D)[1]/a+2*D*D/a**2

def bound(t,eta,d,I):
 k=t-F(1,4)-eta;assert k>0 and 4*k>=5*eta*eta
 s0,s1=sqrtbounds(eta*eta+2*k);l,r=eta+s0,eta+s1
 s0,s1=sqrtbounds(4*eta*eta+4*k);L,U=2*eta+s0,2*eta+s1
 assert 0<l<=r<L<=U<1
 e=d+I
 f=F(1,4)-l/2+I+e*r/eta+r*r/(4*(1+l/eta))
 g=F(1,4)-L/2+U*U/4+I+e*U/eta
 h=I+e/eta
 return max(f,g,h)
for d in map(F,['0.00054','0.00055','0.00056','0.00057','0.00058','0.00059']):
 I=repair(d); loss=F(0);nonzero=0;records=[]
 for j in range(2500,2850):
  t0,_=env(F(j,1000));t1,E=env(F(j+1,1000))
  # choose among valid rational threshold values
  candidates=[(bound(t0,F(i,1000),d,I),F(i,1000)) for i in range(32,53) if t0-F(1,4)>F(i,1000) and 4*(t0-F(1,4)-F(i,1000))>=5*F(i,1000)**2]
  b,eta=min(candidates)
  gap=max(F(0),E-b);loss+=(t1-t0)*gap;nonzero+=gap>0
  if gap>0: records.append((j,str(t0),str(t1),str(eta),str(b),str(E),str(gap)))
 if d==F(57,100000): assert loss>F(622,10**9)>d*d/2
 print('delta',float(d),'I',float(I),'positive bins',nonzero,'loss',float(loss),'required',float(d*d/2),'PASS',loss>d*d/2,flush=True)
 if loss>d*d/2:
  with (R/f'analytic_{d.numerator}_{d.denominator}.csv').open('w') as f:
   w=csv.writer(f);w.writerow(['u_milli','t0','t1','eta','bound','E','gap']);w.writerows(records)
