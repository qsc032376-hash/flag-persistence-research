"""Independent exact adversarial controls for the A3.7 geometric audit."""
from fractions import Fraction as F
from itertools import product
if not __debug__:
    raise RuntimeError("enable assertions")
tau=F(1,10**54)
k=F(".43258404247")
b=1-k

class Graph:
    def __init__(self, weights, target, edges):
        self.mu=list(map(F,weights))
        self.n=len(self.mu)
        self.V=set(range(self.n))
        self.A=set(target)
        self.B=self.V-self.A
        self.W=[[F(0) for _ in self.V] for _ in self.V]
        for i,j,w in edges:
            assert i!=j and 0<=w<=1
            self.W[i][j]=self.W[j][i]=F(w)
        assert sum(self.mu)==1 and min(self.mu)>0
        assert self.mass(self.A)==k
        assert not any(self.W[i][j]*self.W[j][l]*self.W[l][i] for i,j,l in product(self.V,repeat=3))
    def mass(self,X):
        return sum((self.mu[i] for i in X),F(0))
    def deg(self,i,X):
        return sum((self.mu[j]*self.W[i][j] for j in X),F(0))
    def miss(self,i,X):
        return self.mass(X)-self.deg(i,X)
    def pair(self,X,Y,missing=False):
        return sum((self.mu[i]*self.mu[j]*(1-self.W[i][j] if missing else self.W[i][j])
                   for i in X for j in Y),F(0))
    def edge_mass(self):
        return self.pair(self.V,self.V)/2
    def cut_edit(self,X):
        Y=self.V-X
        return self.pair(X,Y,True)+(self.pair(X,X)+self.pair(Y,Y))/2
    def decomp(self):
        ea={i for i in self.A if self.miss(i,self.B)>tau}
        eb={i for i in self.B if self.miss(i,self.A)>tau}
        E0=ea|eb
        r0=self.mass(E0)
        e=self.cut_edit(self.A)
        M=self.pair(self.A,self.B,True)
        assert e<=tau*tau/16
        assert r0<=2*M/tau<=2*e/tau<=tau/8
        ao=self.A-ea; bo=self.B-eb
        XA={i for i in E0 if self.miss(i,bo)<=tau}
        XB={i for i in E0 if self.miss(i,ao)<=tau}
        assert not XA&XB
        A=ao|XA; B=bo|XB; E=E0-XA-XB
        assert self.pair(A,A)==self.pair(B,B)==0
        gamma=self.mass(A|B)
        p=self.mass(A)
        t=self.mass(E)/gamma
        a=p/gamma; bb=self.mass(B)/gamma
        D=self.pair(A,B,True)/gamma**2
        h=abs(p-k); T=D+t
        assert a+bb==1 and gamma==1/(1+t)
        assert h<=r0 and t<=2*r0 and D<=4*(e+r0)
        assert h+T<=(4+14/tau)*e
        for I,J in ((A,B),(B,A)):
            for i in I:
                assert self.miss(i,J)/gamma<2*tau
        da={z:self.deg(z,A)/gamma for z in E}
        db={z:self.deg(z,B)/gamma for z in E}
        for z in E:
            assert da[z]<a-tau/gamma<=a-tau
            assert db[z]<bb-tau/gamma<=bb-tau
            assert da[z]*db[z]<=D
        e_da=sum(self.mu[z]*da[z] for z in E)/self.mass(E) if E else 0
        e_db=sum(self.mu[z]*db[z] for z in E)/self.mass(E) if E else 0
        m=a-e_da
        Np=gamma**2*(D+t*m)
        IE=self.pair(E,E)/2
        aug=self.cut_edit(A)
        assert m+e_db<=1
        assert aug==Np+gamma**2*t*e_db+IE
        assert 0<=IE<=gamma**2*t*t/2
        assert tau*T/4<=Np<=T
        assert aug+h*(1-h)<=h+D+t+t*t/2<=h+F(3,2)*T
        return dict(E0=E0,AO=ao,BO=bo,XA=XA,XB=XB,A=A,B=B,E=E,gamma=gamma,
                    t=t,D=D,T=T,h=h,Np=Np,da=da,db=db,edB=e_db,e=e,aug=aug)

