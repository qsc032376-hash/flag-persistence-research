from fractions import Fraction
from itertools import combinations
from math import comb
from random import Random
import csv
from macro_capacity import solve,edges
H={(0,1),(0,4),(1,2),(2,3)};A={(0,1),(0,4),(2,3)};B=A-{(2,3)}
D=60
best={1945:(-1,None),2100:(-1,None),2200:(-1,None),2300:(-1,None),2400:(-1,None)}
count=eligible=0
for a in range(1,D-3):
 for b in range(1,D-a-2):
  for c in range(1,D-a-b-1):
   for d in range(1,D-a-b-c):
    e=D-a-b-c-d;count+=1;h=a*b+a*e+b*c+c*d
    x=a*d;y=c*e;z=d*e;v=b*d
    if x+y<=z or v+z<=x:continue
    eligible+=1;L=c*d;M=a*(b+e);gap=min(M*(v+z-x),L*(x+y-max(y,z)))
    for threshold,(g,_) in best.items():
     if h*10000>=threshold*D*D and gap>g:best[threshold]=(gap,(a,b,c,d,e,h,L,M,x,y,z,v))
assert count==comb(D-1,4)
rows=[]
for t,(g,info) in best.items():
 a,b,c,d,e,h,L,M,x,y,z,v=info;w=[a,b,c,d,e];weights={ij:w[ij[0]]*w[ij[1]] for ij in edges(5)}
 ca,_=solve(5,H,[A],weights,[1]);cb,_=solve(5,H,[B],weights,[1]);j,_=solve(5,H,[A,B],weights,[L,M]);assert L*ca+M*cb-j==g
 rows.append([str(Fraction(t,10000)),str(w),str(Fraction(h,D**2)),L,M,ca,cb,j,g,str(Fraction(g,D**4)),float(Fraction(g,D**4))])
with open('dense_macro.csv','w') as f:
 out=csv.writer(f);out.writerow(['min_density','integer_weights','density','lambda','mu','cross_capacity_A','cross_capacity_B','cross_joint','gap','normalized_gap','decimal_gap']);out.writerows(rows)
rng=Random(789);checked=0
for _ in range(1000):
 a,b,c,d,e=[rng.randrange(1,20) for i in range(5)];w=[a,b,c,d,e];x=a*d;y=c*e;z=d*e;v=b*d;L=rng.randrange(1,30);M=rng.randrange(1,30)
 if x+y<=z or v+z<=x:continue
 weights={ij:w[ij[0]]*w[ij[1]] for ij in edges(5)};j,_=solve(5,H,[A,B],weights,[L,M]);assert j==L*(x+y)+M*(v+y+z)-min(M*(v+z-x),L*(x+y-max(y,z)));checked+=1
print('positive compositions',count,'strict incompatibility region',eligible,'dense threshold witnesses',len(rows),'random weighted exact checks',checked,'failures 0')
