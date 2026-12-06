from fractions import Fraction as F
from random import Random
import csv
A=F(245511,10**6); S=F(186624,2*10**6); C=F(3,2)*A-S-F(9,40); D=A-S
U=S/C

def R(u,v):
 return A*(F(3,2)*u+v+F(3,2)*u*v-min(u,v))-S*(u*v+u+1+v)-F(9,40)*u*(1+v)
def cap(u):return (S+(A-C)*u)/(D+C*u)
assert C>0 and D>0 and U>0
assert (A-C)*D-C*S>0
assert cap(U)==U
assert cap(0)==S/D
rng=Random(78)
for _ in range(10000):
 u,v=[F(rng.randrange(0,10001),2000) for i in range(2)]
 fact=(1+v)*(C*u-S) if u>=v else -S+(C-A)*u+(D+C*u)*v
 assert R(u,v)==fact
 assert (R(u,v)<0)==(u<U and v<cap(u))
# Rectangular strips contained strictly in the open negative region; their
# images in (c/r,e/r) have disjoint interiors. Integrate exact Jacobian.
scale=10**12; total=0; rows=[]
for i in range(int(1000*U)):
 l,h=F(i,1000),F(i+1,1000)
 v=cap(l)-F(1,1000)
 assert v>0 and h<U
 vals=[R(x,y) for x in (l,h) for y in (F(0),v)]
 assert max(vals)<0
 area=1/(1+l)-1/(1+h)-1/(1+l+v)+1/(1+h+v)
 assert area>0
 floored=int(area*scale);total+=floored
 rows.append((str(l),str(h),str(v),str(max(vals)),floored))
with open('direction_strips.csv','w') as f:
 w=csv.writer(f);w.writerow(['u_min','u_max','v_max','strict_upper_R','relative_area_floor_times_1e12']);w.writerows(rows)
print('10,000 exact piecewise/sign checks passed')
print('C,D,S:',C,D,S)
print('threshold u:',U,float(U),'threshold v on u=0:',S/D,float(S/D))
print('strips:',len(rows),'certified direction-area lower bound:',F(total,scale),float(F(total,scale)))
# Original phase 27 constants: terminal slack for arbitrary CE suffix.
tau=F(1,10**8); K=65536;L=1024; coeff=F(32768,3)
assert 8*(K+12)*tau<F(1,5)
assert F(6,25)-tau*tau-(12*K*tau*tau+tau)>F(1,5)
assert coeff*2*tau<F(1,4)
print('P4 terminal slack and quartic coefficient rational checks passed')
