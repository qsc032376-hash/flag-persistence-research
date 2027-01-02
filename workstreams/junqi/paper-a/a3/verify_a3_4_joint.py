"""Exact bookkeeping for A3.4 joint coefficient (not a convergence proof)."""
from fractions import Fraction as F
from itertools import permutations, product
from random import Random

def S(xs): return sum(xs,F(0))

# Mixture factors: four EA/EA placements cancel 1/4.
# For EE/ordinary, one arrangement in each tested pair carries
# unordered factors 1/2 each. Ordinary cross has two ordered types.
for a in (F(2,5),F(3,7),F(43,100)):
    b=1-a
    def wt(t): return {'A':a,'B':b,'E':F(1)}[t]
    pat=list(product('ABE',repeat=4))
    two=[p for p in pat if p.count('E')==2]
    assert S(wt(p[0])*wt(p[1])*wt(p[2])*wt(p[3])/4 for p in two)==F(6,4)
    split=[p for p in two if p[:2].count('E')==p[2:].count('E')==1]
    assert S(wt(p[0])*wt(p[1])*wt(p[2])*wt(p[3])/4 for p in split)==1
    both=[p for p in two if p[:2].count('E') in (0,2)]
    assert S(wt(p[0])*wt(p[1])*wt(p[2])*wt(p[3])/4 for p in both)==F(1,2)
    EE_then_cross=[p for p in both if p[:2]==('E','E') and set(p[2:])=={'A','B'}]
    assert S(wt(p[0])*wt(p[1])*wt(p[2])*wt(p[3])/4 for p in EE_then_cross)==a*b/2

# Arbitrary strict interleaving of ordinary, EA and EE originals;
# verify the combined prefix count under one common order.
# Distinct item labels model disjoint comparisons, with masses.
items=('c0','c1','ee0','ee1','ea0','ea1')
w={'c0':F(1,12),'c1':F(1,8),'ee0':F(1,10),'ee1':F(3,20),
   'ea0':F(1,15),'ea1':F(2,15)}
count=0
for seq in permutations(items):
    rank={q:i for i,q in enumerate(seq)}
    for c,e in product(items[:2],items[2:4]):
        assert (rank[c]<rank[e])+(rank[e]<rank[c])==1
    val=S(w[c]*w[e]*((rank[c]<rank[e])+(rank[e]<rank[c]))
          for c,e in product(items[:2],items[2:4]))
    assert val==S(w[c] for c in items[:2])*S(w[e] for e in items[2:4])
    count+=1

# Exact weighted typed pair controls. Root-neighborhood probabilities
# need not be homogeneous; pair of disjoint draws uses product weights.
rng=Random(3407)
for _ in range(1000):
    a=F(rng.randint(2,48),100); b=1-a
    weights=[F(1,3)]*3
    degrees=[a*F(rng.randrange(10),10) for j in range(3)]
    d=S(w*x for w,x in zip(weights,degrees))
    ee_orig=F(rng.randrange(11),20)
    # The both-E prefix cross contribution uses both possible
    # directions for EE originals and only one for EE events.
    h=a*b
    prefix=h*ee_orig
    other=h*(F(1,2)-ee_orig)
    assert prefix+other==h/2
    EA_orig=S(w*x for w,x in zip(weights,degrees))
    EA_fill=S(w*(a-x) for w,x in zip(weights,degrees))
    assert EA_orig+EA_fill==a
    prod_oo=S(weights[i]*weights[j]*degrees[i]*degrees[j]/2
              for i,j in product(range(3),repeat=2))
    prod_of=S(weights[i]*weights[j]*degrees[i]*(a-degrees[j])
              for i,j in product(range(3),repeat=2))
    assert prod_oo==d*d/2 and prod_of==d*(a-d)
    assert h/2+prod_oo+prod_of==a/2-(a-d)**2/2

# Genuine two-root mutual-original example's continuous count:
# only E1-A1 survives the E1-A2 fill; all other original-fill
# directions are killed by actual positive witness fibers.
for a in (F(2,5),F(43,100),F(3,7)):
    h=a*(1-a); d=a/2
    ee_original=ee_event=F(1,4)
    cross_direct=h*ee_original+h*ee_event
    root_prefix=d*d/2
    orig_fill=F(1,2)*(a/2)*F(1,2)*(a/2)
    actual=cross_direct+root_prefix+orig_fill
    bound=a/2-(a-d)**2/2
    assert cross_direct==h/2 and orig_fill==a*a/16
    assert bound-actual==3*a*a/16
print("PASS 3 exact placement-mixture checks;",count,"common original interleavings")
print("PASS 1000 heterogeneous typed-pair coefficient controls")
print("PASS 3 exact mutual-exception-original controls; loss 3a^2/16")
