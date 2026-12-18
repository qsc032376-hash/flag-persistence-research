#!/usr/bin/env python3
"""Replay the scalar implications in the effective signed and whole-graph bounds.

Every computed value is a finite sum of rational coefficients times integer
powers of ten. The sign test avoids materializing a million-digit denominator.
The separate curvature certificate supplies the enclosures for the split.
"""
import argparse
import json
from fractions import Fraction as Q
from math import lcm
from pathlib import Path


class Amount:
    def __init__(self, terms):
        self.terms = {n: Q(v) for n, v in terms.items() if v}

    @staticmethod
    def of(value):
        if isinstance(value, Amount):
            return value
        return Amount({0: Q(value)})

    def __add__(self, other):
        result = self.terms.copy()
        for n, value in self.of(other).terms.items():
            result[n] = result.get(n, 0) + value
        return Amount(result)

    __radd__ = __add__

    def __neg__(self):
        return Amount({n: -v for n, v in self.terms.items()})

    def __sub__(self, other):
        return self + (-self.of(other))

    def __rsub__(self, other):
        return self.of(other) - self

    def __mul__(self, other):
        result = {}
        for i, x in self.terms.items():
            for j, y in self.of(other).terms.items():
                result[i + j] = result.get(i + j, 0) + x * y
        return Amount(result)

    __rmul__ = __mul__

    def __pow__(self, exponent):
        if exponent < 0:
            raise ValueError("use division by a nonzero monomial")
        result = self.of(1)
        for _ in range(exponent):
            result = result * self
        return result

    def __truediv__(self, other):
        terms = self.of(other).terms
        if len(terms) != 1:
            raise ValueError("divisor must be a nonzero monomial")
        (n, coefficient), = terms.items()
        return self * Amount({-n: 1 / coefficient})

    def sign(self):
        if not self.terms:
            return 0
        denominator = lcm(*(v.denominator for v in self.terms.values()))
        integers = {n: int(v * denominator) for n, v in self.terms.items()}
        # At place n, scaled to the next occupied place m, the entire tail
        # has absolute value at most sum |c_i|. A larger leading integer
        # decides the sign exactly. Otherwise the power formed is small.
        bound_digits = len(str(sum(abs(c) for c in integers.values())))
        leading = 0
        previous = max(integers)
        for n in sorted(integers, reverse=True):
            gap = previous - n
            if leading and gap >= bound_digits:
                return 1 if leading > 0 else -1
            leading = leading * (10**gap if leading else 0) + integers[n]
            previous = n
        return (leading > 0) - (leading < 0)

    def record(self):
        return [[str(q), n] for n, q in sorted(self.terms.items(), reverse=True)]


def ten(exponent):
    return Amount({exponent: 1})


