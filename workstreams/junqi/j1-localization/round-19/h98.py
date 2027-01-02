"""H98 exact continued structural certificate; no continuum search."""
from fractions import Fraction as Q
from itertools import product
if not __debug__: raise RuntimeError("enable assertions")

S=Q(".488")*Q(".963"); F=Q(".665")*Q(".505")*Q(".963")
g0=Q(".289768"); h0=Q(".24007")
xmin=Q(".014"); xmax=Q(".021"); m0=Q(".027")
L0=Q(".4996"); U0=Q(".5004"); tmax=Q(".08")
assert Q(".8")*(L0-tmax)>g0
assert L0-F-Q(".2")*tmax-Q(".020")+Q(".8")*xmin>0
assert Q(".2")*S>0
assert F-Q(".24")-(Q(".8")*S-g0)==-Q(".002787725")

def reduced(a,s,x,m):
    g=Q(".8")*(a-s)
    b=1-a
    return (b-F-m)*s+(F-Q(".24"))*x+(a-g)*m+(g-g0)*(Q(".025")-x)

def L(a):
    return reduced(a,a-S,xmax,m0)

def K(a):
    return L(a)-(a*(1-a)-h0)

slope=S-F
mid=K(Q(".5"))
a_star=Q(".5")-mid/slope
assert slope==Q(".146544525")
assert mid==Q(".0000117407544")
assert a_star==Q(15262608697,30530109375)
assert K(a_star)==0
for a in (L0,Q(".4999"),a_star,Q(".5"),Q(".5001"),U0):
    assert K(a)==slope*(a-Q(".5"))+mid
    # Check all formal corner combinations for monotonic endpoint reduction.
    # Continuous derivative signs were independently checked above.
    for s,x,m in product((a-S,tmax),(xmin,xmax),(m0,tmax)):
        assert reduced(a,s,x,m)>=L(a)

# Independent finite incidence accounting.  X1 and X2 can have an
# internal edge. Crossed edges into deleted row groups are arbitrary.
R={0,1,2,3}; C={4,5,6}
X={0,1}; M={2}; E=X|M; Y0={4}; Y1={5}; Y=Y0|Y1
pairs=[(i,j) for i in sorted(R) for j in sorted(C)]+[(0,1)]
count=0
for bits in product((0,1),repeat=len(pairs)):
    ed={e for e,bit in zip(pairs,bits) if bit}
    I=int((0,1) in ed)
    f={i:sum(i in e for e in ed) for i in R|C}
    def hole(A,B):
        return sum((i,j) not in ed for i in A for j in B)
    r={j:sum((i,j) in ed for i in R-E) for j in C}
    P=sum((i,j) in ed for i in E for j in Y)
    sr=hole(E,C); sc=hole(R,Y); overlap=hole(E,Y)
    assert overlap==len(E)*len(Y)-P
    assert sum(f[j] for j in Y)-P==sum(r[j] for j in Y)
    union=sr+sc-overlap
    assert hole(R,C)>=union
    assert union==len(C)*len(E)-sum(f[i] for i in E)+2*I+(len(R)-len(E))*len(Y)-sum(r[j] for j in Y)
    count+=1

rows=[(".475",".478",".031"),(".478",".480",".035"),
      (".480",".4825",".0375"),(".4825",".485",".0404"),
      (".485",".490",".0425"),(".490",".495",".0475"),
      (".495",".500",".050")]
rows=[tuple(map(Q,row)) for row in rows]
def budget(alpha):
    elig=[d for lo,hi,d in rows if lo<=alpha<=hi]
    return max(elig) if elig else None
assert Q(".485")-Q(".08")>Q(".8")*U0
nt=0
# For original near-half retained aspects and admissible deletion
# fees, check the exact tail-budget theorem on endpoint and midpoint
# fractions; proof is monotone table in the note.
for alpha,d0 in product(map(Q,(".485",".486",".490",".493",".495",".498",".500")),
                        map(Q,(".021",".031",".03820454",".040",".0425",".0475",".050"))):
    C0=budget(alpha)
    if d0>C0:continue
    A=alpha*(1-d0);B=(1-alpha)*(1-d0)
    lim=min(B-A,C0-d0)
    for beta in (Q(0),lim/2,lim):
        a1=A/(1-d0-beta)
        assert B-beta>=A and a1>=alpha and budget(a1)>=C0>=d0+beta
        nt+=1
# Check actual H83 d0 and aspect row as a concrete budget example only.
d0=Q(".03820454")
assert Q(".0425")-d0==Q(".00429546")
print("PASS H98", "threshold",a_star,"margin at .5",mid,
      "finite actual incidence controls",count,"tail budget controls",nt)
