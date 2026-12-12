"""LXXV checks (UNCONDITIONAL_LOSS_ATTEMPT.md).
(1) Lemma A: phi(x,y)=a y+b x-x y-b(x^2+y^2)/2 >= 0 on [0,a]x[0,b], equality only at (0,0),
    for every a in the certified enclosure.  phi is a saddle (det Hessian = b^2-1 < 0), so the
    minimum is on the boundary; the four edge minima are checked in exact rationals.
(2) Lemma C: a y^2/2 >= d y^2/2 for d <= a (trivial) -- recorded.
(3) Random exact rational spot checks of (1) on interior points."""
import random
from fractions import Fraction as Fr

for a in (Fr("0.4325840424700965"), Fr("0.4325840424700966")):
    b = 1 - a
    assert b * b - 1 < 0
    phi = lambda x, y: a * y + b * x - x * y - b * (x * x + y * y) / 2
    # edges: x=0: a y - b y^2/2, concave, min at endpoints y=0 (0) or y=b
    # y=0: b x - b x^2/2, concave, endpoints; x=a and y=b: concave in the free variable, endpoints
    corners = [phi(0, 0), phi(a, 0), phi(0, b), phi(a, b)]
    assert corners[0] == 0 and min(corners[1:]) > 0
    rng = random.Random(1)
    for _ in range(20000):
        x = Fr(rng.randint(0, 10 ** 6), 10 ** 6) * a; y = Fr(rng.randint(0, 10 ** 6), 10 ** 6) * b
        assert phi(x, y) >= 0 and (phi(x, y) > 0 or (x == 0 and y == 0))
    print(f"# Lemma A: phi >= 0 on the box for a={float(a):.16f}; min nonzero corner {float(min(corners[1:])):.6f}")
print("# all LXXV checks pass")
