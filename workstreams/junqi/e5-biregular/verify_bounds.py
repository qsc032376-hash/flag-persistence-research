"""Exact checks of scalar estimates in README.md. Only Python 3 stdlib."""
from fractions import Fraction as Q

BENCHMARK = Q("0.0437272")  # lower bound, checked below


def profile(a, terms=48):
    """Lower and upper bounds via the positive series (BIPARTITE_OPTIMUM §5)."""
    r = a / (1 - a)
    z = Q(3, 4)
    moment = Q(7, 12)
    coeff = Q(1, 2)
    h = r * r / 2 + r / 6
    for j in range(1, terms + 1):
        moment = (j * moment - z ** j / 8) / (j + Q(3, 2))
        c = coeff * (z ** (j + 1) / (j + 1) + moment) / 16
        assert 0 < c <= z ** (j + 1) / (8 * (j + 1))
        h += c * r ** (2 * j + 3)
        coeff *= Q(2 * j - 1, 2 * j + 2)
    return h / (1 + r) ** 4, (h + z ** (terms + 2) / 2) / (1 + r) ** 4


def small():
    assert profile(Q("0.43258"))[0] > BENCHMARK
    assert profile(Q("0.41"))[1] < Q("0.043606")
    k = Q(1, 50)
    t, s = Q(11, 5), Q(13, 4)
    # Fractions of the same product slack used by both active sets.
    assert 2 / t + 4 * k < 1
    assert 2 / (t * (1 - 4 * k)) < 1
    assert 3 / s + 3 * k / (1 - s * k) < 1  # max at endpoints for p + q >= 1
    root = Q(1, 5)
    assert root ** 2 >= 2 * k
    c = (1 + 8 * k * k + t * root + t * k / (2 - 2 * (t + 1) * k - root)
         + s * s * k * (1 + s * k) / 2)
    assert c < Q(159, 100)
    assert Q("0.043606") + Q(159, 100) * k * k / 8 < BENCHMARK - k / 1000
    ab, total = Q("0.2419"), Q("0.5162")
    mu = ab ** 2 / total
    for fraction, inverse in [(Q(37, 40), 8000), (Q(49, 50), 1250), (Q(1), 1000)]:
        gain = ab * (mu * fraction ** 3 / 6
                     - k * (Q(159, 100) * total - ab * fraction ** 2 / 2))
        assert gain > Q(1, inverse)
        print(f"mean/cap >= {fraction}, small-cap gain per cap >= 1/{inverse}")
    print(f"integrated coefficient <= {c} < 159/100")


def middle():
    # For a in [1/4,1/2], second derivatives of a^2 b^2, a^3 b and a b^3
    # are bounded below by -1, 0 and -9/4 respectively.
    curvature = (1 + Q(9, 4)) / 2
    bound = Q("0.043710") + curvature * Q(1, 200) ** 2 / 8
    assert bound < BENCHMARK - Q("0.23") / 20000
    print(f"interpolated middle upper < {bound}")
    # Conservative bounds for the integer program.
    assert 4 * 650 * 12000 ** 2 * 10 ** 6 < 2 ** 63
    assert 1000 ** 4 + 10 ** 6 < 2 ** 63


def sparse():
    # Phase X §4 with a lower input threshold and rational right sums.
    h = Q(31, 160)
    assert (1 - Q(49, 50) * Q("0.23")) / 4 < h
    assert Q(3, 16) < h
    last = Q(1, 4)
    loss = (last - h) ** 2 / 2
    for i in range(1001, 1231):
        u = Q(i, 1000)
        x = (u ** 4 - u * u + 2 * u) / (2 * (1 + u * u) ** 2)
        cap = u / (1 + u * u) ** 2
        assert x > last
        loss += (x - last) * max(0, cap - h)
        last = x
    upper = Q(1, 48) + Q(355, 113 * 128) - loss
    assert upper < Q("0.043676") < BENCHMARK - Q(1, 20000)
    print("sparse upper < 0.043676")


if __name__ == "__main__":
    small()
    middle()
    sparse()
