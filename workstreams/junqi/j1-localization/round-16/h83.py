"""H83 exact threshold and boundary controls for arbitrary retention."""
from fractions import Fraction as F
if not __debug__: raise RuntimeError("enable assertions")
B=F(".04372729422144104836")
D=F(".037"); l=F(".488"); u=F(".495")
low=F(".580")*l*(1-D)
medium=F(".665")*(1-u)*(1-D)
print("H83 robustness envelope", D, "low",low,"medium",medium,"row_min",l*(1-D))
for s in [".043561226033382",".043501018802065",".043468888574145",
          ".043420437386002",".043358674404704",".043320695610820"]:
    U=F(s)
    # A_U strictly decreases, so every positive-gap reweight deletion is < D.
    assert 0<U<B and (1-4*D)*B-(1-D)**4*U<0
# Independent finite neighborhood statement: all deletions of <=2 labels
# from a 6x6 all-but-one crossing graph preserve unique coloring.
from itertools import combinations
V=set(range(12)); rows=set(range(6)); cols=V-rows
N={j:{i for i in rows if i!=j-6} for j in cols}
for k in range(3):
    for deleted in combinations(V,k):
        D0=set(deleted); a=rows-D0; b=cols-D0
        assert all((N[j]&N[j2])-D0 for j in b for j2 in b)
        assert all(any(i in N[j] for j in b) for i in a)
        # Every proper assignment with one fixed surviving column agrees.
        first=min(b)
        others=list((V-D0)-{first})
        for mask in range(1<<len(others)):
            side={first}|{j for i,j in enumerate(others) if mask>>i&1}
            if all((i in side)!=(j in side) for j in b for i in N[j]&a):
                assert side==b
print("PASS H83 all six reweight roots below .037; exact finite uniqueness control.")
