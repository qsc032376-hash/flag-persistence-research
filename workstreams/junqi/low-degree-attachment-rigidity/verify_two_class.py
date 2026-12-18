"""Rational enclosure of the two-class asymptotic constants."""

from fractions import Fraction as F
from math import isqrt


def require(test):
    if not test:
        raise ArithmeticError("rational certificate failed")


def sqrt_bounds(value, scale):
    root = isqrt(value.numerator * scale**2 // value.denominator)
    low, high = F(root, scale), F(root+1, scale)
    require(low*low <= value < high*high)
    return low, high


def display(lo, hi, places):
    scale = 10**places
    return (F((lo*scale).__floor__(), scale), F((hi*scale).__ceil__(), scale))


def main():
    # Independently certified in ../certify_constant.py.
    al, ah = map(F, (".4325840424700965", ".4325840424700966"))
    bl, bh = 1-ah, 1-al
    low_disc, high_disc = bl**2-3*ah**2/4, bh**2-3*al**2/4
    sl, _ = sqrt_bounds(low_disc, 10**25)
    _, sh = sqrt_bounds(high_disc, 10**25)
    yl, yh = (bl+sl)/2, (bh+sh)/2
    # Entire initial fast interval and the initial slow plateau that follows.
    require(3*bh/4 < yl < yh < bl)
    require(1-yl/bh < F(3, 4))
    kl = yl**2/2-yh**3/(3*bl)+al**2*(1-yh/bl)**3/6
    kh = yh**2/2-yl**3/(3*bh)+ah**2*(1-yl/bh)**3/6
    for label, lo, hi in (("a^2/2", al**2/2, ah**2/2), ("y0", yl, yh),
                          ("band factor", kl, kh), ("band factor / a^2", kl/ah**2, kh/al**2)):
        left, right = display(lo, hi, 14)
        require(right-left <= F(2, 10**14))
        print(f"{label}: [{left}, {right}]")
    require(F(".05143316925710") < kl < kh < F(".05143316925711"))
    print("positive band constant and initial-plateau crossing certified")


if __name__ == "__main__":
    main()
