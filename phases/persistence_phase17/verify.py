from fractions import Fraction as Q
from math import comb, factorial
from itertools import combinations, product
import csv
from pathlib import Path

# Coefficient c_k in J(r), derived by v=sqrt(1-4u).
def coeff(k):
    a=Q(comb(2*k,k),4**k*(2*k-1))
    integral=sum((-1)**j*comb(k,j)*( (1-Q(1,2)**(2*j+2))/Q(2*j+2)+(1-Q(1,2)**(2*j+3))/Q(2*j+3)) for j in range(k+1))
    return a*integral/8

def partial(x,N,d):
    y=1-x
    base={0:x**4/3-x**3/2+x/6,1:4*x**3/3-3*x*x/2+Q(1,6),2:4*x*x-3*x}[d]
    for k in range(1,N+1):
        A=2*k+3; b=2*k-1
        term=coeff(k)*x**A/y**b
        mul={0:Q(1),1:A/x+b/y,2:A*(A-1)/x**2+2*A*b/(x*y)+b*(b+1)/y**2}[d]
        base+=term*mul
    return base

def tail(x,N,d):
    y=1-x; z=Q(3,4)*(x/y)**2; K=N+1
    # sum_{k>=K} k^d z^k, d=0,1,2
    sums=[z**K/(1-z),z**K*(K/(1-z)+z/(1-z)**2),z**K*(K*K/(1-z)+2*K*z/(1-z)**2+z*(1+z)/(1-z)**3)]
    return x**3*y/8*(5/x+2/y)**d*sums[d]

N=24; L=Q(17,40); R=Q(11,25)
assert partial(L,N,1)>0
assert partial(R,N,1)+tail(R,N,1)<0
assert partial(R,N,2)+tail(R,N,2)<-Q(9,20)
print('Fprime(left) lower:',float(partial(L,N,1)))
print('Fprime(right) upper:',float(partial(R,N,1)+tail(R,N,1)))
print('Fsecond(right) upper:',float(partial(R,N,2)+tail(R,N,2)))
print('Fsecond tail:',float(tail(R,N,2)))
AL,AR=Q(43258,100000),Q(43259,100000)
assert partial(AL,N,1)>0 and partial(AR,N,1)+tail(AR,N,1)<0
print('Certified alpha bracket:',float(AL),float(AR))
a,c,e=Q(426,1000),Q(1,1000),Q(1,1000)
gap=Q(9,40)*(AL-a-c)**2-Q(21,40)*c*e
assert gap>0
print('Example guaranteed gap:',float(gap))
# Check all mixed four-vertex class multisets. Labels A,B,C,E=0,1,2,3.
prefix={(0,1),(1,2),(0,3)}
matchings=[((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]
rows=[]
for a,b,c,e in product(range(5), repeat=4):
    if a+b+c+e!=4 or c*e==0: continue
    labels=[0]*a+[1]*b+[2]*c+[3]*e
    def edge(pair):return tuple(sorted(labels[i] for i in pair)) in prefix
    count=sum(any(edge(p) for p in m) for m in matchings)
    expected=2 if a+b==2 else (int(a)+2*int(b) if c==2 and e==1 else 2*int(a)+int(b) if c==1 and e==2 else 0)
    assert count==expected,(a,b,c,e,count,expected)
    rows.append((a,b,c,e,count))
with open(Path(__file__).parent/'mixed_patterns.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['a','b','c','e','eligible_matchings']);w.writerows(rows)
print('All mixed class multisets checked:',len(rows))
# Check exact homogeneous coefficient bound K<=3/4 over integer simplex grid.
checks=0
for n in range(1,51):
    for a in range(n+1):
        for b in range(n-a+1):
            for c in range(n-a-b+1):
                e=n-a-b-c
                # 2*n^2 * K
                K2=2*(a+b)**2-a*a-b*b+c*(a+2*b)+e*(2*a+b)
                assert 2*K2<=3*n*n
                checks+=1
print('Coefficient bound grid checks:',checks)
