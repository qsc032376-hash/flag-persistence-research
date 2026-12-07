from fractions import Fraction as F
from itertools import product
from pathlib import Path

def t(k): return 2*k/(1+k*k)
def env(v): return (v**4-v*v+2*v)/(2*(1+v*v)**2),v/(1+v*v)**2

def model(a,x,y,D,L,ep=F(0)):
    al,au=a-ep,a+ep;xl,xu=x-ep,x+ep;yl,yu=y-ep,y+ep
    assert 0<xl<=xu<=al and 0<yl<=yu<=1-au
    rl,rh=al-xu,au-xl;sl,sh=1-au-yu,1-al-yl
    Alo,Ahi=rl/(2*yu),rh/(2*yl);Blo,Bhi=sl/(2*xu),sh/(2*xl)
    clo,chi=xl/yu,xu/yl;plo,phi=yl/xu,yu/xl
    m=[xu*yu,rh*yu,xu*sh,rh*sh];base=(1-xl*xl-yl*yl)/2
    forms=[]
    for i,j in product(range(3),repeat=2):
        b1,b2=int(i>0),int(j>0);g1,g2=int(i==2),int(j==2)
        q=[-1+2*b1*Ahi+2*b2*Bhi,chi-1+2*g2*Bhi,phi-1+2*g1*Ahi,-1+b1*chi+b2*phi]
        k=[2*(Alo+Blo),b1*clo,b2*plo,g1*clo+g2*plo]
        forms.append(q+[-v for v in k])
    rows=[[1]*4+[0]*4,[0]*4+[-1]*4,[0,-1,0,-1,0,1,0,1],[0,0,-1,-1,0,0,1,1],[1,0,1,0,-1,0,-1,0],[1,1,0,0,-1,-1,0,0]]
    rhs=[D,-L,0,0,0,0]
    sets=[[(rh,yu,[1]),(rh,sh,[3]),(rh,1-al,[1,3])],[(sh,xu,[2]),(sh,rh,[3]),(sh,au,[2,3])]]
    return base,m,forms,rows,rhs,sets,(rl,sl)

def bound(M,lo,hi,weights,prices):
    base,m,forms,rows,rhs,sets,lower=M
    rows=rows[:];rhs=rhs[:]
    for ss,k in zip(sets,hi):
        if k==1:continue
        for u,w,inds in ss:
            if not u*w:continue
            row=[F(0)]*8
            for i in inds:row[i]=-2*k/(1-k);row[4+i]=1
            rows.append(row);rhs.append(u*w*2*k*k/(1+k*k))
    assert len(weights)==9 and sum(weights)==1 and min(weights)>=0
    assert len(prices)==len(rows) and min(prices)>=0
    c=[sum(w*f[i] for w,f in zip(weights,forms))-sum(w*r[i] for w,r in zip(prices,rows)) for i in range(8)]
    loss=sum(u*u*t(k)**2/2 for u,k in zip(lower,lo))
    return base-loss+sum(w*q for w,q in zip(prices,rhs))+sum(m[i]*max(0,c[i],c[4+i]) for i in range(4))

a,x,y,D,L=map(F,['1/2','3/10','1/10','1/100','7/250'])
T=env(F(3))[0];assert T==F(39,100) and L==env(F(3))[1]-F(2,1000)
M=model(a,x,y,D,L);base,m,forms,rows,rhs,sets,lower=M
z=list(map(F,['0','0','0','1/100','1/125','1/100','1/100','0']))
assert min(z)>=0 and all(sum(q*v for q,v in zip(row,z))<=b for row,b in zip(rows,rhs))
assert all(z[i]+z[4+i]<=m[i] for i in range(4))
pen=[]
for ss in sets:
    vals=[F(0)]
    for u,w,inds in ss:
        l=sum(z[4+i] for i in inds);d=sum(z[i] for i in inds)
        if l+d and w:vals.append(u*l*l/(2*w*(l+d)))
    pen.append(max(vals))
old=base+min(sum(q*v for q,v in zip(f,z)) for f in forms)-sum(pen)
assert old==F(119,300) and old>T
leaves={}
content=Path(__file__).with_name('cover.txt').read_text().strip()
h=0
for c in content:h=(h*131+ord(c))%1000000007
assert h==102141351
for row in content.splitlines():
    path,w,p=row.split();w=list(map(int,w.split(',')));p=list(map(int,p.split(',')))
    assert path not in leaves and sum(w)>0
    leaves[path]=([F(v,sum(w)) for v in w],[F(v,10**7) for v in p])
used=set();intervals=[];nodes=0
def walk(lo,hi,path):
    global nodes
    nodes+=1
    if path in leaves:
        w,p=leaves[path];ub=bound(M,lo,hi,w,p)
        assert ub<F(388,1000)
        intervals.append((lo,hi,w,p,ub));used.add(path);return
    assert any(p.startswith(path+'0') for p in leaves) and any(p.startswith(path+'1') for p in leaves)
    i=max(range(2),key=lambda j:lower[j]**2*(t(hi[j])**2-t(lo[j])**2))
    mid=(lo[i]+hi[i])/2;ll=list(lo);hh=list(hi);ll[i]=mid;hh[i]=mid
    walk(lo,tuple(hh),path+'0');walk(tuple(ll),hi,path+'1')
walk((F(0),F(0)),(F(1),F(1)),'')
assert used==set(leaves) and nodes==141 and len(used)==71
upper=max(v[-1] for v in intervals)
assert upper==F(15635273651658067589748734711,40298577852923516035000000000)
print('point replay',nodes,len(leaves),'old',old,'upper',upper,float(upper))
for ep in [F(1,100000),F(1,10000),F(1,5000),F(1,2000)]:
    MM=model(a,x,y,D,env(F(3)+ep)[1]-F(2,1000),ep)
    ub=max(bound(MM,lo,hi,w,p) for lo,hi,w,p,_ in intervals)
    print('box halfwidth',ep,'upper',float(ub),'exact',ub,'pass',ub<T)
    if ep==F(1,10000):
        assert ub==F(453309674335716982954616076051773877025890346280971616887,1165018558014393493194943775392739223687399000000000000000) and ub<T
print('Independent rational replay complete.')
