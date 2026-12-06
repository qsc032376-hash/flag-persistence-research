from fractions import Fraction as F
from math import isqrt
import csv
from pathlib import Path
ROOT=Path(__file__).parent
# Rational near-Mantel parameters
D=F(1,1000); delta=F(1,2000); a0=F(477,1000); sqrtD=F(317,10000)
assert (F(1,2)-a0)**2>=delta and sqrtD**2>=D
# 4/(3 sqrt(3)) < 4/5
assert F(16,27)<F(16,25)
I0=F(63,1000000)
repair=F(4,5)*D*sqrtD/a0+2*D*D/a0**2
assert repair<I0
eta=F(1,25); t0=F(369,1000); t1=F(739,2000)
u=F(53,20); tstar=(u**4-u*u+2*u)/(2*(1+u*u)**2); E=u/(1+u*u)**2
assert tstar>=t1
# F(w,z) decreases in z, z=x^2+y^2. For interval w in [l,r], z>=Z.
N=10000; best=F(-1); count=0
with (ROOT/'interval_certificate.csv').open('w') as fp:
 wr=csv.writer(fp);wr.writerow(['l','r','Z','upper'])
 for j in range(N):
  l=F(j,N);r=F(j+1,N)
  Z=max(l*l/2,2*(t0-F(1,4)-eta*(1-l)))
  if Z>r*r:continue
  v=F(1,4)-l/2+r*r/2+I0+(delta+I0)*r/eta-Z/2+(2*Z-l*l)/(4*(1+l/eta))
  best=max(best,v);count+=1
  wr.writerow([str(l),str(r),str(Z),str(v)])
assert best<F(407,10000) # .0407
loss=(t1-t0)*(E-best)
assert loss>delta**2/2
print('repair bound',repair,float(repair),'I0',I0)
print('feasible intervals',count,'/',N)
print('certified live envelope',best,float(best))
print('static lower',E,float(E),'tstar',float(tstar))
print('interval area loss',loss,float(loss))
print('unconditional subtraction',delta**2/2,float(delta**2/2))
print('factor over phase VIII subtraction', (delta**2/2)/F(9,1250000000))
