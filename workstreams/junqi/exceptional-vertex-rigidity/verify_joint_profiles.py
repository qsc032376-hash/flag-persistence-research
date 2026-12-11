"""Exact finite checks of the rearrangement and overlap identities in (J)."""

from fractions import Fraction as Q
from itertools import permutations, product


def primitive(rank, cutoff):
    """Integral of min(r,cutoff)^2/2 from 0 to rank."""
    stop = min(rank, cutoff)
    return stop**3 / 6 + (rank - stop) * cutoff**2 / 2


def check_columns(name, rows, weights):
    # The grid tests a rearrangement identity, which holds for any cutoff.
    width, cutoff = Q(1, 12), Q(23, 48)
    count = len(rows[0])
    assert sum(weights) == 1 and all(len(row) == count for row in rows)
    deficits = [sum(w * row[i] for w, row in zip(weights, rows)) for i in range(count)]
    costs = [primitive((i + 1) * width, cutoff) - primitive(i * width, cutoff)
             for i in range(count)]
    schedules = sorted(set(permutations(deficits)))
    best = min(sum(w * c for w, c in zip(order, costs)) for order in schedules)
    layer_cake = Q(0)
    previous = Q(0)
    for level in sorted(set(deficits)):
        mass = width * sum(w >= level for w in deficits)
        layer_cake += (level - previous) * primitive(mass, cutoff)
        previous = level
    decreasing = sum(w * c for w, c in zip(sorted(deficits, reverse=True), costs))
    assert layer_cake == decreasing == best
    print(f"{name}: {len(schedules)} distinct orders, minimum {best}")


def main():
    weights = [Q(1, 4), Q(1, 3), Q(5, 12)]
    check_columns("binary", [[1, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0, 0],
                              [0, 1, 0, 0, 0, 0, 0]], weights)
    check_columns("fractional", [[1, 0, Q(1, 4), 0, 0, 0, 0],
                                  [0, Q(1, 2), 0, Q(1, 4), 0, Q(1, 3), 0],
                                  [0, 0, 0, 0, Q(1, 5), 0, Q(1, 5)]], weights)
    checked = 0
    for a_only, b_only, shared in product(range(12), repeat=3):
        a, b = a_only + shared, b_only + shared
        union = a_only + b_only + shared
        assert union**3 + shared**3 - a**3 - b**3 == 3 * (a + b) * a_only * b_only
        checked += 1
    m = Q(1, 20)
    disjoint, coinciding = primitive(2 * m, Q(47, 100)) / 2, primitive(m, Q(47, 100))
    assert disjoint == Q(1, 12000) and coinciding == Q(1, 48000)
    print(f"{checked} overlap identities; disjoint {disjoint}, coinciding {coinciding}")

    # Two disjoint original neighborhoods of degree d force one last rank >= 2d.
    lower_a, upper_a = Q(432, 1000), Q(433, 1000)
    c, k, d = Q(47, 100), Q(49, 100), Q(1, 20)
    rank = 2 * d
    at_rank = (lower_a**2 * rank - upper_a * rank**2 / 2
               - (rank**3 - (rank - d)**3) / 6)
    at_c = lower_a**2 * c - upper_a * c**2 / 2 - c**3 / 6
    late = k * c**2 / 2 - c**3 / 3
    one_root = upper_a**2 * d - lower_a * d**2 / 2 - d**3 / 6
    extra = (min(at_rank, at_c, late) - one_root) / 2
    assert extra == Q(150759, 40000000)
    print(f"disjoint degree-1/20 original neighborhoods: extra loss >= {extra}")


if __name__ == "__main__":
    main()