# Exact equality at both old retention and simultaneous absorption thresholds.
# Core labels A_main,C,B_main; R and S misplaced, both absorbed.
r=tau*tau/1000
M,C,R,BM,S=range(5)
weights=[k-2*r,r,r,b-r,r]
g=Graph(weights,{M,C,R},[
    (M,BM,1),
    (C,BM,1-(tau-r)/(b-r)),
    (R,M,1-tau/(k-r)),
    (R,C,1-tau/(k-r)),
    (S,BM,1-tau/(b-r)),
    (R,S,1),
])
d=g.decomp()
assert g.miss(C,g.B)==tau and C not in d["E0"]
assert g.miss(R,d["AO"])==tau and g.miss(S,d["BO"])==tau
assert d["XA"]=={S} and d["XB"]=={R} and d["E"]==set()
assert d["h"]==0 and d["D"]>0 and d["t"]==0

# Actual positive minimum edit, bad d_B face: original density is a lower
# bound for all target cuts. This does not create any near-optimal history.
stress=0
for j in (64,128,1024,32768,2**20,2**40):
    r=tau/j
    A0,B1,B2,Z=range(4)
    weights=[k-r,b-2*tau,2*tau,r]
    for fractional in (False,True):
        edges=[(A0,B1,1),(A0,B2,1)]
        if fractional:
            edges.extend([(Z,B1,1-2*tau/b),(Z,B2,1-2*tau/b)])
        else:
            edges.append((Z,B1,1))
        g=Graph(weights,{A0,Z},edges)
        d=g.decomp()
        e0=k*b-g.edge_mass()
        assert e0==d["e"]==2*tau*r>0
        assert d["E0"]==d["E"]=={Z}
        assert d["D"]==0 and d["T"]==d["t"]==r/(1-r)
        assert d["h"]==r and d["da"][Z]==0
        assert d["db"][Z]==(b-2*tau)/(1-r)>F(".5")
        assert (d["h"]+d["Np"])/e0>1/(2*tau)
        assert d["t"]*d["edB"]/d["T"]>F(".5")
        stress+=1

# Complete biclique cases with target cut corrected up or down.
# Proof of actual minimum: with smaller mass p and target mass k,
# overlap in target cut x from smaller side is
#  x(1-p-k+x)+(k-x)(p-x), convex in x. All feasible x form
# one interval, giving exact max at one of its endpoints.
bic=0
for delta in (tau*tau/1000,tau*tau/100000):
    for sign in (-1,1):
        p=k+sign*delta
        assert 0<p<1-p
        if sign>0:
            # true side 0+1, target {0}
            g=Graph([k,delta,1-p],{0},[(0,2,1),(1,2,1)])
        else:
            # true side {0}, target {0,1}
            g=Graph([p,delta,b],{0,1},[(0,1,1),(0,2,1)])
        d=g.decomp()
        lo=max(F(0),k-(1-p)); hi=min(k,p)
        def overlap(x):
            y=k-x
            return x*(1-p-y)+y*(p-x)
        e0=p*(1-p)+k*b-2*max(overlap(lo),overlap(hi))
        assert e0==delta*(1-delta)==d["e"]
        assert d["T"]==0 and d["h"]==delta and d["Np"]==0
        bic+=1

# h=0,T>0: small weighted uniform omission on target split.
# The actual edit equals the total original density deficit, by the same
# all-cut lower bound as the stress family.
z=tau*tau/1000
g=Graph([k,b],{0},[(0,1,1-z)])
d=g.decomp()
assert d["h"]==d["t"]==0 and d["D"]==d["T"]==d["e"]==k*b*z
assert d["e"]==k*b-g.edge_mass()>0

# Nonnegative square and target-mass comparison including degenerate
# zero coordinates. No claim about actual chronology is made.
sq=0
for K,h,N in product((F(".469796085886"),F(".469796085887"),F(1,10),F(2)),
                     (F(0),F(1,1000),F(1,10)),
                     (F(0),F(1,2000),F(1,10))):
    lhs=K*h*h+N*N-K/(1+K)*(h+N)**2
    assert lhs==(K*h-N)**2/(1+K)>=0
    if h+N>0: assert K*h*h+N*N>0
    sq+=1
print("PASS A3.7 exact threshold-equality initial retention and dual absorption")
print("PASS A3.7 genuine positive-minimum-edit, positive d_B stress controls",stress)
print("PASS A3.7 T=0<h complete biclique controls",bic,"and h=0<T weighted control")
print("PASS A3.7 ratio square",sq,"and exact whole/core cut accounting")
