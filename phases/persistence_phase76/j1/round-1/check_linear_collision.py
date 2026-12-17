"""Exact rational enclosures, pivot enumeration, and small-graph tests for LINEAR_COLLISION.md."""
from fractions import Fraction as F
from itertools import combinations, product
from collections import defaultdict

class I:
    def __init__(self, lo, hi=None):
        self.l=F(lo)
        self.h=self.l if hi is None else F(hi)
        assert self.l<=self.h
    def __add__(self,b):
        b=lift(b)
        return I(self.l+b.l,self.h+b.h)
    __radd__=__add__
    def __neg__(self): return I(-self.h,-self.l)
    def __sub__(self,b): return self+(-lift(b))
    def __rsub__(self,b): return lift(b)-self
    def __mul__(self,b):
        b=lift(b)
        t=[u*v for u in (self.l,self.h) for v in (b.l,b.h)]
        return I(min(t),max(t))
    __rmul__=__mul__
    def __truediv__(self,b):
        b=lift(b)
        assert b.l>0
        return self*I(1/b.h,1/b.l)
    def __rtruediv__(self,b): return lift(b)/self
    def inside(self,lo,hi): return F(lo)<self.l<=self.h<F(hi)
    def box(self):
        # outward decimal interval for display only
        n=10**12
        return f'[{(self.l*n)//1/n:.12f},{-((-self.h*n)//1)/n:.12f}]'
def lift(x): return x if isinstance(x,I) else I(x)
a=I('.4325840424700965','.4325840424700966')
h=F('.2401')
x,y=F('.42'),F('.475')
e=1-x-y
t=(h-x*y)/2
Q=h-F('.007606368')
g=t*t/(e*(Q-x*(y+t/x)**2-y*(x+t/y)**2))
c=I('.46999436618012','.46999436618015')
assert 0<c.l<c.h<F(1,2) and c.l*(1-c.l)<g<c.h*(1-c.h)
mass=[I(x),I(y),(1-c)*e,c*e]
lo,hi=t/mass[2],t/mass[3]
assert lo.inside('.364','.365') and hi.inside('.411','.412')
assert (x+mass[2]).inside('.4756','.4757') and (x+mass[3]).inside('.4693','.4694')
print('Focus: root mass fraction c',c.box())
ds=[]
for p in range(2):
    d=[lo,hi][p]
    edge=[(0,1,I(1)), (1,2+p,d/y), (0,3-p,[hi,lo][p]/x)]
    assert all(0<w.l<=w.h<=1 for _,_,w in edge)
    assert (1-d/(y+mass[3-p])).l>F('.22')
    vals=[]
    for k in range(4):
        for z in product([0,1],repeat=3):
            z=list(z)
            z.insert(k,0)
            A=[m*b for m,b in zip(mass,z)]
            A[k]=a-sum(A)
            if A[k].h<0 or (A[k]-mass[k]).l>0: continue
            assert A[k].l>=0 and (A[k]-mass[k]).h<=0
            cut=sum(w*(A[i]*(mass[j]-A[j])+A[j]*(mass[i]-A[i])) for i,j,w in edge)
            D=a*(1-a)+h-2*cut
            vals.append((D,k,z))
    assert len(vals)==10
    vals.sort(key=lambda item:item[0].l)
    D,k,z=vals[0]
    assert k==2+p and z==[1,0,0,0] and vals[1][0].l>F('.0438')
    assert D.inside(*[('.03677437539','.03677437541'),('.03560213529','.03560213532')][p])
    ds.append(D)
    print('PQ'[p],len(vals),'feasible extreme assignments, D*',D.box(),'runner-up',vals[1][0].box())
assert (ds[0]-ds[1]).l>F('.00117')
print('D* gap',(ds[0]-ds[1]).box())

# Verify the constants in the scalable proof at the worst corners.
u=a.l-F(3,700)
v=1-a.h-F(4,700)
assert u-F('.005')>F('.42')
assert u*(v-a.h)>F('.05')*(u+a.h)
assert F('.05')*F('.01')>F('.3')*F('.01')/7
assert F('.4')<u
print('Uniform constants PASS')

for k,h0 in [(275,F(0)),(185,F('.1945'))]:
    loss=(1-F(3,2*k))**2/5-(F(161,6)-F(553,12)*h0)/k
    assert loss>F(1,10)
    print('k',k,'loss lower coefficient',loss)

# Labeled triangle-free graphs via adding each possible independent neighborhood.
# Compare cuts as affine functions of a, in the entire certified interval.
def graphs(n):
    if n==0:
        yield []
        return
    for adj in graphs(n-1):
        for m in range(1<<(n-1)):
            if all(not (adj[i]&m) for i in range(n-1) if m>>i&1):
                yield [v|((m>>i&1)<<(n-1)) for i,v in enumerate(adj)]+[m]
total=0
for n in range(1,7):
    k=int(a.l*n)
    assert k==int(a.h*n)
    rows=defaultdict(dict)
    num=0
    for adj in graphs(n):
        num+=1
        seq=tuple(sorted(v.bit_count() for v in adj))
        m=sum(seq)//2
        sig_times_n3=n*m-sum(d*d for d in seq)
        best_free=m
        lines=set()
        for mask in range(1<<n):
            pop=mask.bit_count()
            cross=sum((adj[i]&~mask).bit_count() for i in range(n) if mask>>i&1)
            best_free=min(best_free,m+pop*(n-pop)-2*cross)
            if pop==k:
                for i,v in enumerate(adj):
                    if not mask>>i&1:
                        slope=v.bit_count()-2*(v&mask).bit_count()
                        lines.add((cross-k*slope,n*slope))
        best=max(lines,key=lambda s:s[0]+a.l*s[1])
        assert all(best[0]+a.h*best[1]>=j+a.h*b for j,b in lines)
        assert sig_times_n3<=n*best_free<=3*sig_times_n3
        # Exact integer form of 4 E[tD] >= 7 h sigma + 9 sigma^2.
        w=0
        for v in adj:
            deg=v.bit_count()
            tnum=deg*(n-deg)
            Dnum=tnum-sum(adj[i].bit_count() for i in range(n) if v>>i&1)
            assert Dnum>=0
            w+=tnum*Dnum
        assert 4*n*w>=7*n*m*sig_times_n3+9*sig_times_n3**2
        rows[seq][best]=adj
    total+=num
    col=sum(len(v)>1 for v in rows.values())
    print('n',n,'graphs',num,'degree laws',len(rows),'D* collisions (# laws)',col)
    if col:
        key=next(s for s,l in rows.items() if len(l)>1)
        print('example',key,[(line,[(i,j) for i,j in combinations(range(n),2) if adj[i]>>j&1]) for line,adj in rows[key].items()])
assert total==6228
print(total,'labeled triangle-free graphs, sigma <= D_free <= 3*sigma PASS')
