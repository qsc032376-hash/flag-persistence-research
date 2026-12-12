"""Check rational estimates and replay the contact postponement at all small cuts."""

from fractions import Fraction as Q
from itertools import combinations, product


def check_coefficients():
    amin, amax = Q(".432"), Q(".433")
    bmin, bmax = 1-amax, 1-amin
    beta = 3*amin/16
    eta = min(amin/(2*bmax), beta/(4*bmax))
    floor_gap = (3*bmin**2/16 - 3*amax**2/16)/bmax
    assert eta > Q(".035") and beta > Q(".08") and floor_gap > Q(".04")
    assert (amax**2+bmax**2)/2 < Q(".26")
    assert 2*max(2/eta, 8*bmax/beta+2*bmax/(eta*beta)) < 1000
    assert Q(".26") * 2000 < 24**2
    assert 50 < 4**3 and 64*50 < 10**4
    assert 1+24+2*4*Q(".26") < 50
    assert 4*Q(".26")*(24+2*4*Q(".26")) < 12**2

    # Uniform envelope by e^(1/24), for 0 < e < 1, using sqrt(10) < 4.
    k, s, h, mesh = Q(1, 30), Q(2, 30), 4, 4
    dropped = 12+6*k
    assert 3*s+2*k+3*h+mesh+2*dropped+4*k+12 < 1000
    assert s+dropped < 1000 and 3**2 > 2*s


def check_small_grids():
    # Two ordered activation ranks on each side. There are five possible
    # contact birth cuts, and a grid may contain any subset of intermediate cuts.
    cuts = range(5)
    count = 0
    for side_a in combinations(range(1, 5), 2):
        side_b = tuple(x for x in range(1, 5) if x not in side_a)
        activation = side_a + side_b
        for grid_mask in range(8):
            grid = (0, *(i for i in range(1, 4) if grid_mask & (1 << (i-1))), 4)
            mesh = max(v-u for u, v in zip(grid, grid[1:]))
            for births in product(cuts, repeat=4):
                postponed = set()
                for cut in grid:
                    advances = [
                        {i for i in side if births[i] <= cut < activation[i]}
                        for side in ((0, 1), (2, 3))
                    ]
                    postponed.update(min(advances, key=len))
                repaired = [
                    4 if i in postponed else next(g for g in grid if g >= births[i])
                    for i in range(4)
                ]
                for i in range(4):
                    assert repaired[i] >= births[i]
                    if i not in postponed:
                        assert repaired[i]-births[i] <= mesh
                for cut in cuts:
                    present_inactive = [
                        any(repaired[i] <= cut < activation[i] for i in side)
                        for side in ((0, 1), (2, 3))
                    ]
                    assert not all(present_inactive)
                count += 1
    return count


if __name__ == "__main__":
    check_coefficients()
    print("Rational activity, inversion, and projection constants verified.")
    print(f"Exact rank-grid repairs checked: {check_small_grids()}.")
