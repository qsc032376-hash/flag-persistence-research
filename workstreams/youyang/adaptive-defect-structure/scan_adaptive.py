"""Exhaustive comparison of partition rules on all triangle-free graphs on n vertices.

For a cut (A,B) let m = missing cross pairs, j = internal original edges and
   V(A,B) = Q*(K_{|A|,|B|}) - m(m+1)/2.
Rules compared (all maxima/minima over the 2^(n-1)-1 nontrivial cuts):
  ADAPT   = max_{cuts} V(A,B)              (any cut, internal originals allowed)
  ADAPT0  = max_{cuts with j=0} V(A,B)     (H bipartite w.r.t. the cut)
  NEAREST = V at the cut minimising m + j  (nearest biclique, ties -> best V)
  MAXCUT  = V at a maximum cut            (ties -> best V)
Reports Q*(H) - rule for each rule; a positive value is a failure of that rule
as an upper bound.  Usage: python3 scan_adaptive.py n [hmin]"""
import sys
import networkx as nx
from common import qstar_batch, biclique_Q

n = int(sys.argv[1]); hmin = int(sys.argv[2]) if len(sys.argv) > 2 else 0
if n <= 7:
    graphs = [G for G in nx.graph_atlas_g() if G.number_of_nodes() == n]
else:
    raise SystemExit("n<=7 only (atlas)")
tf = [G for G in graphs if sum(nx.triangles(G).values()) == 0 and G.number_of_edges() >= hmin]
res = qstar_batch([(n, list(G.edges()), None) for G in tf])
stats = {k: [0, None] for k in ("ADAPT", "ADAPT0", "NEAREST", "MAXCUT")}
rows = []
for G, r in zip(tf, res):
    Q = r[0]
    cuts = []
    for mask in range(1, 2 ** (n - 1)):
        A = {v for v in range(n) if mask >> v & 1}
        p = len(A); q = n - p
        cross = sum(1 for u, v in G.edges() if (u in A) != (v in A))
        j = G.number_of_edges() - cross
        m = p * q - cross
        V = biclique_Q(min(p, q), max(p, q)) - m * (m + 1) // 2
        cuts.append((V, m, j, cross, p))
    ad = max(c[0] for c in cuts)
    ad0 = max((c[0] for c in cuts if c[2] == 0), default=None)
    dmin = min(c[1] + c[2] for c in cuts)
    near = max(c[0] for c in cuts if c[1] + c[2] == dmin)
    mc = max(c[3] for c in cuts)
    maxc = max(c[0] for c in cuts if c[3] == mc)
    vals = {"ADAPT": ad, "ADAPT0": ad0, "NEAREST": near, "MAXCUT": maxc}
    for k, v in vals.items():
        if v is None: continue
        if Q > v: stats[k][0] += 1
        d = Q - v
        if stats[k][1] is None or d > stats[k][1][0]: stats[k][1] = (d, sorted(G.edges()))
    rows.append((Q, vals, sorted(G.edges())))
print("# n", n, "graphs", len(tf))
for k, (cnt, w) in stats.items():
    print(f"# {k}: failures {cnt}; max Q*-bound {w[0] if w else None} at {w[1] if w else None}")
