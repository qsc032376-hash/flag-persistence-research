"""H11: exact realization and lower checks on the old template-test upper."""
from fractions import Fraction as F
from pathlib import Path
import csv
from itertools import product
if not __debug__:
    raise RuntimeError('enable assertions')
w=[F('.21')/50]*100+[F('.58')/50]*50
V=range(150)
N=[set() for _ in V]
for i,j in product(range(100),range(50)):
    if (j-i)%50 < (41 if i<50 else 43):
        N[i].add(100+j)
        N[j+100].add(i)
def K(y):
    return [sum(w[j]*y[j] for j in N[i]) for i in V]
def E(y):
    return sum(a*b for a,b in zip(w,y))
f=K([1]*150)
h=E(f)/2
Q=E([x*x for x in f])
sigma=h-Q
var=Q-4*h*h
k=K(f)
p=max(f)
D=p*(1-p)-k[f.index(p)]
Z=E([sum(w[j]*min(f[i],f[j]) for j in N[i]) for i in V])
R=E([x*(h-x) for x in k])
assert min(f)==F('.3528') and p==F('.4988')
for start,stop,u,v in [(0,50,F('.4756'),F(524349,3125000)),
                       (50,100,F('.4988'),F(549927,3125000)),
                       (100,150,F('.3528'),F(214977,1250000))]:
    assert all(f[j]==u and k[j]==v for j in range(start,stop))
assert all(not(N[i]&N[j]) for i in V for j in N[i])
assert h==F(12789,62500) and sigma==F(10213539,312500000) and var==F(34818357,7812500000)
assert F('.1997')<h<F('.24925') and F('.22')/16<sigma<F('31/800') and var>F('5e-9')
assert F('.432584')*(1-F('.432584'))-h>F('.04')
assert R/Z>F('.02') and F('.14')*w[0]*f[0]>F('.000028')
assert w[0]**2*(F('.58')-f[50])>F('1e-7')
assert h>F('.1945') and sigma>F('.704')*F('.00344')
path=Path(__file__).resolve().parents[2]/'e6-chain/ledger.csv'
row=next(x for x in csv.DictReader(path.open()) if x['chart']=='global' and x['id']=='61')
idx=[int(v*m) for v,m in zip([p,1-p,h,sigma,D],[16,16,32,128,32])]+[0,0]
assert list(map(int,row['indices'].split()))==idx and row['status']=='OPEN'
print('row',row['id'],idx,'D',D,'upper',row['total_upper'])
print('h sigma V R Z',h,sigma,var,R,Z)
# Against any template, minimize a lower bound on the RHS of (14).
# Closed (x,y) mesh. D>= (sigma-t*e-h+t)/2, mu>=h-t and >=.1764 e.
best=(1,)
for j in range(101):
    for k in range(j,201-j):
        x,y=F(j,200),F(k,200)
        X,Y=x+F(1,200),y+F(1,200)
        t=x*y
        T=X*Y
        e=max(0,1-X-Y)
        m=max(h-T,F('.1764')*e)
        holes=max(0,(sigma-T*(1-x-y)-h+t)/2)
        U=t*t/2+t*y*y/6+e*t*(1+y)/2+m/2+F('6.83')*t*holes
        best=min(best,(U,j,k))
print('template (14) lower',*best)
assert best[0]>F('.043728')
