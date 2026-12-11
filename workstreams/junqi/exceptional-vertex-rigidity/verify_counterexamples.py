"""Exact finite fast-side rectangle witnesses, without a homology or LP package."""
from itertools import combinations
from math import comb


def filtration(p, q, r, s):
    small = list(range(p))
    fast = list(range(p, p + q))
    holes = {(u, v) for u in small[:s] for v in fast[:r]}
    cross = {(u, v) for u in small for v in fast}
    first = cross - holes

    def internal(vertices):
        return [(earlier, v) for i, v in enumerate(vertices) for earlier in vertices[:i]]

    # The comparison needs the fast exceptions first, then any suffix.
    order = sorted(first) + sorted(holes) + internal(fast) + internal(small)
    assert len(order) == comb(p + q, 2) == len(set(order))
    return first, cross, order


def lifetime(n, designated, order):
    adjacency = [0] * n
    present_originals = []
    total = 0
    for u, v in order:
        adjacency[u] |= 1 << v
        adjacency[v] |= 1 << u
        if (u, v) in designated:
            present_originals.append((u, v))
        total += sum(adjacency[x] & adjacency[y] == 0 for x, y in present_originals)
    return total


def nearest_cut(n, first):
    # Leave vertex 0 on side zero to eliminate complementary duplicates.
    all_edges = list(combinations(range(n), 2))
    cuts = [0] * (1 << (n-1))
    for u, v in all_edges:
        original = int((u, v) in first)
        for m in range(len(cuts)):
            mask = 2*m
            target = ((mask >> u) ^ (mask >> v)) & 1
            cuts[m] += original ^ target
    minimum = min(cuts)
    return minimum, cuts.count(minimum)


def guarded(n, p, r, s, first, order):
    neighbors = set(range(s)) | set(range(p, p+r))
    new_originals = [(v, n) for v in sorted(neighbors)]
    full_prefix = first | set(new_originals)
    full_order = (order[:len(first)] + new_originals + order[len(first):] +
                  [(v, n) for v in range(n) if v not in neighbors])
    adj = [0] * (n+1)
    for u, v in full_prefix:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    for u, v in combinations(range(n+1), 2):
        if bool(adj[u] & adj[v]) == ((u, v) in full_prefix):
            raise AssertionError(("not maximal triangle-free", u, v))
    if len(set(full_order)) != comb(n+1, 2) or set(full_order[:len(full_prefix)]) != full_prefix:
        raise AssertionError("invalid edge order")
    return lifetime(n+1, full_prefix, full_order)


def main():
    # Include r=1, r=2 (no internal pre-death events), and r>=3.
    for p, q, r, s in [(4, 5, 1, 1), (4, 6, 2, 2), (5, 8, 3, 2), (6, 9, 4, 2)]:
        n = p + q
        first, cross, order = filtration(p, q, r, s)
        planted_q = lifetime(n, cross, order)
        defective_q = lifetime(n, first, order)
        expected = comb(r*s+1, 2) + s*comb(r, 3)
        edit, multiplicity = nearest_cut(n, first)
        normal_q = guarded(n, p, r, s, first, order)
        if normal_q < defective_q:
            raise AssertionError(("lost original credits after adding witness", normal_q, defective_q))
        if planted_q - defective_q != expected or (edit, multiplicity) != (r*s, 1):
            raise AssertionError((p, q, r, s, planted_q, defective_q, expected, edit, multiplicity))
        print(f"p={p} q={q} r={r} s={s} full={planted_q} designated={defective_q} "
              f"loss={expected} minimum_edits={edit} minimizing_unordered_cuts={multiplicity} "
              f"maximal_prefix_score_with_witness={normal_q}")


if __name__ == "__main__":
    main()
