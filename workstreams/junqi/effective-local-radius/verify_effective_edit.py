"""Replay the rational implications and small finite checks in EFFECTIVE_EDIT.md."""

from fractions import Fraction as Q
from itertools import combinations, permutations, product


def rational_margins():
    tau = Q(1, 10**54)
    s0 = tau**2 / 16
    r = s0 / tau
    w = 5 * s0 / 2
    u = 1 - r
    t = r / u
    d = 4 * s0
    h = r + w
    alo, ahi = Q(".432"), Q(".433")
    blo, bhi = 1 - ahi, 1 - alo
    alpha_lo, alpha_hi = Q(".4325840424700965"), Q(".4325840424700966")
    assert min(alpha_lo, 1 - alpha_hi) - 2 * s0 / tau > Q(2, 5)
    assert (Q(2, 5) - tau) ** 2 > s0
    assert (s0 + w) / u**2 <= d
    assert t <= tau / 15
    assert alpha_lo - h - r >= alo and alpha_hi + h + r <= ahi
    assert (tau + 2 * s0 / tau) / u < 2 * tau
    assert 1 + t / alo <= Q(5, 2)
    assert 1 + bhi / alo + Q(1, 30) <= Q(5, 2)

    c, curvature, k = Q(1, 100), Q(1, 5), Q(5, 2)
    competition = c * curvature * k**2 / (curvature - c)
    assert competition == Q(5, 76) < Q(1, 15)
    assert (1 + t)**4 <= 2
    assert 1 + 3*t / 2 + t**2 + t**3 / 4 <= Q("1.01")
    assert 3 * (ahi**2 + bhi**2) / 2 < 1
    crude_r = Q("1.01") * t + Q(".02") * (s0 / 2)**2
    assert crude_r < Q(1, 10**9) and d < Q(1, 10**18)
    assert 4 * Q(".24435") * h + Q(".4887") * ahi <= Q(".22")
    assert Q(".4887") * ahi**2 < Q(".22")
    assert Q(3, 2) + t + t**2 / 4 + 2 * ahi**2 / 15 + Q(".22") <= Q("1.75")
    assert Q(1, 2) - Q(2, 15) == Q(11, 30)
    assert blo - Q(1, 8) > Q(".44")
    total_error = s0 / 2
    common = 3 * total_error / tau
    assert d + crude_r <= common <= 1 and h <= common and t <= common
    assert alo**2 - alo*bhi / 2 - bhi**2 / 6 > Q(".01")
    assert 2 * alo > bhi / 2
    assert tau**3 / 4 <= Q(".01") and bhi / 4 <= Q(1, 6)
    assert (1 + ahi) * Q(".4887") < Q(".71")
    assert Q(".4887") * (1 + ahi) < 1
    assert 200 + 20*tau**3 / 4 <= 201
    assert 4 * (201 + Q(".93") + Q("2.46")) < 820
    assert 200 + Q(".93") + Q("2.46") < 204
    print("Rational domain and coefficient checks passed for tau <= 10^-54.")
    print(f"Competition threshold {competition} < 1/15.")
    print("First-order competition retains (11/30) D^2/t and R/t.")
    print("Larger-side mean constant 820 and good-root Markov constant 204 passed.")


def check_cut(neighbors, cut, cap):
    """Check absorption before the numerical bounds, in unnormalized units."""
    vertices = set(range(len(neighbors)))
    sides = [cut, vertices - cut]
    unmarked = [
        {v for v in part if len(sides[1-i] - neighbors[v]) <= cap}
        for i, part in enumerate(sides)
    ]
    min_side = min(map(len, unmarked))
    if min_side <= 2 * cap:
        return False
    marked = vertices - set.union(*unmarked)
    core = [set(part) for part in unmarked]
    exceptions = set()
    for z in marked:
        opposite = [i for i, part in enumerate(unmarked)
                    if len(part - neighbors[z]) <= cap]
        assert len(opposite) <= 1
        if opposite:
            core[1 - opposite[0]].add(z)
        else:
            exceptions.add(z)
    for part in core:
        assert all(not (part & neighbors[z]) for z in part)
    switched = (core[0] & sides[1]) | (core[1] & sides[0])
    missing = sum(len(sides[1] - neighbors[z]) for z in sides[0])
    assert cap * len(exceptions) + min_side * len(switched) <= missing
    holes = sum(len(core[1] - neighbors[z]) for z in core[0])
    n = len(vertices)
    assert holes <= missing + n * len(switched)
    for z in exceptions:
        da, db = (len(part & neighbors[z]) for part in core)
        assert da * db <= holes
        assert len(core[0]) * db <= holes + len(core[1]) * (len(core[0]) - da)
    return True


