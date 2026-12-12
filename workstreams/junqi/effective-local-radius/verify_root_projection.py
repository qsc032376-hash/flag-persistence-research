"""Exact arithmetic and exhaustive finite tests for the single-star repair.

The proof handles arbitrary measurable stars. This program checks its constants
and the finite-interval invariant with simultaneous arrivals and activations.
"""

from fractions import Fraction as Q
from itertools import product


def check_constants():
    a_low, a_high = Q('.432'), Q('.433')
    b_low, b_high = 1 - a_high, 1 - a_low
    priority_slope = 3 * (b_low**2 - a_high**2) / (16 * b_high)
    assert priority_slope > Q('.04')
    assert a_high * 4 / priority_slope < 7**2
    assert 2 * b_high * 7 < 4**3
    assert 3 * a_low**2 / (16 * b_high) > Q('.06')
    assert 3 * a_high**2 / (16 * Q('.49')) < Q('.08')
    assert a_high / Q('.06') < 10
    assert Q('.08') / (a_low / 4) < 2
    assert b_high / (3 * a_low / 4) < 10
    assert a_high / Q('.49') < 2
    # When replacing the two weights v,u with v_*,u_*, the coefficients
    # multiplied by K include g_A, g_B, u_* and v_*, each at most one.
    assert 2 * 7 + 4 * 4 <= 40
    assert 32 * 40 < 7**4
    assert 10 * 14 + 11 * 4 <= 184
    assert 184 * 16 < 15**4  # its fourth root is < 15/4
    assert Q('1.42')**2 > 2
    assert Q('1.42') * (Q(15, 4) + 1) < 7
    assert 7 + 4 + Q('1.42') < 13
    assert (4 * 7 + 1) * Q(1, 4) + 2 * 4 + 4 + 2 < 43
    assert 43 + 1 + 2 * 7 + 1 + 1 + 13 < 200


def repaired(birth, activation, banned):
    if birth >= activation:
        return birth
    new_birth = birth
    for start in banned:
        stop = start + 1
        if max(birth, start) < min(activation, stop):
            new_birth = max(new_birth, min(activation, stop))
    return new_birth


def check_finite_repair():
    cuts = tuple(Q(j, 2) for j in range(7))
    tests = 0
    intervals = tuple(product(range(4), repeat=2))
    for star in product(intervals, repeat=3):
        for flags in product((False, True), repeat=3):
            banned = [i for i, flag in enumerate(flags) if flag]
            born = tuple(repaired(b, v, banned) for b, v in star)
            budget = max((sum(b <= i < v for b, v in star) for i in banned),
                         default=0)
            for s in cuts:
                blocked = any(i <= s < i + 1 for i in banned)
                if blocked:
                    assert all(not (r <= s < v) for (_, v), r in zip(star, born))
                delayed = sum(b <= s < r for (b, _), r in zip(star, born))
                assert delayed <= budget
            tests += 1
    return tests


if __name__ == '__main__':
    check_constants()
    n = check_finite_repair()
    print('Root projection constants verified using exact rational arithmetic.')
    print(f'{n} labelled star/forbidden-grid patterns preserve the delay bound.')
