"""Outward integer enclosure of the sharp chronology correction I_f/2."""
from fractions import Fraction
from math import isqrt

# Inputs are the independently replayed PR #7 split enclosure in core units.
SCALE = 10**16
A_LO, A_HI = 4325840424700965, 4325840424700966
B_LO, B_HI = SCALE - A_HI, SCALE - A_LO
CELLS = 32768
PRECISION = 10**16


def priority_numerator(index):
    """Return phi(index / CELLS) in units CELLS**-2."""
    if 4 * index <= 3 * CELLS:
        return 3 * CELLS**2 // 16
    return index * (CELLS - index)


def enclosure():
    lower_sum = 0
    upper_sum = 0
    for index in range(CELLS):
        left = priority_numerator(index)
        right = priority_numerator(index + 1)
        # The normalized squared discriminant is b^2 - 4 a^2 phi.
        small = B_LO**2 * CELLS**2 - 4 * A_HI**2 * left
        large = B_HI**2 * CELLS**2 - 4 * A_LO**2 * right
        root_lo = isqrt(small) // CELLS
        root_hi = isqrt(large) // CELLS + 1

        # I_f/2 = (a/8) integral (b-sqrt(discriminant))^2/sqrt(discriminant).
        down_num = A_LO * max(0, B_LO - root_hi)**2 * PRECISION
        down_den = 8 * SCALE**2 * root_hi
        up_num = A_HI * (B_HI - root_lo)**2 * PRECISION
        up_den = 8 * SCALE**2 * root_lo
        lower_sum += down_num // down_den
        upper_sum += (up_num + up_den - 1) // up_den
    denominator = CELLS * PRECISION
    return Fraction(lower_sum, denominator), Fraction(upper_sum, denominator)


if __name__ == "__main__":
    lo, hi = enclosure()
    assert Fraction(21154, 10**7) < lo <= hi < Fraction(21156, 10**7)
    print(f"radial cells: {CELLS}")
    print(f"lower {lo}\nupper {hi}")
    print("0.0021154 < I_f/2 < 0.0021156")
