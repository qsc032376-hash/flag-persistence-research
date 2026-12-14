#!/usr/bin/env python3
"""Independent checks for the Jiamin Gu n=7,8,9 replay artifacts.

This script checks the reported edge orders and Betti profiles by exact
matrix-rank computations over GF(2) and GF(3), checks that each order is a
permutation of all edges, checks the reported spanning complete bipartite
stage, and (for normal-form logs) checks that the switch stage has a
connected triangle-free prefix followed by triangle-creating insertions.

It does not re-run the optimisation.  Maximality is certified by replay.cpp;
this script is an independent consistency check of the recorded witnesses.
"""
from pathlib import Path
import sys

EXPECTED = {7: 37, 8: 74, 9: 134}


def edges_of(n):
    return [(u, v) for u in range(n) for v in range(u + 1, n)]


def graph_from_prefix(n, order_pairs, h):
    return set(order_pairs[:h])


def adjacency(n, edges):
    adj = [0] * n
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    return adj


def components(n, edges):
    adj = adjacency(n, edges)
    seen = 0
    c = 0
    stack = []
    for s in range(n):
        if (seen >> s) & 1:
            continue
        c += 1
        stack.append(s)
        seen |= 1 << s
        while stack:
            v = stack.pop()
            nb = adj[v] & ~seen
            while nb:
                b = nb & -nb
                w = b.bit_length() - 1
                seen |= b
                stack.append(w)
                nb ^= b
    return c


def rank_mod(columns, p):
    """Rank of a list of sparse columns over GF(p).  Each column is dict row->coef."""
    basis = {}
    rank = 0
    for col in columns:
        vec = {k: v % p for k, v in col.items() if v % p}
        while vec:
            piv = min(vec)
            coeff = vec[piv] % p
            if coeff != 1:
                inv = pow(coeff, -1, p)
                vec = {k: (v * inv) % p for k, v in vec.items()}
            if piv in basis:
                b = basis[piv]
                for k, v in b.items():
                    nv = (vec.get(k, 0) - v) % p
                    if nv:
                        vec[k] = nv
                    elif k in vec:
                        del vec[k]
            else:
                basis[piv] = vec
                rank += 1
                break
    return rank


def beta1(n, edges, p):
    """Exact first Betti number of the clique complex over GF(p)."""
    eidx = {e: i for i, e in enumerate(edges_of(n))}
    eset = set(edges)
    m = len(eset)
    c = components(n, eset)
    cols = []
    for u in range(n):
        for v in range(u + 1, n):
            if (u, v) not in eset:
                continue
            for w in range(v + 1, n):
                if (u, w) not in eset or (v, w) not in eset:
                    continue
                # oriented boundary [uv] - [uw] + [vw]
                cols.append({
                    eidx[(u, v)]: 1,
                    eidx[(u, w)]: -1,
                    eidx[(v, w)]: 1,
                })
    r2 = rank_mod(cols, p)
    return m - n + c - r2


def is_connected(n, edges):
    return components(n, edges) == 1


def triangle_free(n, edges):
    adj = adjacency(n, edges)
    for u, v in edges:
        if adj[u] & adj[v]:
            # a common neighbour of adjacent u,v gives a triangle
            return False
    return True


def creates_triangle(n, edges, new_edge):
    adj = adjacency(n, edges)
    u, v = new_edge
    return bool(adj[u] & adj[v])


def first_complete_bipartite(n, order_pairs):
    """Return (stage, p, parts) for the first spanning complete bipartite graph."""
    all_vertices = (1 << n) - 1
    for stage in range(1, len(order_pairs) + 1):
        eset = set(order_pairs[:stage])
        for mask in range(1, (1 << n) - 1):
            a = mask
            b = all_vertices ^ mask
            if a.bit_count() > b.bit_count():
                continue
            ok = True
            for u in range(n):
                for v in range(u + 1, n):
                    want = ((a >> u) & 1) != ((a >> v) & 1)
                    if want != ((u, v) in eset):
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                return stage, a.bit_count(), (a, b)
    return None


def parse_blocks(text):
    blocks = []
    cur = []
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("=== "):
            if cur:
                blocks.append(cur)
            cur = []
            continue
        if line:
            cur.append(line)
    if cur:
        blocks.append(cur)
    return blocks