def ledger():
    rows = []

    def check(name, lhs, rhs, relation="<"):
        lhs, rhs = Amount.of(lhs), Amount.of(rhs)
        sign = (lhs - rhs).sign()
        if not {"<": sign < 0, "<=": sign <= 0, "=": sign == 0}[relation]:
            raise ArithmeticError(f"{name}: {lhs.record()} {relation} {rhs.record()}")
        rows.append(dict(check=name, lhs=lhs.record(), relation=relation, rhs=rhs.record()))

    # Signed cross-place cancellation is part of exact comparison.
    check("decimal cancellation", 123 * ten(-2) - 23 * ten(-2), 1, "=")
    check("sign at a remote place", 1 - ten(-1000000), 1)

    tau, box, radius = ten(-54), ten(-500000), ten(-1000000)
    H, projection, path_shift = ten(-480000), ten(-20000), 4 * ten(-80000)
    p, delta, w, gap, M = ten(-80), ten(-500), ten(-150), ten(-3000), 10**15
    rho = tau / 2
    square_root_delta, square_root_box = ten(-250), ten(-250000)
    check("root projection exponent", projection**24, H, "=")
    check("path displacement exponent", (path_shift / 4)**6, H, "=")
    check("root-clock error square root", square_root_delta**2, delta, "=")
    check("ordinary missing square root", square_root_box**2, box, "=")

    directory = Path(__file__).resolve().parent
    curvature = json.loads((directory / "curvature_certificate.json").read_text())
    alpha_lo, alpha_hi = map(Q, curvature["alpha_star"])
    K_lo = Q(curvature["K"][0])
    Amin, Amax, Bmax = Q(".432"), Q(".433"), Q(".568")
    A = Q(".469796085885") / 2
    B = Q(".5") - Q("1e-15")
    C = 1 + Q("1e-15")
    c = A * B / (B + A * C**2)

    # EFFECTIVE_EDIT (1)-(4). A cut of error at most 2s is enough.
    cut = 2 * radius
    r = cut / tau
    switched = Q(5, 2) * cut
    h = r + switched
    t = Q(16, 15) * r
    check("initial absorption domain", 32 * radius, tau**2)
    check("marked mass cap", 2 * cut / tau, tau / 8)
    check("ordinary side after marking", Q(2, 5) + 2 * cut / tau, alpha_lo)
    check("double qualification rectangle", cut, (Q(2, 5) - tau)**2)
    check("ordinary missing-degree cap after renormalization",
          tau + 2 * cut / tau, 2 * tau * (1 - r))
    check("core missing-degree cap admits first orientation", 2 * tau, ten(-52))
    check("core missing-degree cap admits other orientation", 2 * tau, Q(1, 8))
    check("ordinary raw missing area", cut + switched, 4 * cut * (1 - r)**2)
    check("renormalized root mass", t, box)
    check("crude edit root mass scale", t, tau / 15)
    check("ordinary missing area", 4 * cut, box)
    check("renormalized aspect displacement", h + r, box)
    check("augmented smaller-side displacement", h, box)
    check("working split lower endpoint", Amin + 2 * box, alpha_lo)
    check("working split upper endpoint", alpha_hi + 2 * box, Amax)
    check("contender's rough edit coefficient on D", 1 + t / Amin, Q(5, 2))
    check("contender's rough edit coefficient on tm",
          1 + Bmax / Amin + t / (2 * tau), Q(5, 2))

    # V >= G-8N^2, in the larger box t,D,|a-alpha| <= box.
    n = (1 + Amax) * box
    ordinary_deficit = box / 2 + 3 * box**2 / 4 + box**3 / 3 + 3 * box**4 / 32 + 8 * n**2
    check("contender ordinary deficit", ordinary_deficit, 2 * box)
    check("projection parameter covers R+D", 3 * box, H)
    check("ordinary corridor inversion cap", 2 * box + square_root_box, ten(-8))
    check("ordinary clock length allowance", 3 * (Amax**2 + Bmax**2) / 2, 1)
    check("late fill debit, after squaring positive sides",
          (Q(".20") + box)**2, Amin**2 * (Q(".49")**2 - 2 * Bmax * ten(-52)))
    check("positive-row coefficient bound", Amax * Q(".08")**2, Q(".41"))
    check("signed one-root receipt deficit domain", 2 * box, ten(-499999))
    check("split slope tolerance", 2 * box, gap)
    check("root is good enough for the ideal lemma", gap + 200 * projection + 2 * box, 3 * gap)
    check("ideal tolerance is below the cubic deficiency loss", 3 * gap, ten(-9) * rho**3)
    check("projected deficiency margin", 20 * projection, rho)
    check("larger-side original degree error", 300 * gap + 20 * projection, delta)
    check("cube-root B-CDF tolerance by cubing", 3 * 10**7 * gap / rho, (delta / 2)**3)
    check("remaining B-CDF tolerance", 20 * projection + path_shift, delta / 2)
    check("positive-radius transfer at cut w", path_shift, w / 4)
    check("A deficiency at cut w", 6 * 10**5 * gap / w + 20 * projection, delta)
    check("good mass can be tested at cut w", delta, w / 2)
    check("good-mass denominator in D<=Mt", 8 * (M + 1)**2 + 2, 10**32)
    check("bad fraction in D<=Mt", (2 * box + 200 * projection + 10**32 * box) / gap, w)
    check("early A radius at the common cut", 2 * 10**6 * box, w)
    check("small-D chronology bound at that cut", 3 * w + 2 * w + 2 * box / w + w**2 / 2, 8 * w)
    check("bad-star deficit dominates possible mixed loss", box, gap)

    # EFFECTIVE_ONE_ROOT_RECEIPT. Verify the event and terminal-region
    # constants at the extremal side/cap values appearing in that proof.
    receipt_box = ten(-499999)
    check("receipt projected error at its larger deficit input", 2 * receipt_box, H)
    check("positive early row fee as fraction of negative inversion", 5 * 10**5 * ten(-52), 1)
    check("small opposite-contact branch is early", 2 * delta, Q(".49"))
    check("lower-contact branch denominator", 1, 2 * (1 - rho))
    check("early inversion displacement within deficiency slack", 10**6 * receipt_box, rho)
    check("negative radial term pays d_A at early cuts",
          Amax - tau, (1 - rho) * (Amax - rho))
    check("small-C_A event charge via retained negative mass", delta, Q(".1") * p * Amin)
    check("small-C_A branch has both residuals above .4", Q(".4"), Amin - Q(".005"))
    check("small-C_A branch lower B residual", Q(".4"), 1 - Amax - w)
    check("root original costs on early A increments", (10**6)**2 * receipt_box / 2, 1)
    check("ordinary fill cost for l_B", 2 / Amin, 5)
    check("ordinary fill cost for l_A", 2 * (1 + 1 / Q(".49")), 7)
    check("combined early mixed fee on D", Q("4.3") * Amax, 5)
    check("combined early and original costs in delta D", Q("7.6") + 1, 10)

    small_u, terminal_ratio, beta = Q(".001"), Q("1.1"), Q(".52")
    check("root support control away from terminal", 2 * delta / p, small_u / 2)
    check("root support control on favorable terminal region", Q(".09"), 1 - 1 / terminal_ratio)
    check("small A residual excludes early corridor", Q(".005"), Amin - small_u)
    check("residual ratio bound away from terminal", Bmax / small_u, 568, "=")
    check("lower charge on a true inactive-side trim", 2 / (Q(".09") * Q(".01")), 2500)
    check("two radial Cauchy errors", 2 * (568 + 1) * 50, 10**6)
    check("radius shift in terminal regime", path_shift, Q(".0001"))
    check("opposite terminal residual from both radius shifts",
          2 * (small_u + path_shift) + path_shift, Q(".01"))
    check("terminal opposing ranks are past .52", beta, 1 - Amax - Q(".01"))
    priority_gap = beta - terminal_ratio * Amax
    check("wrong-priority band height", Q(".021"), priority_gap / 2)
    check("wrong-priority band width at an A increment", Q(".04"), priority_gap / (2 * beta))
    check("wrong-priority band width at a B increment", Q(".05"), priority_gap / (2 * Amax))
    check("terminal lower-rank interval remains in A",
          terminal_ratio + (beta - terminal_ratio * Amin) / (2 * Amin), 2)
    check("terminal interval is shorter than the side", 2 * Q(".01"), Amin)
    check("two terminal priority-rectangle costs",
          (1 / Q(".04") + 1 / Q(".05")) / Q(".021"), 3000)
    check("terminal radius-ratio multiplier", terminal_ratio * 3000, 3300, "=")
    check("total linear receipt error times tau",
          (Q("8.3") * tau + 7) * 250 + 6603 * tau, 10**7)

    k = 10**6 * square_root_delta
    growth = 10**7 * box / tau
    check("square coefficient k", k, 1)
    check("square denominator remains positive", growth, Q(1, 2))
    raw = (4 * (k + growth) + box / 3 + 3 * box**2 / 32) / tau**2
    check("relative square and higher-order budget", raw, ten(-120))
    check("relative mixed budget", (5 * p + 10 * delta) / tau, ten(-25))
    check("relative small-D two-root budget", 8 * w / tau**2 + ten(-120), ten(-40))
    check("relative large-D two-root budget", Q(3, 4 * M**2), ten(-30))
    check("D squared allowance fits total loss", ten(-30), Q(1, 2) - B)
    check("cross allowance fits total loss", ten(-25), 2 * (Q(1, 2) - B))
    check("tm squared allowance fits total loss", ten(-40), Q(1, 2) - B)

    # Whole graph. Mean d_B <= delta + b*w in the moderate case.
    check("moderate-D comparison-cut excess relative to N",
          (delta + Bmax * w + box / 2) / tau, C - 1)
    check("large-D comparison-cut excess relative to N",
          Bmax / M + box / (2 * tau), C - 1)
    check("local split coefficient from Taylor's cubic",
          A + Q(".254") * 2 * box, K_lo / 2)
    h0 = ten(-13)
    check("actual shift is in curvature neighborhood", h, h0)
    check("curvature neighborhood lower endpoint", Amin + h0, alpha_lo)
    check("curvature neighborhood upper endpoint", alpha_hi + h0, Amax)
    third = max(abs(Q(v)) for v in curvature["split_bands"]["working_window"]["F_third"])
    check("whole interval third-derivative bound", third, 2)
    check("whole interval Taylor cubic bound", third, 6 * Q(".254"))
    check("local split coefficient via mean value theorem", 2 * A, K_lo - 2 * h0)
    check("large-D edit cost against D", (Bmax + box / 2) / M, C - 1)
    check("stated rounded coefficient", Q(".1598167563"), c)
    check("coefficient is smaller than split penalty", c, A)
    check("reciprocal finite vertex threshold", 2 * ten(1000000) * radius / 2, 1, "=")
    check("finite distance including target rounding", radius / 2 + radius / 2, radius, "=")
    check("finite repeated-label and rounding allowance", 2 + c, 3)
    check("sharpened contender gate", Q(25, 4) * A * c / (A - c), 8)
    check("weighted two-square identity", (B + A * C**2) * c, A * B, "=")
    # Optimize the common two-regime switch at the same chronological tolerances.
    def markov_fraction(scale):
        return (2 * box + 200 * projection + (8 * (scale + 1)**2 + 2) * box) / gap

    optimized_scale = ten(96)
    moderate_edit = (delta + Bmax * w + box / 2) / tau
    large_edit_numerator = Bmax + box / 2
    check("optimized transition passes Markov test", markov_fraction(optimized_scale), w)
    # These two extreme powers bracket the last decade still permitted by
    # this Markov test. They are not used as transition scales in the theorem.
    check("largest admissible Markov decade", markov_fraction(ten(248424)), w)
    check("next Markov decade exceeds allowance", w, markov_fraction(ten(248425)))
    check("edit transition at exponent 96", large_edit_numerator / optimized_scale, moderate_edit)
    check("edit transition fails at exponent 95", moderate_edit, large_edit_numerator / ten(95))
    check("optimized edit excess", moderate_edit, ten(-96))
    check("large-ratio direct budget is below moderate", Amount.of(Q(3, 4)) / optimized_scale**2,
          8 * w / tau**2)

    B1 = Q(1, 2) - 3 * Q("1e-26")
    C1 = 1 + Q("1e-96")
    c1 = A * B1 / (B1 + A * C1**2)
    # D*tm/N^2 <= 1/4 and the two pure terms each are <= N^2.
    check("combined relative quadratic budget",
          ten(-30) + ten(-25) / 4 + ten(-40), Q(1, 2) - B1)
    check("optimized D^2 fits retained separate budget",
          Amount.of(Q(3, 4)) / optimized_scale**2, ten(-30))
    check("optimized edit constant", C1 - 1, ten(-96), "=")
    check("optimized harmonic coefficient", (B1 + A * C1**2) * c1, A * B1, "=")
    check("optimized coefficient strictly improves original", c, c1)
    check("optimized coefficient is below split penalty", c1, A)
    check("optimized contender gate", Q(25, 4) * A * c1 / (A - c1), 8)
    check("finite allowance for optimized coefficient", 2 + c1, 3)

    places = 40
    unit = 10**places
    lower = c1.numerator * unit // c1.denominator
    def fixed(x):
        integer, fractional = divmod(x, unit)
        return f"{integer}.{fractional:0{places}d}"

    low_c1, high_c1 = fixed(lower), fixed(lower + 1)
    check("lower decimal endpoint for optimized coefficient", Q(low_c1), c1)
    check("upper decimal endpoint for optimized coefficient", c1, Q(high_c1))
    return {
        "format": "Endpoints are sums of [rational coefficient, integer power of ten].",
        "scope": "Scalar implications of the signed attachment and whole-graph theorems.",
        "curvature_input": "curvature_certificate.json",
        "coefficient": {"A": str(A), "B": str(B), "C_edit": str(C), "c": str(c)},
        "optimized": {"B1": str(B1), "C1": str(C1), "c1": str(c1),
                      "c1_enclosure": [low_c1, high_c1],
                      "contender_gate": str(Q(25, 4) * A * c1 / (A - c1)),
                      "last_permitted_Markov_decade": 248424},
        "checks": rows,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate the JSON ledger")
    args = parser.parse_args()
    path = Path(__file__).resolve().with_name("effective_radius_certificate.json")
    result = ledger()
    if args.write:
        path.write_text(json.dumps(result, indent=2) + "\n")
    elif json.loads(path.read_text()) != result:
        raise SystemExit("archived effective_radius_certificate.json differs from replay")
    print(f"{len(result['checks'])} exact scalar comparisons reproduced")
    print(f"c={result['coefficient']['c']}")
    print("c1 lies strictly between " + " and ".join(result["optimized"]["c1_enclosure"]))


if __name__ == "__main__":
    main()
