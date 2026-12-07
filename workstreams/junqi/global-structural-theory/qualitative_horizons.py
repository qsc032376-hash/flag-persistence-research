"""Exact lower Riemann sums for the three regular-prefix horizon estimates."""
from fractions import Fraction
from math import isqrt

SCALE = 100_000
DEGREE_STEP = 10
LIVE_STEP = 25


def maximum_upper(start, stop, pentagon):
    """Degree and cut parameters use SCALE units; all rounding is outward."""
    r = SCALE
    worst = Fraction(0)
    worst_cell = None
    for lo in range(start, stop, DEGREE_STEP):
        hi = min(stop, lo + DEGREE_STEP)
        cut = 4 * r - 8 * lo if pentagon else r
        total = 0
        for x in range(0, r, LIVE_STEP):
            support = min(r, max(isqrt(2 * lo * x), x,
                                 isqrt(4 * lo * x * x // (2 * cut - r + x))))
            weight = 2 * lo - (x + LIVE_STEP)
            support_endpoint = support if weight >= 0 else r
            first = (2 * (r - hi) * x + r * max(x - cut, 0)
                     + weight * support_endpoint)
            second = r * (2 * x - cut)
            total += max(0, first, second)
        upper = (Fraction(hi, 4 * r) - Fraction(hi * hi, 8 * r**2)
                 - Fraction(lo * LIVE_STEP * total, 8 * r**4))
        if upper > worst:
            worst, worst_cell = upper, (lo, hi)
    return worst, worst_cell


def density_cap():
    """Replay the Phase X lower sum for the loss from imposing h <= .1945."""
    h = Fraction(389, 2000)
    previous = Fraction(1, 4)
    loss = (previous - h)**2 / 2
    for numerator in range(1001, 1231):
        u = Fraction(numerator, 1000)
        time = (u**4 - u**2 + 2*u) / (2 * (1 + u*u)**2)
        live = u / (1 + u*u)**2
        assert previous < time
        loss += (time - previous) * max(0, live - h)
        previous = time
    upper = Fraction(1, 48) + Fraction(355, 113 * 128) - loss
    assert upper < Fraction(43722194, 10**9)
    print("static-density exclusion replay: upper < 43722194/1000000000")


if __name__ == "__main__":
    for region in [(16_000, 38_800, False), (38_800, 40_000, True)]:
        upper, cell = maximum_upper(*region)
        print(f"{region} worst degree cell {cell}/{SCALE}, upper {upper}", flush=True)
        assert upper < Fraction(43703, 1_000_000)
    density_cap()
