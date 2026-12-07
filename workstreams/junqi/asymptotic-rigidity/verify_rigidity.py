"""Rebuild the finite examples and cross-check local inequalities using integers."""
import argparse
import json
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations
from math import comb, isqrt
from pathlib import Path


def pairs(vertices):
    return list(combinations(vertices, 2))


def clique(vertices):
    return [tuple(sorted((v, w))) for j, v in enumerate(vertices) for w in vertices[:j]]


def original_live(n, original, present):
    adjacency = [0] * n
    for v, w in present:
        adjacency[v] |= 1 << w
        adjacency[w] |= 1 << v
    return sum(e in present and not adjacency[e[0]] & adjacency[e[1]] for e in original)


def life_score(n, prefix, suffix):
    original = set(prefix)
    assert len(original) == len(prefix)
    present = set(original)
    assert original_live(n, original, present) == len(original)
    value = len(original) * (len(original) + 1) // 2
    for edge in suffix:
        assert edge not in present
        present.add(edge)
        value += original_live(n, original, present)
    return value


def rectangle_grid(p, q, x, y):
    a, b = list(range(p)), list(range(p, p + q))
    cross = {(u, v) for u in a for v in b}
    original = cross - {(u, v) for u in a[:x] for v in b[:y]}
    left, right = clique(a), clique(b)
    values = {}
    for i in range(len(left) + 1):
        for j in range(len(right) + 1):
            graph = cross.union(left[:i], right[:j])
            live = original_live(p + q, original, graph)
            if i == j == 0:
                values[i, j] = comb(len(original) + 1, 2) + x * y * len(original)
            else:
                preds = [k for k in ((i - 1, j), (i, j - 1)) if k in values]
                values[i, j] = live + max(values[k] for k in preds)
    return values[len(left), len(right)]


def moved_matching(m):
    h = [(u, v) for u in range(2*m) for v in range(2*m, 4*m)]
    left = clique(list(range(m)))
    match = [(v, v + 1) for v in range(m, 2*m, 2)]
    # After either run every original edge is dead.
    late = life_score(4*m, h, left + match)
    early = life_score(4*m, h, match + left)
    assert late - early == m**3 * (m - 2)
    return [m, late, early, late - early]


def finite_opt(n, h):
    missing = sorted(set(pairs(range(n))) - set(h))
    return max(life_score(n, h, order) for order in permutations(missing))


def incidence_states(p, q):
    n = p + q
    cross = [(u, v) for u in range(p) for v in range(p, n)]
    internal = pairs(range(p)) + pairs(range(p, n))
    cases = 0
    scale = 256
    for mask in range(1 << len(internal)):
        added = [e for i, e in enumerate(internal) if mask >> i & 1]
        i = sum(v < p for _, v in added)
        j = len(added) - i
        # A rational lower activation r <= sqrt(2i) also works in the proof.
        x = Fraction(isqrt(2*i*scale**2), scale)
        y = Fraction(isqrt(2*j*scale**2), scale)
        err_a = 2*p/x if x else 0
        err_b = 2*q/y if y else 0
        base = (p-x)*(q-y)
        for hmask in range(1 << len(cross)):
            original = {e for k, e in enumerate(cross) if hmask >> k & 1}
            d = len(cross) - len(original)
            live = original_live(n, original, original.union(added))
            assert live <= base + (err_a + err_b)*d
            assert live <= (p-x)*q + err_a*d
            assert live <= p*(q-y) + err_b*d
            cases += 1
    return cases


def rank(rows, prime):
    basis = {}
    for row in rows:
        row = [x % prime for x in row]
        for pivot in sorted(basis):
            c = row[pivot]
            row = [(a - c*b) % prime for a, b in zip(row, basis[pivot])]
        if any(row):
            pivot = next(i for i, a in enumerate(row) if a)
            inv = pow(row[pivot], -1, prime)
            basis[pivot] = [a*inv % prime for a in row]
    return len(basis)


