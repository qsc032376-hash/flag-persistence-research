"""LXXV finite test: core K_{p,q} plus k partial A-type roots (N(z) a proper subset of A,
empty allowed) and any legal root graph R.  Exact Q* (qstar.cpp) is compared with the
same-split biclique K_{p,q+k} (roots placed on B and completed) and with BIC(n).
Usage: python3 same_split_test.py"""
import itertools
from common import qstar_batch, biclique_Q


def configs(p, q, k):
    A = list(range(p)); Z = list(range(p + q, p + q + k))
    subs = [frozenset(s) for r in range(p) for s in itertools.combinations(A, r)]
    seen = set()
    for nbs in itertools.combinations_with_replacement(subs, k):
        zp = [(i, j) for i in range(k) for j in range(i + 1, k) if not (nbs[i] & nbs[j])]
        for m in range(1 << len(zp)):
            R = [zp[i] for i in range(len(zp)) if m >> i & 1]
            if k == 3 and len(R) == 3: continue  # triangle
            key = (tuple(sorted(nbs)), tuple(sorted(R)))
            if key in seen: continue
            seen.add(key)
            E = [(a, b) for a in A for b in range(p, p + q)]
            E += [(a, Z[i]) for i in range(k) for a in nbs[i]]
            E += [(Z[i], Z[j]) for i, j in R]
            yield nbs, R, E


def main():
    rows = []; inst = []
    for (p, q, k) in [(2, 2, 1), (2, 3, 1), (3, 2, 1), (3, 3, 1), (2, 2, 2), (2, 3, 2), (3, 2, 2), (3, 3, 2), (2, 2, 3), (3, 2, 3), (2, 3, 3), (2, 4, 2), (4, 2, 2)]:
        n = p + q + k
        for nbs, R, E in configs(p, q, k):
            if n * (n - 1) // 2 - len(E) > 22: continue
            rows.append((p, q, k, nbs, R)); inst.append((n, E, None))
    res = qstar_batch(inst)
    worst_same = None; worst_bic = None; cnt = 0; cntR = 0; beatR = 0
    by = {}
    for (p, q, k, nbs, R), r in zip(rows, res):
        n = p + q + k; v = r[0]
        same = biclique_Q(p, q + k); bic = max(biclique_Q(x, n - x) for x in range(1, n))
        gs, gb = same - v, bic - v
        cnt += 1; cntR += bool(R)
        assert gb > 0, ("not strictly below BIC", p, q, k, nbs, R, v, bic)
        if worst_same is None or gs < worst_same[0]: worst_same = (gs, p, q, k, nbs, R, v, same)
        by[(p, q, k, tuple(sorted(nbs)), bool(R))] = max(by.get((p, q, k, tuple(sorted(nbs)), bool(R)), -1), v)
    for key, v in by.items():
        if key[4] and v > by.get(key[:4] + (False,), 10 ** 9): beatR += 1
    print(f"# configurations: {cnt} ({cntR} with root-root originals); all strictly below BIC(n)")
    print(f"# smallest gap to the same-split biclique K_(p,q+k): {worst_same[0]} at p,q,k={worst_same[1:4]}, "
          f"N={[sorted(s) for s in worst_same[4]]}, R={worst_same[5]}, Q*={worst_same[6]} vs {worst_same[7]}")
    print(f"# neighbourhood profiles where some nonempty R beats R-free: {beatR}")


if __name__ == "__main__":
    main()
