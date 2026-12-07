from joint import F,coefficients,exact_bound,env
from pathlib import Path
a,x,y,D=map(F,['1/2','27/100','13/50','7/1000'])
v=F(61,20);v1=v+F(1,20000);I=F(1,1000);gap=F(11,100000)
L=env(v1)[1]-I-gap;T=env(v)[0];ep=F(1,2500)
root=(a-ep,a+ep,x-ep,x+ep,y-ep,y+ep)
leaves={}
for row in Path(__file__).with_name('cover.txt').read_text().splitlines():
    p,*s=row.split();s=list(map(int,s));assert len(s)==7 and p not in leaves
    w=[F(0)]*9
    for i,t in zip([0,1,3],s[:3]):w[i]=F(t,sum(s[:3]))
    z=[F(t,10**6) for t in s[3:]]+[F(0),F(0)]
    leaves[p]=w,z
used=set();maxub=F(0);nodes=0
assert root[3]<=root[0] and root[5]<=1-root[1] and root[2]>=root[5]
def walk(b,p):
    global maxub,nodes
    nodes+=1
    if p in leaves:
        w,z=leaves[p];ub=exact_bound(b,D,L,w,z)
        assert ub<T,(p,ub,T);maxub=max(maxub,ub);used.add(p);return
    assert any(k.startswith(p+'0') for k in leaves) and any(k.startswith(p+'1') for k in leaves)
    i=max(range(0,6,2),key=lambda i:b[i+1]-b[i]);m=(b[i]+b[i+1])/2;l=list(b);r=list(b);l[i+1]=m;r[i]=m
    walk(tuple(l),p+'0');walk(tuple(r),p+'1')
walk(root,'');assert used==set(leaves) and nodes==43 and len(used)==22
assert maxub==F(83338688387562956368520351502827,212295581839078050012500000000000)
print('COVER VERIFIED',nodes,'nodes',len(used),'leaves; max upper',maxub,float(maxub),'strict margin',float(T-maxub))
center=(a,a,x,x,y,y);L0=env(v)[1]-I-gap;base,m,forms=coefficients(center)
rows=['0 0 7/1000 0 35027078149/1698264100000 0 7/1000 0 93684431902949/238436279640000','0 7/1000 0 0 35027078149/1698264100000 7/1000 0 0 31270147699723/79478759880000']
for row,choices in zip(rows,([0,3,6],[0,1,2])):
    z=list(map(F,row.split()));d,l,t=z[:4],z[4:8],z[8];assert min(d+l)>=0 and all(d[i]+l[i]<=m[i] for i in range(4))
    assert sum(d)<=D and sum(l)>=L0 and l[1]+l[3]<=d[1]+d[3] and l[2]+l[3]<=d[2]+d[3] and l[0]+l[2]>=d[0]+d[2] and l[0]+l[1]>=d[0]+d[1]
    assert all(t<=base+sum(u*v for u,v in zip(forms[j],d+l)) for j in choices)
    quad=t-d[1]**2/(2*y*y)-d[2]**2/(2*x*x);assert quad>T
    print('ONE-SIDED QUADRATIC FEASIBLE',quad,float(quad),'margin',float(quad-T))
print('No numerical optimizer used in replay.')
