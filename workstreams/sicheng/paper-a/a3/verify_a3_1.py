"""A3.1 checks. Only the proof note addresses the limiting quantifiers."""

from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import re


def audit_graph():
    note = Path(__file__).with_name("A3_1_DEPENDENCIES.md")
    source = note.read_text(encoding="utf-8")
    links = set(re.findall(r"\]\(([^)]+)\)", source))
    local = sorted(p for p in links if not p.startswith("https://"))
    for p in local:
        assert (note.parent / p).is_file(), p
    diagram = source.split("```mermaid\n", 1)[1].split("```", 1)[0]
    arrows = []
    for line in diagram.splitlines():
        if "-->" in line:
            arrows.append(tuple(s.strip().split("[")[0] for s in line.split("-->")))
    nodes = {v for pair in arrows for v in pair}
    parents = {v: {u for u, w in arrows if w == v} for v in nodes}
    ancestors = {}
    while len(ancestors) < len(nodes):
        ready = [v for v in nodes - ancestors.keys() if parents[v] <= ancestors.keys()]
        assert ready, "dependency cycle"
        for v in ready:
            ancestors[v] = parents[v].union(*(ancestors[u] for u in parents[v]))
    assert {"A2", "Edit", "Core", "Root", "Joint", "Profile", "Example", "Lower"} <= ancestors["Sharp"]
    assert "Sharp" not in ancestors["A1I"] and "A1I" not in ancestors["Sharp"]
    assert {"Sharp", "A1I"} <= parents["Betti"]
    print("Local targets", len(local), "DAG nodes", len(nodes), "arrows", len(arrows))


def check_recovery():
    trials = 0
    for j in range(2, 102):
        d = Q(1, j)
        bound = (d+d*(2+d**3))/(1-d**3)**2
        for delta_d, delta_q, loss in product((-1, 0, 1), repeat=3):
            lifted = d + delta_d*d**4
            assert lifted > 0
            old = loss/d**2
            new = (loss-delta_q*d**3)/lifted**2
            assert abs(new-old) <= bound
            trials += 1
    print("Signed diagonal perturbations", trials)


def check_cuts():
    """Stress the geometric bookkeeping even for arbitrary role assignments.

    Units here are counts, before dividing vertices by n and pairs by n^2.
    The removed set comprises all switched and residual labels. This tests
    the mass estimates independent of how that set was selected.
    """
    n = 5
    labels = range(n)
    edges = list(combinations(labels, 2))
    triangles = [set(combinations(triple, 2)) for triple in combinations(labels, 3)]
    old = {0, 1}
    target = {e for e in edges if (e[0] in old) != (e[1] in old)}
    assignments = []
    for roles in product(range(3), repeat=n):
        a, b, z = [{v for v in labels if roles[v] == r} for r in range(3)]
        if not a or not b or len(z)*2 > n:
            continue
        removed = z | (old ^ a)
        cut = {e for e in edges if (e[0] in a) != (e[1] in a)}
        ab = {e for e in cut if b.intersection(e)}
        bz = {e for e in edges if b.intersection(e) and z.intersection(e)}
        assignments.append((a, b, z, removed, cut, ab, bz))
    cases = 0
    for mask in range(1 << len(edges)):
        graph = {e for i, e in enumerate(edges) if mask >> i & 1}
        if any(tri <= graph for tri in triangles):
            continue
        E = len(target ^ graph)
        for a, b, z, removed, cut, ab, bz in assignments:
            if any(set(e) <= a or set(e) <= b for e in graph):
                continue
            h = abs(len(a) - len(old))
            D = len(ab - graph)
            assert h <= len(removed)
            assert D <= E + n*len(removed)
            # Y counts missing A-B and A-residual pairs in whole units.
            Y = D + len((cut - ab) - graph)
            same_b = len(bz & graph)
            assert len(graph ^ cut) <= Y + same_b + Q(len(z)**2, 2)
            # Flip exactly h vertices to correct the size of A.
            moves = sorted(a if len(a) > len(old) else set(labels)-a)[:h]
            corrected = a ^ set(moves)
            fixed = {e for e in edges if (e[0] in corrected) != (e[1] in corrected)}
            assert len(corrected) == len(old)
            assert len(fixed ^ cut) == h*(n-h)
            assert len(graph ^ fixed) <= len(graph ^ cut) + h*(n-h)
            cases += 1
    assert cases > 0
    print("Five-vertex cut and reassignment checks", cases)


def check_interface():
    trials = 0
    for i, j, k in product(range(9), repeat=3):
        D, t, m = Q(i, 64), Q(j, 64), Q(k, 16)
        T = D+t
        Y = (D+t*m)/(1+t)**2
        assert 0 <= Y <= T
        assert -T*T+Y*Y/2 <= 0
        assert 4*t*D <= T*T
        assert (-D*D/2-t*m*D-t*t*m*m/2)/(1+t)**4 == -Y*Y/2
        for K in (Q(469796085886, 10**12), Q(469796085887, 10**12)):
            for h in (Q(0), T, Y/K, Q(1, 100)):
                assert (1+K)*(K*h*h+Y*Y)-K*(h+Y)**2 == (K*h-Y)**2
                trials += 1
    print("Scale and square checks", trials)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    audit_graph()
    check_recovery()
    check_cuts()
    check_interface()
    print("PASS")