@lru_cache(None)
def stats(n, present):
    edges = pairs(range(n))
    adj = [0] * n
    for i, (u, v) in enumerate(edges):
        if present >> i & 1:
            adj[u] |= 1 << v
            adj[v] |= 1 << u
    live = sum(bool(present >> i & 1) and not adj[u] & adj[v]
               for i, (u, v) in enumerate(edges))
    triangles = []
    for u, v, w in combinations(range(n), 3):
        if all(adj[a] & (1 << b) for a, b in ((u, v), (u, w), (v, w))):
            row = [0]*len(edges)
            for e, s in (((u, v), 1), ((u, w), -1), ((v, w), 1)):
                row[edges.index(e)] = s
            triangles.append(row)
    incidence = [[int(u == v) - int(u == w) for u in range(n)]
                 for i, (v, w) in enumerate(edges) if present >> i & 1]
    return live, [len(incidence) - rank(incidence, f) - rank(triangles, f) for f in (2, 3)]


def order_stats(n, order):
    free, legal = [], []
    inv = inv_cyc = current = total = 0
    betti = [0, 0]
    for i in order:
        before, prev_b = stats(n, current)
        current |= 1 << i
        alive, b = stats(n, current)
        if alive == before + 1:
            free.append(i)
            inv += len(legal)
            if b[0] > prev_b[0]:
                inv_cyc += len(legal)
        else:
            legal.append(i)
        total += alive
        betti = [a+c for a, c in zip(betti, b)]
    return free + legal, total, betti, inv, inv_cyc


def inversions():
    strict = [0, 0]
    n = 4
    for order in permutations(range(comb(n, 2))):
        norm, t, b, inv, cyc = order_stats(n, order)
        _, t2, b2, inv2, _ = order_stats(n, norm)
        assert inv2 == 0 and t2 - t >= inv
        assert all(c-a >= cyc for a, c in zip(b, b2))
        strict[0] += t2 - t > inv
        strict[1] += b2[0] - b[0] > cyc
    return {"orders": 720, "extra_live_gain": strict[0], "extra_betti_gain": strict[1]}


def diffuse_cost():
    # First fill a proper subset of a rectangle, then activate all its columns.
    p, q, x, y = 6, 9, 3, 4
    full = [(u, v) for u in range(p) for v in range(p, p+q)]
    complement = clique(list(range(p, p+q))) + clique(list(range(p)))
    ref = life_score(p+q, full, complement)
    checks = 0
    for mask in range(1 << (x*y)):
        hole = [e for k, e in enumerate((u, v) for u in range(x) for v in range(p, p+y))
                if mask >> k & 1]
        h = sorted(set(full) - set(hole))
        d = len(hole)
        # Only the first C(y,2) internal slots can differ.
        old = life_score(p+q, h, hole + complement[:comb(y, 2)])
        baseline = life_score(p+q, full, complement[:comb(y, 2)])
        loss = baseline - old
        assert comb(d+1, 2) <= loss <= comb(d+1, 2) + d*comb(y, 2)
        checks += 1
    return {"hole_patterns": checks, "reference_order_score": ref}


def late_fill(a, b, c, e):
    p, q = a+c, b+e
    small_core = list(range(a, p))
    y, common = list(range(p, p+e)), list(range(p+e, p+q))
    h = [(u, v) for u in range(p) for v in range(p, p+q) if u >= a or v >= p+e]
    runs = [clique(y), [(v, w) for w in common for v in y], clique(small_core), clique(common)]
    order = [edge for run in runs for edge in run]
    consumed = set(h + order)
    order.extend(edge for edge in pairs(range(p+q)) if edge not in consumed)
    val = life_score(p+q, h, order)
    lower = (comb(len(h)+1, 2) + p*b*comb(e, 2) + c*comb(e, 3)
             + e*(a*b*b + c*comb(b, 2)) + a*b*comb(c, 2) + a*comb(b, 3))
    assert val >= lower
    return val, lower


def late_fill_certificates():
    val, lower = late_fill(1, 7, 1, 4)
    fill, full = rectangle_grid(2, 11, 1, 4), rectangle_grid(2, 11, 0, 0)
    assert (val, lower, fill, full) == (574, 574, 569, 583)
    # Both sides of the claimed identity are polynomials of degree <=4.
    # Five evaluations certify it; r=0 is evaluated by the same polynomial formulas.
    for r in range(5):
        a, b, c, e = 2*r, 16*r, r, 7*r
        p, q = a+c, b+e
        h = p*q - a*e
        score = (comb(h+1, 2) + p*b*comb(e, 2) + c*comb(e, 3)
                 + e*(a*b*b + c*comb(b, 2)) + a*b*comb(c, 2) + a*comb(b, 3))
        upper = comb(p*q+1, 2) + q*comb(p, 3) + p*comb(q, 3)
        assert 2*(score-upper) == r*r*(79*r*r+753*r-80)
    val26, lower26 = late_fill(2, 16, 1, 7)
    assert val26 == lower26 == 8127
    return {"n13": {"order": val, "fill_first": fill, "full": full},
            "n26": {"order": val26, "full_upper": 7751},
            "limiting_gap_lower": str(Fraction(79, 2*26**4))}


