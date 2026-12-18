"""Exact tests of the structural projection, no external solver.

Use every labeled triangle-free graph through five vertices and each assignment
to X,Y,E with |X|<=|Y|. Count in integers and locate a closed cover cell.
"""
from itertools import product
from cover_joint_budgets import N, axes, classify
from verify_cut_moments import triangle_free_graphs

GRID = axes(False)


def check(adj, h, parts):
    n = len(adj)
    X, Y, E = parts
    x, y, e = map(len, parts)
    masks = [sum(1 << v for v in part) for part in parts]
    deg = [r.bit_count() for r in adj]
    q = sum(d*d for d in deg)
    sigma = n*h-q
    variance = n*q-4*h*h
    c = sum((adj[v] & masks[1]).bit_count() for v in X)
    d = x*y-c
    r = sum((adj[v] & masks[2]).bit_count() for v in E)//2
    g = sum(deg[v] for v in E)
    p = g-r
    assert (n*g-2*e*h)**2 <= variance*e*(n-e)
    assert 4*r <= e*e and 0 <= 4*(h-c-p) <= x*x+y*y
    w = z = 0
    for v in E:
        a, b = ((adj[v] & mask).bit_count() for mask in masks[:2])
        w += a*b
        z += y*a+x*b
    errors = 0
    for i, j, k in product(X, Y, E):
        triple = [(adj[u] >> v) & 1 for u, v in ((i, j), (i, k), (j, k))]
        assert (triple[0] != (triple[1] ^ triple[2])) == (sum(triple) == 1)
        errors += sum(triple) == 1
    assert abs(e*c-z+2*w) <= errors <= sigma
    mult = [(adj[i] & adj[j] & masks[2]).bit_count() for i, j in product(X, Y)]
    squared = sum(m*m for m in mult)
    assert sum(mult) == w and w >= z-e*x*y
    assert w*w <= d*squared and squared <= e*w <= e*e*d
    kden = e*e*d
    values = [(x, n), (y, n), (h, n*n), (sigma, n**3),
              (d, n*n), (p, n*n), (squared, kden or 1)]
    cell = [next((l, u) for l, u in intervals if l*b <= N*a <= u*b)
            for (a, b), intervals in zip(values, GRID.values())]
    assert classify(*cell) == "?"
    return int(squared > 0)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled.")
    count = positive = graphs = 0
    for n in range(1, 6):
        partitions = [tuple([v for v in range(n) if labels[v] == j] for j in range(3))
                      for labels in product(range(3), repeat=n)
                      if labels.count(0) <= labels.count(1)]
        for adj, h in triangle_free_graphs(n):
            graphs += 1
            for parts in partitions:
                positive += check(adj, h, parts)
                count += 1
    assert graphs == 439 and positive > 0
    print(graphs, "triangle-free labeled graphs on 1..5 vertices.")
    print(count, "assignments with |X| <= |Y| including empty blocks.")
    print(positive, "assignments with positive common-witness mass.")
    print("XOR, incidence, overlap and cover containment checks passed.")
