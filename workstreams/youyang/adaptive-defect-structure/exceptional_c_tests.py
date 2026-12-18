"""LXXIII-C exact tests: does a nonbipartite exceptional structure force a strict loss?

(C3a) exhaustive n<=7: every NONBIPARTITE triangle-free H has Q*(H) < BIC(n)
      = max_p Q*(K_{p,n-p}); report the smallest gap and compare with the best
      bipartite non-biclique.
(C3b) core K_{p,q} + exceptional roots carrying an odd cycle (C5) with legal
      core neighbourhoods (Theorem A conditions), n<=9: compare Q*(H) with
      Q*(H - e) for every odd-cycle edge e (its bipartite reducts) and with BIC(n).
Exact integer DP (qstar.cpp).  Usage: python3 exceptional_c_tests.py [samples seed]"""
import sys, random, itertools
import networkx as nx
from common import qstar_batch, biclique_Q


def BIC(n):
    return max(biclique_Q(p, n - p) for p in range(1, n // 2 + 1))


def c3a():
    out = []
    for n in range(5, 8):
        tf = [G for G in nx.graph_atlas_g() if G.number_of_nodes() == n and sum(nx.triangles(G).values()) == 0]
        res = qstar_batch([(n, list(G.edges()), None) for G in tf])
        bic = BIC(n)
        nb = [(r[0], G) for G, r in zip(tf, res) if not nx.is_bipartite(G)]
        bp = [r[0] for G, r in zip(tf, res) if nx.is_bipartite(G) and not
              any(G.number_of_edges() == p * (n - p) and nx.is_connected(G) for p in range(1, n))]
        mx = max(q for q, _ in nb)
        assert mx < bic
        out.append((n, len(nb), bic, mx, bic - mx, max(bp) if bp else None))
        print(f"# C3a n={n}: {len(nb)} nonbipartite triangle-free graphs; BIC={bic}; max nonbipartite Q*={mx} "
              f"(strict gap {bic-mx}); best bipartite non-biclique Q*={max(bp) if bp else None}")
    return out


def legal(n, E):
    adj = {v: set() for v in range(n)}
    for u, v in E: adj[u].add(v); adj[v].add(u)
    return all(not (adj[u] & adj[v]) for u, v in E)


def c3b(samples, seed):
    rng = random.Random(seed)
    stats = dict(total=0, reduct_better=0, reduct_worse=0, equal=0, below_bic=0)
    worst_gain = None
    tried = 0
    while stats["total"] < samples and tried < 20000:
        tried += 1
        p, q = rng.choice([(1, 2), (2, 2), (1, 3), (2, 3)])
        k = 5
        n = p + q + k
        if n > 9: continue
        A = list(range(p)); B = list(range(p, p + q)); Z = list(range(p + q, n))
        E = [(a, b) for a in A for b in B]
        cyc = [(Z[i], Z[(i + 1) % k]) for i in range(k)]
        E += cyc
        # random legal core neighbourhoods for roots, one side each (complete core forbids mixed)
        for z in Z:
            side = rng.choice(["A", "B", "0"])
            pool = A if side == "A" else B if side == "B" else []
            for w in pool:
                if rng.random() < 0.6 and legal(n, E + [(min(z, w), max(z, w))]):
                    E.append((min(z, w), max(z, w)))
        if not legal(n, E): continue
        N = n * (n - 1) // 2
        if N - len(E) > 22: continue
        insts = [(n, E, None)] + [(n, [f for f in E if f != c], None) for c in cyc]
        res = qstar_batch(insts)
        QH = res[0][0]; reducts = [r[0] for r in res[1:]]
        bic = BIC(n)
        stats["total"] += 1
        best_red = max(reducts)
        if best_red > QH: stats["reduct_better"] += 1
        elif best_red < QH: stats["reduct_worse"] += 1
        else: stats["equal"] += 1
        if QH < bic: stats["below_bic"] += 1
        g = QH - best_red
        if worst_gain is None or g > worst_gain[0]: worst_gain = (g, n, p, q, sorted(E))
    print(f"# C3b: {stats['total']} core+C5 configurations (n<=9): best bipartite reduct beats H in "
          f"{stats['reduct_better']}, H beats every reduct in {stats['reduct_worse']}, ties {stats['equal']}; "
          f"Q*(H) < BIC(n) in {stats['below_bic']}/{stats['total']}")
    print(f"#   largest advantage of the nonbipartite H over its best bipartite reduct: {worst_gain[0]} (n={worst_gain[1]}, core {worst_gain[2]}x{worst_gain[3]})")
    print(f"#   witness edges: {worst_gain[4]}")
    return stats, worst_gain


if __name__ == "__main__":
    s = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    c3a(); c3b(s, seed)