def stochastic_schedule():
    """Exact conditional pair laws. Each positive bucket uses independent uniform jitter."""
    masses = [Fraction(k, 8) for k in (1, 2, 3, 2)]
    original = {(0, 1): Fraction(1, 2), (1, 2): Fraction(2, 3),
                (2, 3): Fraction(3, 4)}
    birth = {}
    for u in range(4):
        for v in range(u, 4):
            edge = (u, v)
            prob = original.get(edge, 0)
            if prob:
                birth[edge] = {0: prob, 3 + (u % 2): 1-prob}
            else:
                first = 1 + (u + v) % 3
                birth[edge] = {first: Fraction(1, 3), 5: Fraction(2, 3)}

    def pair_mass(edge):
        u, v = edge
        return masses[u]*masses[v]*(1 + (u != v))

    def score(laws, prefix_weight, fill_bucket=None):
        tau = sum(pair_mass(e)*w for e, w in prefix_weight.items())
        value = tau**2 / 2
        for t in sorted({b for law in laws.values() for b in law} - {0}):
            mass = sum(pair_mass(e)*law.get(t, 0) for e, law in laws.items())
            live = 0
            for (u, v), w in prefix_weight.items():
                witnessed = any(max(min(laws[tuple(sorted((u, z)))]),
                                    min(laws[tuple(sorted((v, z)))])) <= t
                                for z in range(4))
                if not witnessed:
                    live += w*pair_mass((u, v))
            if t == fill_bucket:
                assert live == tau
            value += mass*live
        return value  # units of N squared

    # Negative time is not used. Shift complement buckets by 1, put fills in 1.
    filled = {e: ({0: original[e], 1: 1-original[e]} if e in original
                  else {1+min(law): Fraction(1)}) for e, law in birth.items()}
    support = {e: 1 for e in original}
    promoted = {e: ({0: Fraction(1)} if e in support else law)
                for e, law in filled.items()}
    before = score(birth, original)
    after = score(filled, original, fill_bucket=1)
    pure = score(promoted, support)
    delta = sum(pair_mass(e)*(1-w) for e, w in original.items())
    assert after >= before and pure - after >= delta**2/2
    return {k: str(v) for k, v in dict(old=before, filled=after,
                                       promoted=pure, support_excess=delta).items()}


def run():
    upper = Fraction(1, 48) + Fraction(355, 113*128) - Fraction(130321, 20000000000)
    benchmark = Fraction(437272942214410, 10**16)
    margin = benchmark + Fraction(5733, 50000)**2/8 - upper
    assert margin == Fraction(49730568499, 339000000000000000)
    path = finite_opt(4, [(0, 1), (1, 2), (2, 3)])
    star = finite_opt(4, [(0, 1), (1, 2), (1, 3)])
    full = rectangle_grid(6, 7, 0, 0)
    fill = rectangle_grid(6, 7, 3, 6)
    cubic = full - comb(19, 2) - 3*comb(6, 3)
    assert (path, star, full, fill, cubic) == (9, 7, 1133, 912, 902)
    return {
        "clone": {"path": path, "star": star},
        "support_excess_rational_margin": str(margin),
        "rectangle": {"full": full, "fill": fill, "cubic_prediction": cubic},
        "inversion_check": inversions(),
        "stochastic_schedule_N_squared": stochastic_schedule(),
        "incidence_states": {f"{p}+{q}": incidence_states(p, q)
                             for p, q in ((2, 3), (2, 4), (3, 3))},
        "moved_matching": [moved_matching(m) for m in (2, 4, 8, 16)],
        "rectangle_loss": diffuse_cost(),
        "late_rectangle_fill": late_fill_certificates(),
    }


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so certificate assertions are active.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare with the committed JSON")
    args = parser.parse_args()
    results = run()
    if args.check:
        expected = json.loads(Path(__file__).with_name("certificates.json").read_text())
        if expected != results:
            raise SystemExit("certificate mismatch")
    print(json.dumps(results, indent=2, sort_keys=True))
