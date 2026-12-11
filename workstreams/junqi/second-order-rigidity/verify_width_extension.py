"""Directed rational replays for the arbitrary-width interleaving bounds."""
from fractions import Fraction as F
from itertools import combinations
from math import isqrt
import json

SCALE = 10**16


def sqrt_lo(value):
    return F(isqrt(value.numerator * SCALE**2 // value.denominator), SCALE)


def check_trim(n):
    """All internal graphs and all row contact masks on one unit-weight side."""
    edges = list(combinations(range(n), 2))
    checks = 0
    for mask in range(1 << len(edges)):
        nbrs = [0] * n
        for bit, (x, y) in enumerate(edges):
            if mask >> bit & 1:
                nbrs[x] |= 1 << y
                nbrs[y] |= 1 << x
        present = [v for v in range(n) if nbrs[v]]
        present.sort(key=lambda v: (nbrs[v].bit_count(), v))
        radius_squared = F(2 * mask.bit_count())
        radius = sqrt_lo(radius_squared)
        high_radius = radius if radius**2 == radius_squared else radius + F(1, SCALE)
        low_slack = len(present) - high_radius
        assert low_slack >= 0
        # Returning only the lower endpoint of slack makes the computed
        # outside mass an upper bound even for irrational true slack.
        outside = {v: 1 - min(1, max(0, low_slack - i)) for i, v in enumerate(present)}
        for hole_mask in range(1 << n):
            missing = hole_mask.bit_count()
            contribution = sum(w for v, w in outside.items()
                               if not hole_mask >> v & 1 and not nbrs[v] & ~hole_mask)
            assert contribution**2 <= 9 * missing * low_slack
            checks += 1
    return checks


def certificates():
    amin, amax = F("0.4325"), F("0.433")
    bmax, bmin = 1 - amin, 1 - amax
    rate = F(".02") * (F(".47") * (bmin - F(".47")) - 3 * amax**2 / 16)
    assert rate > 0
    outcomes = []
    for upper, exponent in [(".125", 15), (".25", 16), (".4", 21), (".431", 29)]:
        # Conditions become weaker for smaller actual s or e.
        s, e = F(upper), F(1, 10**exponent)
        d = amin - s
        k = 8 * amax / d
        mu = d / 16
        eta = min(F(".001"), amin * mu / (16 * bmax))
        gamma_end = eta * mu**2 * 11 * amin / 64
        zeta = d / (4 * amax)
        mid = e / (zeta * (bmin - F(".45")))
        bound = min(rate * d / 16, gamma_end)
        # Since mu_actual <= a/16 and eta_actual <= a mu_actual/(16b),
        # the terminal priority gap is at least 11 a mu_actual/32.
        assert gamma_end > 0 and bound > 0
        assert e <= eta / 100 and k * e < F(".45")
        assert mid <= min(F(".02"), d / 8) and (5 * s / d + 1) * k * e <= d / 4
        remainder = bound - amax * e - s * e**3 / 2
        assert remainder > 0 and 2 * amax**2 * bmax * e <= remainder**2
        outcomes.append({"s_at_most": str(s), "e_at_most": f"1/10^{exponent}"})
    return outcomes


if __name__ == "__main__":
    print(json.dumps({"trim_states": {n: check_trim(n) for n in range(2, 6)},
                      "uniform_conditions_9": certificates()}, indent=2))
