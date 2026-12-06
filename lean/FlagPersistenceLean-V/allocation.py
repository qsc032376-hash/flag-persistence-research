from fractions import Fraction as F
from random import Random
from itertools import combinations
from pathlib import Path
import csv

def ceil(x):return -(-x.numerator//x.denominator)
def calc(H,w,R):
    d=[sum((w[j] for j in range(len(w)) if tuple(sorted((i,j))) in H),F(0)) for i in range(len(w))]
    h=sum((w[i]*w[j] for i,j in H),F(0));m=[ceil(R*x) for x in w]
    c=[x*(1-x)+h/2 for x in d]
    bound=lambda m:sum((x*x*a/b for x,a,b in zip(w,c,m)),F(0))
    v=bound(m);assert sum(m)<=R+len(w);assert v<=F(3,8)/R;assert v<= (5*h/2-4*h*h)/R
    return m,v,bound
H={(0,1),(1,2),(2,3),(3,4),(0,4)};w=[F(x,1000) for x in [432,565,1,1,1]]
m,v,bound=calc(H,w,95);uniform=bound([20]*5)
print('C5 weights',w,'allocation',m,'total',sum(m));print('uniform total 100 error',uniform,float(uniform));print('adaptive error',v,float(v));print('adaptive/uniform',float(v/uniform))
rows=[[str(w),95,str(m),sum(m),str(v),str(uniform)]]
r=Random(95002)
for z in range(1000):
    k=r.randint(2,12);es=list(combinations(range(k),2));r.shuffle(es);H=set()
    for i,j in es:
        if r.random()<.5 and not any(tuple(sorted((i,t))) in H and tuple(sorted((j,t))) in H for t in range(k)):H.add((i,j))
    a=[r.randint(1,100) for i in range(k)];w=[F(x,sum(a)) for x in a];R=r.randint(1,1000);calc(H,w,R)
print('1000 rational allocation checks passed')
with Path(__file__).with_name('allocation_example.csv').open('w') as f:
    wr=csv.writer(f);wr.writerow(['weights','R','allocation','total','adaptive_bound','uniform_bound']);wr.writerows(rows)
