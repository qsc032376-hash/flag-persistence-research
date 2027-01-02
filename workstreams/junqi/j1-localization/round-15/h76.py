"""Exact bookkeeping and finite witness-type controls for H76 continuous proofs."""
from fractions import Fraction as Q
from itertools import product
if not __debug__:
    raise RuntimeError("enable assertions")

a0,c0,p0,s0=Q(2,9),Q(1,9),Q(3,4),Q(1,2)
b0=a0*a0
h=2*b0
assert 4*a0+c0==1
S=Q(1,2)-h
T=h*(1-h)/2
m=p0*b0*h*(1-s0*s0)/2
Y=(2*p0-p0*p0)*b0*h
loss=Y-2*m
assert m==Q(1,729) and Y==Q(10,2187) and loss==Q(4,2187)
P=h*S-(2*b0*h+c0*c0*h/4)
old=T-P
assert P==Q(194,6561) and T==Q(292,6561) and old==Q(98,6561)
assert old<Q(".04372729422144104836")

# Analytic integration over the two identical KI/JL intermediate-price laws.
# Each has unmodified selected-strip ranks z<s0 plus nonselected full rank law.
one_internal_integral=b0*h*((1-p0)/2+p0*s0*s0/2)
assert 2*one_internal_integral==b0*h-2*m
base=2*p0*one_internal_integral
isolated=p0*(c0*c0/2)*(h/2)
assert base==Q(7,4374) and isolated==Q(1,4374)
strict=base+isolated
assert strict==loss
strict_color=isolated
atomA=p0*h*(b0+2*a0*c0)
atomB=p0*h*b0
lo,hi=strict_color-atomB,strict_color+atomA
assert lo==Q(-5,1458) and hi==Q(11,1458)
assert lo<0<hi
widthA=2*a0+c0
C0=Q(3,32)
kappa=1/((2+(4*widthA-2)**2)*C0)
extra=kappa*strict_color**2
assert kappa==Q(432,83) and extra==Q(4,14703201)>0
assert not loss>=strict+extra
# H71's original distance to interval is zero; the H76 centered version
# also detects impossibility at zero protected loss in this control.
ell=loss-strict
assert ell==0 and (strict_color+(4*widthA-2)*ell)**2>2*(C0-ell)*ell

# Positive additional safe detections at an actual chosen tie slice.
early_mass=2*a0*c0
tie_recovery=p0*h*early_mass
assert tie_recovery==Q(8,2187)>0
assert old-loss+strict+tie_recovery>old

# Finite witness-type controls. Represent vertex labels by a tuple:
# (class, selected strip flag, rational rank coordinate). These exhaustive
# flags exercise the symbolic formula from the proof but do not discretize
# or prove continuum feasibility. Distinct vertices of same class are
# treated as distinct labels; triangle-free original edge role is exact.
classes=("K","I","J","L","D")
test_coords=(Q(1,4),Q(1,2),Q(3,4))
def vertex(cls,sel=False,z=Q(1,4)):
    return cls,sel,z
def pair_type(v,w): return frozenset((v[0],w[0]))
def rank(v,w):
    typ=pair_type(v,w)
    if typ==frozenset(("I","J")):
        return h*(v[2] if v[0]=="I" else w[2])
    if typ==frozenset(("K","L")):
        return h*(v[2] if v[0]=="L" else w[2])
    return None
def price(v,w,new=False):
    if rank(v,w) is not None: return Q(0) # originals installed
    typ=pair_type(v,w)
    if typ==frozenset(("D",)): return h/2
    if typ==frozenset(("K","I")):
        k,i=(v,w) if v[0]=="K" else (w,v)
        return Q(0) if new and k[1] and i[2]>=s0 else h*i[2]
    if typ==frozenset(("J","L")):
        j,l=(v,w) if v[0]=="J" else (w,v)
        return Q(0) if new and j[1] and l[2]>=s0 else h*l[2]
    if typ==frozenset(("K","J")):
        return h if new and (v[1] or w[1]) else Q(0)
    return h
def early(v,w):
    return pair_type(v,w) in (frozenset(("D","K")),frozenset(("D","I")))
def installed(v,w,t,with_early=False):
    p=price(v,w,True)
    return rank(v,w) is not None or p<t or (p==t and with_early and early(v,w))
vertices=[vertex(cls,sel,z) for cls,sel,z in product(classes,(False,True),test_coords)]
checks=0
for first,second,affected_class in (("I","J","J"),("K","L","K")):
    for v,w in product([x for x in vertices if x[0]==first],
                       [x for x in vertices if x[0]==second]):
        r=rank(v,w)
        affected=(v if v[0]==affected_class else w)[1]
        old_max=[max(price(v,k),price(w,k)) for k in vertices]
        new_max=[max(price(v,k,True),price(w,k,True)) for k in vertices]
        assert min(old_max)==r
        assert min(new_max)==(h if affected else r)
        if affected:
            assert not any(installed(v,k,h,True) and installed(w,k,h,True)
                           for k in vertices)
        checks+=len(vertices)
# Both source and receiving strip requests have actual selected labels;
# the essential-supremum h follows from all z in [s0,1), not these samples.
for k,j in product([x for x in vertices if x[0]=="K"],
                   [x for x in vertices if x[0]=="J"]):
    for i in [x for x in vertices if x[0]=="I"]:
        r=rank(i,j)
        if price(k,i,True)<r and price(k,j)<r:
            assert k[1] and price(k,j,True)==h
    for l in [x for x in vertices if x[0]=="L"]:
        r=rank(k,l)
        if price(j,l,True)<r and price(k,j)<r:
            assert j[1] and price(k,j,True)==h

# Finite algebra illustration: the centered inequality implies the
# Cauchy--Schwarz uncentered H76.1 for any compatible nonnegative loss.
count=0
for a,ell,s in product((Q(0),Q(1,4),Q(1,2),Q(5,9),Q(1)),
                       (Q(i,1024) for i in range(33)),
                       (Q(i,512) for i in range(-10,11))):
    b=4*a-2
    if ell<=C0 and (s+b*ell)**2<=2*(C0-ell)*ell:
        assert s*s<=(2+b*b)*C0*ell
        count+=1
print("PASS H76 exact balanced continuum-model arithmetic:",m,loss,strict,strict_color,lo,hi)
print("strict-pressure correction",extra,"safe actual tie recovery",tie_recovery,"old score",old)
print("PASS",checks,"finite witness-type checks; continuum justification in H76.md")
print("PASS",count,"centered-to-uncentered exact scalar checks")
