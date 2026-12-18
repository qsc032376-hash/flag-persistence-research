"""Exhaustive exact scan of bipartite prefixes K_{p,q} - M with small hole sets.

For each M (up to the symmetry of permuting rows/columns) we compute
  Q*(H)                         (all chronologies, exact DP)
  FF  = h(h+1)/2 + m h + V(H u M)  (fill-first: all holes before any internal edge)
  base = Q*(K_{p,q}) - m(m+1)/2   (the ledger bound of Theorem L when Delta >= 0)
and report  excess = Q*(H) - base,  and the maximum missing degrees.
Usage: python3 scan_holes.py p q mmax
"""
import sys, itertools
from common import qstar_batch, biclique_Q, bip_edges


def canon(p, q, M):
    best = None
    for pr in itertools.permutations(range(p)):
        for qc in itertools.permutations(range(q)):
            key = tuple(sorted((pr[i], qc[j]) for i, j in M))
            if best is None or key < best:
                best = key
    return best


def main():
    p, q, mmax = map(int, sys.argv[1:4])
    cells = [(i, j) for i in range(p) for j in range(q)]
    BQ = biclique_Q(p, q)
    rows = []
    for m in range(1, mmax + 1):
        seen = set()
        insts, Ms = [], []
        for M in itertools.combinations(cells, m):
            c = canon(p, q, M) if p * q <= 16 else tuple(sorted(M))
            if c in seen:
                continue
            seen.add(c)
            edges = bip_edges(p, q, c)
            extra = [(i, p + j) for i, j in c]
            insts.append((p + q, edges, extra))
            Ms.append(c)
        res = qstar_batch(insts)
        for c, r in zip(Ms, res):
            Q, V0, Vfill = r
            h = p * q - m
            FF = h * (h + 1) // 2 + m * h + Vfill
            base = BQ - m * (m + 1) // 2
            rA = max(sum(1 for i, j in c if i == a) for a in range(p))
            rB = max(sum(1 for i, j in c if j == b) for b in range(q))
            rows.append((m, c, Q, FF, base, Q - base, rA, rB))
    for row in rows:
        m, c, Q, FF, base, ex, rA, rB = row
        print(f"m={m} rA={rA} rB={rB} Q*={Q} FF={FF} base={base} excess={ex} M={list(c)}")
    worst = max(rows, key=lambda r: r[5])
    print("# p q", p, q, "instances", len(rows), "max excess", worst[5], "at", worst[1])
    capped = [r for r in rows if r[6] <= 1 and r[7] <= 1]
    if capped:
        w = max(capped, key=lambda r: r[5])
        print("# caps rA,rB<=1: instances", len(capped), "max excess", w[5], "at", w[1])


if __name__ == "__main__":
    main()