def finite_enumeration(n=6):
    edges = list(combinations(range(n), 2))
    accepted = 0
    graphs = 0
    for mask in range(1 << len(edges)):
        neighbors = [set() for _ in range(n)]
        for index, (i, j) in enumerate(edges):
            if (mask >> index) & 1:
                if neighbors[i] & neighbors[j]:
                    break
                neighbors[i].add(j)
                neighbors[j].add(i)
        else:
            graphs += 1
            # All labels are enumerated, so one cut per part size suffices.
            for p in range(1, n // 2 + 1):
                for cap in range(2):
                    accepted += check_cut(neighbors, set(range(p)), cap)
    print(f"{graphs} labeled triangle-free graphs on {n} vertices.")
    print(f"{accepted} eligible graph/cut/cap cases passed the absorption checks.")


def finite_lift(n=4):
    """Test conservative tags against every witness label, including repeated ones."""
    edges = list(combinations(range(n), 2))
    assert Q(1, 100) + Q(1, 4*3) < 3
    count = 0
    for order in permutations(edges):
        birth = {edge: i + 1 for i, edge in enumerate(order)}
        for h in range(len(edges) + 1):
            original = order[:h]
            state = {v: set() for v in range(n)}
            finite_score = 0
            deaths = {}
            for index, (u, v) in enumerate(order, 1):
                state[u].add(v)
                state[v].add(u)
                for i, j in original:
                    if j not in state[i]:
                        continue
                    if state[i] & state[j]:
                        deaths.setdefault((i, j), index)
                    else:
                        finite_score += 1
            if any(deaths[edge] <= h for edge in original):
                continue
            twice_unscaled_mass = 0
            for i, j in original:
                d = deaths[i, j]
                b = birth[i, j]
                for z in range(n):
                    ij = (i, j)
                    iz = tuple(sorted((i, z)))
                    jz = tuple(sorted((j, z)))
                    # In units of Delta, a within-label birth starts at N.
                    latest_start = max(birth.get(pair, len(edges) + 1) - 1
                                       for pair in (ij, iz, jz))
                    assert d - 1 <= latest_start
                twice_unscaled_mass += 2*(d-1) - (2*b-1)
            assert twice_unscaled_mass == 2*finite_score - h
            count += 1
    print(f"{count} prefix/order choices on {n} vertices verified the exact lift.")


def finite_block_rounding(n=4):
    """Exhaust the half-integral fractions for every labeled graph on four blocks."""
    edges = list(combinations(range(n), 2))
    vectors = list(product(range(3), repeat=n))
    tests = 0
    for mask in range(1 << len(edges)):
        graph = [edge for i, edge in enumerate(edges) if (mask >> i) & 1]
        # Each coordinate is twice its assigned block fraction. At fixed sum
        # the edit is minimized precisely when the original cross mass is largest.
        def cross(x):
            return sum(x[i] + x[j] - x[i]*x[j] for i, j in graph)

        for k in range(n // 2 + 1):
            feasible = [x for x in vectors if sum(x) == 2*k]
            binary = [x for x in feasible if 1 not in x]
            assert max(map(cross, binary)) == max(map(cross, feasible))
            tests += len(feasible)
    print(f"{tests} half-integral block-cut cases respected integral-size rounding.")


if __name__ == "__main__":
    rational_margins()
    finite_enumeration()
    finite_lift()
    finite_block_rounding()