def parse_block(lines):
    d = {"ORDER": [], "BETA": [], "raw": lines}
    for line in lines:
        parts = line.split(",")
        key = parts[0]
        if key == "M":
            d["M_n"] = int(parts[1])
            d["M"] = int(parts[2])
        elif key == "MODE":
            d["mode"] = parts[1]
        elif key == "STATES":
            d["states"] = int(parts[1])
        elif key == "TIME_MS":
            d["time_ms"] = int(parts[1])
        elif key == "SWITCH_STAGE":
            d["switch"] = int(parts[1])
        elif key == "ORDER":
            d["ORDER"] = [tuple(map(int, s.split("-"))) for s in parts[1:]]
        elif key == "BETA":
            d["BETA"] = [int(s) for s in parts[1:]]
        elif key == "BIPARTITE":
            d["bip_stage"] = int(parts[1])
            d["bip_p"] = int(parts[2])
            if len(parts) > 3:
                a, b = parts[3].split("|")
                d["bip_parts"] = (a, b)
    return d


def check_block(d, label, require_mode=None):
    n = d["M_n"]
    assert d["M"] == EXPECTED[n], (label, "M mismatch", d["M"], EXPECTED[n])
    mode = d["mode"]
    if require_mode:
        assert mode == require_mode, (label, "mode", mode, require_mode)
    order = d["ORDER"]
    expected_edges = edges_of(n)
    assert len(order) == len(expected_edges), (label, "order length", len(order))
    assert set(order) == set(expected_edges), (label, "order not a permutation")
    assert len(d["BETA"]) == len(expected_edges), (label, "beta length")
    # profile over GF(2) and GF(3)
    for i, (u, v) in enumerate(order, 1):
        eset = set(order[:i])
        b2 = beta1(n, list(eset), 2)
        b3 = beta1(n, list(eset), 3)
        assert b2 == b3, (label, "field dependence at stage", i, b2, b3)
        assert b2 == d["BETA"][i - 1], (label, "beta mismatch", i, b2, d["BETA"][i - 1])
    assert sum(d["BETA"]) == d["M"], (label, "sum mismatch")
    # reported bipartite stage
    hit = first_complete_bipartite(n, order)
    if hit is None:
        assert d.get("bip_stage", -1) == -1, (label, "unexpected bipartite")
    else:
        stage, p, (a, b) = hit
        assert d["bip_stage"] == stage, (label, "bip stage", d["bip_stage"], stage)
        assert d["bip_p"] == p, (label, "bip p", d["bip_p"], p)
        # compare partitions up to order
        got_sets = (frozenset(int(ch) for ch in d["bip_parts"][0]),
                    frozenset(int(ch) for ch in d["bip_parts"][1]))
        want_sets = (frozenset(v for v in range(n) if (a >> v) & 1),
                     frozenset(v for v in range(n) if (b >> v) & 1))
        assert got_sets == want_sets, (label, "bip parts")
    # normal-form structural check
    sw = d.get("switch", -1)
    if mode == "normal":
        assert 0 < sw < len(order), (label, "switch stage", sw)
        prefix = order[:sw]
        assert triangle_free(n, prefix), (label, "prefix not triangle-free")
        assert is_connected(n, prefix), (label, "prefix not connected")
        cur = set(prefix)
        for j in range(sw, len(order)):
            e = order[j]
            assert creates_triangle(n, cur, e), (label, "suffix insertion not legal", j + 1)
            cur.add(e)
    elif sw != -1:
        raise AssertionError((label, "labeled/full witness has switch", sw))
    print(f"{label}: n={n} mode={mode} M={d['M']} states={d.get('states')} "
          f"time_ms={d.get('time_ms')} bipartite={hit and hit[:2]} OK")


def main():
    here = Path(__file__).resolve().parent
    primary = [
        ("log_n7.txt", "labeled"),
        ("log_n8.txt", "labeled"),
        ("log_n9.txt", "normal"),
    ]
    for fname, mode in primary:
        path = here / fname
        if not path.exists():
            print("missing", path, file=sys.stderr)
            sys.exit(1)
        blocks = parse_blocks(path.read_text(encoding="utf-8"))
        assert len(blocks) == 1, (fname, "expected one block")
        check_block(parse_block(blocks[0]), fname, mode)
    cross = here / "crosscheck.txt"
    if cross.exists():
        blocks = parse_blocks(cross.read_text(encoding="utf-8"))
        assert blocks, "empty crosscheck"
        for i, lines in enumerate(blocks, 1):
            check_block(parse_block(lines), f"crosscheck#{i}")
    print("All witness and profile checks passed over GF(2) and GF(3).")


if __name__ == "__main__":
    main()
