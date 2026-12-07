"""Exact template closure dual + XLI continuum integrals; stdlib only."""
from fractions import Fraction as F
from math import isqrt
from itertools import combinations
R=10**10; OUT=10**15
B0=F('0.0437272'); BHI=F('0.0437272942214411')
def floor(x):return x.numerator//x.denominator
def ceil(x):return -floor(-x)
def root(x,up=False):
    z=x*R*R;a=isqrt(floor(z))
    if up and a*a<z:a+=1
    return min(F(1),F(a,R))
def data(parts):
    n=len(parts); E=[tuple(sorted((i,(i+1)%n))) for i in range(n)]; adj=[{j for j in range(n) if tuple(sorted((i,j))) in E} for i in range(n)]
    edge=[parts[i]*parts[j] for i,j in E];types=[]
    for i in range(n):
      for j in range(i,n):
        if (i,j) in E:continue
        common=adj[i]&adj[j];req={tuple(sorted((k,z))) for z in common for k in (i,j)}
        types.append((parts[i]*parts[j] if i!=j else parts[i]**2/2,sum(parts[z] for z in common),sum(1<<E.index(e) for e in req)))
    gs=sorted({c for _,c,_ in types if c>0});ws=[sum(w for w,c,_ in types if c<g) for g in gs]
    pts={}
    for mask in range(1<<len(edge)):
        q=sum(w for i,w in enumerate(edge) if mask>>i&1);u=sum(w for w,c,req in types if mask&req==req);pts[q]=max(pts.get(q,0),u)
    H=[]
    for q,u in sorted(pts.items()):
        while len(H)>=2 and (H[-1][1]-H[-2][1])*(q-H[-1][0]) <= (u-H[-1][1])*(H[-1][0]-H[-2][0]):H.pop()
        H.append((q,u))
    dual=[]
    for (q,u),(r,v) in zip(H,H[1:]):
        lam=(v-u)/(r-q)
        if lam>0:
            c=u-lam*q;assert all(b-lam*a<=c for a,b in pts.items());dual.append((lam,c))
    return sum(edge),gs,ws,H,dual

def death(u,gs,ws,up=False):
    z=[root(2*max(F(0),u-w),up) for w in ws];inc=[g-p for g,p in zip(gs,[F(0)]+gs[:-1])]
    def P(s):return sum(d*min(s,v) for d,v in zip(inc,z))
    return max(P(F(1))/2,max(P(s)-s*s/4 for s in [F(0),F(1)]+z+[min(F(1),2*g) for g in gs]))
def t(v):return (v**4-v*v+2*v)/(2*(1+v*v)**2)
def E(v):return v/(1+v*v)**2

def integral(h,gs,ws,dual,upper):
    # New upper uses both bounds; old lower uses XLI alone, hence not a lower bound on actual Q*.
    def live(x):
        u=x-h;d=death(u,gs,ws,not upper)
        if dual:d=max([d]+[(u-c)/l for l,c in dual])
        return max(F(0),h-d)
    rnd=ceil if upper else floor;res=rnd(h*h/2*OUT)
    for j in range(1500):
        a=h+(F(1,4)-h)*j/1500;b=h+(F(1,4)-h)*(j+1)/1500
        res+=rnd((b-a)*live(a if upper else b)*OUT)
    for j in range(3800):
        a=1+F(j,200);b=a+F(1,200);v=a if upper else b
        res+=rnd((t(b)-t(a))*min(E(v),live(t(v)))*OUT)
    if upper:res+=ceil((F(1,2)-t(F(20)))*E(F(20))*OUT)
    return res
if __name__=='__main__':
    for p in [(1,2,2,10,5),(1,2,2,6,9),(1,2,3,10,4),(1,2,8,5,4),(1,5,8,3,3)]:
        h,gs,ws,H,dual=data([F(x,20) for x in p]);old=integral(h,gs,ws,[],False);new=integral(h,gs,ws,dual,True)
        print(p,'h=',h,'dual=',[(str(a),str(b)) for a,b in dual],'old_lower=',old,'new_upper=',new,'separation=',F(old,OUT)>BHI and F(new,OUT)<B0,flush=True)
