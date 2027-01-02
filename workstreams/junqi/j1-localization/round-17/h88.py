"""H88 exact joint crossed-hole certificate and finite incidence controls."""
from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise RuntimeError("enable assertions")

L=F(".4996")
D=F(".037")
S=F(".488")*(1-D)
s0=L-S
smax=F(".08")
m0=F(".027")
x0=F(".014")
w0=F(".025")-x0
G=F(".665")*F(".505")*(1-D)
g0=F(".58")*L
g1=F(".80")*(F(".5004")-F(".050"))
H=F(".25")-F(".24007")

def raw(s,x,m,w,g):
    return (L-G)*s+(G-F(".24"))*x+(L-g)*m+(g-g0)*w-s*m

def reduced(s,x,m,g):
    return (L-G-m)*s+(G-F(".24")-(g-g0))*x+(L-g)*m+F(".025")*(g-g0)

def certify(g):
    assert g>=g0
    assert L-G-smax>0
    assert G-F(".24")-(g-g0)>=0
    assert L-g-s0>=0
    low=reduced(s0,x0,m0,g)
    assert low==raw(s0,x0,m0,w0,g)
    # All formal corners of relaxed box: the monotonicity proof is above,
    # not a finite search approximation of the full domain.
    for s,x,m in product((s0,smax),(x0,F(".021")),(m0,smax)):
        assert reduced(s,x,m,g)>=low
    return low

low=certify(g1)
assert low==F(50644577097,5000000000000)
assert low-H==F(".0001989154194")
C=(L-G)*s0+(G-F(".24"))*x0+L*m0-g0*w0-s0*m0
assert C==F(".0158940354194")
gstar=(C-H)/(m0-w0)
assert gstar==F(29820177097,80000000000)
assert g0<gstar<G-F(".24")+g0 and gstar<L-s0
assert certify(gstar)==H
assert gstar-g1>F(".0124")
# Smaller H83 envelope is weaker but still contradictory.
D_small=F(".0365")
s_small=L-F(".488")*(1-D_small)
F_small=F(".665")*F(".505")*(1-D_small)
assert L-F_small-smax>0
assert F_small-F(".24")-(g1-g0)>0
assert L-g1-s_small>0
small_low=(L-F_small-m0)*s_small+(F_small-F(".24")-(g1-g0))*x0+(L-g1)*m0+F(".025")*(g1-g0)
assert small_low==F(".01008992262385")
assert small_low-H==F(".00015992262385")

# Independent finite incidence accounting, with one possible same-side
# original edge inside X (including non-triangle-free controls for identity).
# Positive edge mass across chosen row/column populations is allowed,
# and subtraction of common holes uses the actual shared rectangle.
R=set(range(3)); Cset=set(range(3,5))
X={0,1}; M={2}; Y={3}; Y0={3}; Y1={4}
# use Y0∪Y1=all columns, then repeat with one retained medium column.
pairs=[(i,j) for i in R for j in Cset]+[(0,1)]
count=0
for bits in product((0,1),repeat=len(pairs)):
    edge={e for e,bit in zip(pairs,bits) if bit}
    I=int((0,1) in edge)
    f={i:sum(i in e for e in edge) for i in R|Cset}
    def hole(A,B):
        return sum((i,j) not in edge for i in A for j in B)
    O=hole(R,Cset)
    for Y in ({3},{4},{3,4}):
        for A in (X,X|M):
            r1=hole(A,Cset)
            r2=hole(R,Y)
            overlap=hole(A,Y)
            assert r1==len(A)*len(Cset)-sum(f[i] for i in A)+2*I
            assert r2==len(R)*len(Y)-sum(f[i] for i in Y)
            assert O>=r1+r2-overlap>=r1+r2-len(A)*len(Y)
            count+=1
print("PASS H88", "exact lower",low,"strict margin",low-H,"necessary degree threshold",gstar,
      "smaller-envelope margin",small_low-H, "finite incidence identities",count)
