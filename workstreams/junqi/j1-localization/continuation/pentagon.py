"""H11: exact realization and lower checks on the old template-test upper."""
from fractions import Fraction as F
from pathlib import Path
import csv
from itertools import product
if not __debug__:
    raise RuntimeError('enable assertions')
w=[F(j,20) for j in (6,5,3,3,3)]
V=range(5)
N=[{(i-1)%5,(i+1)%5} for i in V]
def K(y):
    return [sum(w[j]*y[j] for j in N[i]) for i in V]
def E(y):
    return sum(a*b for a,b in zip(w,y))
f=K([1]*5)
h=E(f)/2
Q=E([x*x for x in f])
sigma=h-Q
var=Q-4*h*h
k=K(f)
p=max(f)
D=p*(1-p)-k[f.index(p)]
Z=E([sum(w[j]*min(f[i],f[j]) for j in N[i]) for i in V])
R=E([x*(h-x) for x in k])
assert sum(w)==1 and all(not (N[i]&N[j]) for i in V for j in N[i])
assert min(f)==F('.3') and p==F('.45')
assert (h,sigma,var,R/Z)==(F(81,400),F(9,250),F(99,40000),F(201,5440))
assert F('.22')/16<sigma<F('31/800') and R/Z>F('.02')
assert sigma/(1+F('.25')/F('.15'))>F('.013')
print('degree',*f,'Kf',*k)
a=F('.432584')
costs=[]
for i in V:
    for bits in product([0,1],repeat=4):
        x=[0]*5
        for j,b in zip(sorted(set(V)-{i}),bits):
            x[j]=w[j]*b
        x[i]=a-sum(x)
        if 0<=x[i]<=w[i]:
            crossing=sum(x[j]*(w[m]-x[m]) for j in V for m in N[j])
            costs.append(h+a*(1-a)-2*crossing)
edit=min(costs)
print('edit at',a,'=',edit)
assert edit-F('1e-6')>F('.087') and edit+F('1e-6')<F('.088')
assert min(w)**2*F('.14')>F('.000028')

path=Path(__file__).resolve().parents[2]/'e6-chain/ledger.csv'
row=next(x for x in csv.DictReader(path.open()) if x['chart']=='global' and x['id']=='61')
idx=[int(v*m) for v,m in zip([p,1-p,h,sigma,D],[16,16,32,128,32])]+[0,0]
assert list(map(int,row['indices'].split()))==idx and row['status']=='OPEN'
assert {p*(1-p)-k[j] for j in V if f[j]==p}=={F('.0675'),F('.0825')}
assert all(int(32*v)==2 for v in [F('.0675'),F('.0825')])
print('row',row['id'],idx,'D',D,'upper',row['total_upper'])
print('h sigma V R Z',h,sigma,var,R,Z)
# Against any template, minimize a lower bound on the RHS of (14).
# Closed (x,y) mesh. D>= (sigma-t*e-h+t)/2, mu>=h-t and >=.15 e.
best=(1,)
for j in range(101):
    for k in range(j,201-j):
        x,y=F(j,200),F(k,200)
        X,Y=x+F(1,200),y+F(1,200)
        t=x*y
        T=X*Y
        e=max(0,1-X-Y)
        m=max(h-T,F('.15')*e)
        holes=max(0,(sigma-T*(1-x-y)-h+t)/2)
        U=t*t/2+t*y*y/6+e*t*(1+y)/2+m/2+F('6.83')*t*holes
        best=min(best,(U,j,k))
print('template (14) lower',*best)
assert best[0]>F('.043728')



i = [h-x for x in K(f)]
D = [d*(1-d)-x for d,x in zip(f, K(f))]
assert E(i)==sigma and E(D)==2*sigma
X, Y = [v-sigma for v in i], [v-2*sigma for v in D]
R1 = E([v*(h-v) for v in i])
R3 = E([v*v for v in Y])


def residual(lam):
    return E([(y-lam*x)**2 for x,y in zip(X,Y)])


# Upper bounds on the guaranteed score loss, even taking m=.5.
k = F(".2116")/4
for C in [F("4.165"), F("6.905")]:
    P = C*R1/2+2*C*residual(F(1,2))+R3/2
    J = k-(C*(2-7*h/2)+(1-h)/2)*sigma+(2+9*C/2)*sigma**2+P
    assert J < 0
    print("moment (6) loss upper", C, J)
C = F("4.165")
lam = (2*C+1)/(4*C)
Pj = (F(1,2)+2*C*lam**2)*R1+2*C*residual(lam)
imbalance = E([v*abs(1-2*d) for d,v in zip(f,D)])
J = (k-(2*C+F(1,2)-(4*C+F(5,2)-2*C*lam**2)*h)*sigma
     +2*C*(2-lam)**2*sigma**2+Pj+F("1.27")*imbalance)
assert J < 0
print("moment (9) loss upper", J)
print("PASS outside tabulated exclusions, no lower score inferred")
