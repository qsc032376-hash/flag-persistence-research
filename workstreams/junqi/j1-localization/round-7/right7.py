"""Exact discrete controls for RIGHT7. No assertion about realizability of scalar records."""
from fractions import Fraction as Q
from itertools import product, combinations_with_replacement

if not __debug__:
    raise RuntimeError("Enable assertions")


def bound(k, c):
    weighted = sum(a*b for a, b in zip(k, c))
    largest = max(Q(sum(c[:i]), i) for i in range(1, len(k)+1))
    return weighted <= sum(k)*largest


count = 0
for n in range(1, 6):
    for increasing in combinations_with_replacement(range(4), n):
        k = increasing[::-1]
        for c in product(range(3), repeat=n):
            assert bound(k, c)
            count += 1
assert not bound((1, 2), (0, 1))  # reflected direction is unsafe
print("decreasing weights against maximal prefix means", count, "reversed control rejected")

# z0, only internal, only crossing, both in tenths
count = 0
for n, a, b, z in product(range(11), repeat=4):
    if n+a+b+z != 10:
        continue
    for lo, hi in combinations_with_replacement(range(11), 2):
        if hi <= a+z and 10-lo <= b+z:
            assert n+(hi-lo) <= z
            count += 1
print("overlap and forward oscillation", count)
# Single-leg flows can fit independently while simultaneous allocation
# would require twice the available capacity. Both moved legs allowed
# on the simultaneous-only half in the union test.
demand = Q(1, 2)
both, simultaneous = demand, demand
assert demand <= both and 2*demand > both and 2*demand <= both+simultaneous
print("two independent flows need not fit a joint single-leg flow")

# Does the inequality alone of R6 SINGULAR_CLOCK (1) imply R7's sum test?
u = [Q(".8"), Q(".2")]
v = [Q(".5"), Q(".5")]
c = [Q(".62"), Q(".29")]
for mask in range(4):
    def mass(x):
        return sum(t for i,t in enumerate(x) if mask >> i & 1)
    a, b = mass(u), mass(v)
    z = 1 if mask == 3 else mass(c)
    assert b >= a/25 and a <= (1+a-b)*z
assert sum(c) == Q(".91") < 1
print("scalar separation from R6 (1), sum", sum(c), "no history claimed")
