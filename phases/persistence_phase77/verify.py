from fractions import Fraction as F
from itertools import product
import csv, random
A=F(433,1000)*F(567,1000)
S=F(432,1000)**2
C=F(9,40)
def k(u,v,x):
 return x*(1-x)*(F(3,2)*u+v+F(3,2)*u*v-min(u,v))-x*x/2*(u*v+u+1+v)-C*u*(1+v)
def upper(u,v):
 return A*(F(3,2)*u+v+F(3,2)*u*v-min(u,v))-S/2*(u*v+u+1+v)-C*u*(1+v)
L,H=F(3,4),F(5,4)
vals=[(u,v,upper(u,v)) for u,v in product((L,H),repeat=2)]
M=max(x[2] for x in vals)
assert M == -F(92745,32000000), M
assert M < -F(28,10000)
with open('cone_corners.csv','w') as f:
 w=csv.writer(f);w.writerow(['c_over_d','e_over_d','upper_num','upper_den','upper']);w.writerows((str(u),str(v),z.numerator,z.denominator,float(z)) for u,v,z in vals)
# independently check algebra from unsimplified two-small comparison
rng=random.Random(77)
for _ in range(10000):
 a=F(rng.randrange(432000,433001),1000000); b=1-a
 c,d,e=[F(rng.randint(1,100),1000) for _ in range(3)];r=c+d+e
 mix=b*b/2*(c*d+c*e)+a*a/2*d*e+a*b*(2*c*d+2*d*e+2*c*e-min(c*d,d*e)+d*d/2)
 cc=-(r-c)*c*b*b/2
 ee=-(r-e)*e*a*a/2+a*b*e*e/2-a*b*e*r/2
 repair=-d*r*(a*a+a*b)/2
 result=mix+cc+ee+repair-C*c*(d+e)
 assert result==d*d*k(c/d,e/d,a)
 u=L+(H-L)*F(rng.randrange(1001),1000);v=L+(H-L)*F(rng.randrange(1001),1000)
 assert k(u,v,a)<=upper(u,v)<=M
 # weighted average second moment identity
 shift=F(rng.randrange(-100,101),1000)
 assert c/r*(shift+r-c)**2+(d+e)/r*(shift-c)**2==shift**2+c*(d+e)
print('10,000 exact algebra, cone and second-moment checks passed')
print('cone corners:', vals)
print('max:', M, float(M))
# rational grid directions; counts are just geometry of ratio sample, not full simplex volume
rows=[]
for i in range(1,81):
 for j in range(1,81):
  u,v=F(i,20),F(j,20);z=upper(u,v)
  rows.append((str(u),str(v),z.numerator,z.denominator,int(z<0)))
with open('direction_grid.csv','w') as f:
 w=csv.writer(f);w.writerow(['c_over_d','e_over_d','upper_num','upper_den','negative']);w.writerows(rows)
print('direction grid:',sum(x[-1] for x in rows),'/',len(rows),'strict negative coefficients')
