#!/usr/bin/env python3
"""Certify the split curvature and the augmented-mass Taylor remainder."""
import argparse
import json
from dataclasses import dataclass
from fractions import Fraction as Q
from math import prod
from pathlib import Path

TERMS = 512
SCALE = 10**65
A = Q(3, 4)
OUTPUT = Path(__file__).with_name("curvature_certificate.json")


def ceil(x):
    return -((-x.numerator) // x.denominator)


def floor(x):
    return x.numerator // x.denominator


@dataclass(frozen=True)
class Box:
    lo: Q
    hi: Q

    def __post_init__(self):
        assert self.lo <= self.hi

    def __add__(self, other):
        other = box(other)
        return Box(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Box(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-box(other))

    def __rsub__(self, other):
        return box(other) + (-self)

    def __mul__(self, other):
        other = box(other)
        values = [x*y for x in (self.lo, self.hi) for y in (other.lo, other.hi)]
        return Box(min(values), max(values))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = box(other)
        assert other.lo > 0
        return self * Box(1 / other.hi, 1 / other.lo)

    def __pow__(self, n):
        assert self.lo >= 0 and n >= 0
        return Box(self.lo**n, self.hi**n)


def box(x):
    return x if isinstance(x, Box) else Box(Q(x), Q(x))


def decimal_integer(n, places):
    digits = str(abs(n)).zfill(places + 1)
    return ("-" if n < 0 else "") + digits[:-places] + "." + digits[-places:]


def outward(interval, places=13):
    factor = 10**places
    return [decimal_integer(floor(interval.lo * factor), places),
            decimal_integer(ceil(interval.hi * factor), places)]


def scaled_coefficients():
    values = {j: [] for j in (0, 1, 2, 3, 4, "loss3")}
    moment, binomial = Q(7, 12), Q(1, 2)
    for k in range(1, TERMS + 1):
        moment = (k * moment - A**k/8) / (k + Q(3, 2))
        c = binomial * (A**(k+1)/(k+1) + moment) / 16
        assert 0 < c <= A**(k+1)/(8*(k+1))
        degree = 2*k + 3
        for key in values:
            coefficient = c * (prod(range(2*k-1, 2*k+2)) if key == "loss3"
                               else prod(range(degree-key+1, degree+1)))
            values[key].append((floor(SCALE*coefficient), ceil(SCALE*coefficient)))
        binomial *= Q(2*k-1, 2*k+2)
    return values


COEFF = scaled_coefficients()
# Each of the retained derivative multipliers is <= (3(k+1))^4.
# Bound the first neglected summand and dominate its successors geometrically.
ratio = A * Q(TERMS+3, TERMS+2)**3
TAIL = Q(81, 8)*(TERMS+2)**3*A**(TERMS+2)/(1-ratio)
assert ratio < 1 and TAIL < Q(1, 10**53)


def correction(r, key):
    assert 0 <= r <= 1
    top, bottom = r.numerator**2, r.denominator**2
    lo = hi = 0
    for c_lo, c_hi in reversed(COEFF[key]):
        lo = lo*top//bottom + c_lo
        hi = -((-hi*top)//bottom) + c_hi
    exponent = 4 if key == "loss3" else 5-key
    initial = r**exponent / SCALE
    return Box(lo*initial, hi*initial+TAIL)


def h_jet(r, j):
    polynomial = (r/6 + r**2/2, Q(1, 6) + r, Q(1), Q(0), Q(0))
    return polynomial[j] + correction(r, j)


def split_jets(a):
    """F through F'''' on a closed box, by monotonicity of all H jets."""
    a = box(a)
    z = 1-a
    r = a/z
    h, h1, h2, h3, h4 = [Box(h_jet(r.lo, j).lo, h_jet(r.hi, j).hi)
                            for j in range(5)]
    return (z**4*h,
            z**2*h1 - 4*z**3*h,
            h2 - 6*z*h1 + 12*z**2*h,
            h3/(z**2) - 6*h2/z + 18*h1 - 24*z*h,
            h4/(z**4) - 4*h3/(z**3) + 12*h2/(z**2) - 24*h1/z + 24*h)


def critical_interval():
    def d(r):
        return (1+r)*h_jet(r, 1) - 4*h_jet(r, 0)
    lo, hi = Q(0), Q(1)
    assert d(lo).lo > 0 and d(hi).hi < 0
    for _ in range(140):
        mid = (lo+hi)/2
        sign = d(mid)
        if sign.lo > 0:
            lo = mid
        else:
            assert sign.hi < 0, "increase truncation or arithmetic precision"
            hi = mid
    return Box(lo/(1+lo), hi/(1+hi))


def cover(a_lo, a_hi, t_lo, t_hi):
    """Enclose G_ttt on an entire rectangle, t_hi=None means infinity."""
    r_max = a_hi/(1-a_hi+t_lo)
    r_min = Q(0) if t_hi is None else a_lo/(1-a_lo+t_hi)
    loss = Box(correction(r_min, "loss3").lo, correction(r_max, "loss3").hi)
    return Box(a_lo, a_hi) * (1-loss)


def results():
    a = critical_interval()
    peak, derivative, curvature, third, _ = split_jets(a)
    assert derivative.lo <= 0 <= derivative.hi
    balanced = split_jets(Q(1, 2))
    assert balanced[0].lo <= Q(1051, 24576) <= balanced[0].hi
    assert balanced[1].lo <= -Q(27, 1024) <= balanced[1].hi
    assert balanced[2].hi < -Q(1, 4)

    def quotient(endpoint):
        h = box(endpoint)-a
        distance = -h if h.hi < 0 else h
        return (peak-split_jets(endpoint)[0])/(distance**2)

    constants = {}
    def add_band(name, left, right):
        l, r = quotient(left), quotient(right)
        assert r.hi < l.lo
        d3 = Box(split_jets(left)[3].lo, split_jets(right)[3].hi)
        out = {"left_split": outward(box(left)), "right_split": outward(box(right)),
               "left_secant": outward(l), "sharp_quadratic_gap": outward(r),
               "F_third": outward(d3)}
        if box(left).lo >= Q(3, 8):
            d2 = Box(split_jets(left)[2].lo, split_jets(right)[2].hi)
            out.update(F_second=outward(d2), curvature_lower=outward(-box(d2.hi)),
                       split_cubic_remainder_abs_coefficient=outward(box(max(-d3.lo,d3.hi)/6)))
        constants[name] = out
        return r

    edit_margins = {}
    for name, endpoint in (("empty", Q(0)), ("balanced", Q(1, 2))):
        delta = a-endpoint if endpoint == 0 else endpoint-a
        margin = quotient(endpoint) + curvature/2*(1-delta)**2
        assert margin.lo > 0
        edit_margins[name] = outward(margin)

    global_gap = add_band("whole_smaller_side", Q(0), Q(1, 2))
    add_band("working_window", Q(432,1000), Q(433,1000))
    for h in (Q(1, 2000), Q(1, 1000), Q(1, 100), Q(1, 32)):
        add_band("symmetric_radius_" + str(h), a-h, a+h)
    assert global_gap.lo > Q(1,5)

    # Independent cross-check: G_ttt = 24F -18aF' + 6a^2F'' - a^3F''' at t=0.
    for x in (Q(0), Q(432,1000), Q(433,1000), Q(1,2)):
        f, f1, f2, f3, _ = split_jets(x)
        direct = 24*f - 18*x*f1 + 6*x**2*f2 - x**3*f3
        homogeneous = cover(x, x, Q(0), Q(0))
        assert max(direct.lo, homogeneous.lo) <= min(direct.hi, homogeneous.hi)

    r_max_loss = correction(Q(1), "loss3")
    assert r_max_loss.hi < 1
    working = cover(Q(432,1000), Q(433,1000), Q(0), Q(1,100))
    global_box = cover(Q(0), Q(1,2), Q(0), None)
    return {"terms": TERMS, "decimal_scale_exponent": 65, "bisections": 140,
            "uniform_series_tail_upper": "1e-53", "alpha_star": outward(a,32),
            "B_star": outward(peak,32), "K":outward(-curvature),
            "F_third_at_star":outward(third), "F_second_at_balanced":outward(balanced[2]),
            "split_bands":constants, "edit_endpoint_margins":edit_margins,
            "mass_augmentation":{"loss_at_ratio_one":outward(r_max_loss),
                                 "G_third_all_splits_t_nonnegative":outward(global_box),
                                 "G_third_working_split_t_from_0_to_1_over_100":outward(working),
                                 "working_cubic_remainder_coefficient":outward(working/6)}}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="write the deterministic certificate")
    args = parser.parse_args()
    computed = results()
    if args.write:
        OUTPUT.write_text(json.dumps(computed, indent=2) + "\n")
    else:
        if json.loads(OUTPUT.read_text()) != computed:
            raise SystemExit("Curvature certificate mismatch")
        print("Verified all split bands, augmented-mass rectangles and 512-term rational tails.")
