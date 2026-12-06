from star_chain import solve
from itertools import product
from fractions import Fraction as F

H=[(i,i+1) for i in range(6)]+[(0,6)]
chords=[tuple(sorted((i,(i+3)%7))) for i in range(7)]
T=[set(H),{(0,1),(5,6),(3,4),(0,6)}]
W=[3,1]
raw=solve(7,H,T,W);cut=solve(7,H,T,W,[(0,chords,3)])
print('C7 two-stage (twice):',raw,cut)
assert raw[2]==30 and raw[4]==28 and cut[2]==cut[4]==28
raw=solve(7,H,[set(H)],[1]);cut=solve(7,H,[set(H)],[1],[(0,chords,3)])
print('C7 single-stage (twice):',raw,cut)
assert raw[2]==7 and raw[4]==6 and cut[2]==cut[4]==6
# C7 blow-up: optimize exact count over orientation sizes, independently by cyclic DP.
for r in range(1,101):
    best=-1
    # For fixed start x, DP over the remaining six classes. O(r^3), optimize by separate affine endpoint argument.
    # Explicit binary-orientation enumeration: multilinearity implies a binary optimum; also check arbitrary integer sizes r<=5.
    best=max(sum(x[i]*(r-x[(i+1)%7]) for i in range(7)) for x in product((0,r),repeat=7))
    assert best==3*r*r
    if r<=5:
        full=max(sum(x[i]*(r-x[(i+1)%7]) for i in range(7)) for x in product(range(r+1),repeat=7))
        assert full==best
print('C7 blow-up binary endpoints checked r=1..100; full size vectors r=1..5; all assertions passed')
