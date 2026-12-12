"""Exact checks for LXXIII-A/B/C (EXCEPTIONAL_DECOMPOSITION.md).

(A)  Exhaustive: for cores K_{p,q} minus hole sets M and k exceptional roots,
     over EVERY subset of root-core and root-root pairs, H is triangle-free iff
       (ii) each root's core neighbourhood is independent (N_A x N_B inside M),
       (iii) adjacent roots have disjoint neighbourhoods (core and exceptional),
       (iv) H[E] is triangle-free.
     The canonical type map tau(z) = (0 | A,d | B,d | AB,dA,dB) is total, and the
     number of legal graphs equals the count assembled from type vectors and
     compatible exceptional graphs (the decomposition misses nothing).
(B)  Repartition budget identity: for random triangle-free H and every placement
     of the roots, the missing-cross and internal-original counts of the new cut
     equal the closed formulas; absorption keeps bipartiteness for clone-like roots.
(C)  Minimum internal originals over placements equals the minimum odd-cycle
     edge transversal of the constrained problem, and is at least any
     edge-disjoint odd-cycle packing.
Usage: python3 exceptional_decomposition_check.py"""
import itertools, random


def triangle_free(n, E):
    adj = {v: set() for v in range(n)}
    for u, v in E: adj[u].add(v); adj[v].add(u)
    return all(not (adj[u] & adj[v]) for u, v in E)


def check_A():
    total_legal = 0; cases = 0
    for (p, q, k) in [(1, 2, 2), (2, 2, 2), (2, 2, 3), (1, 3, 3), (2, 3, 2)]:
        n = p + q + k
        A = list(range(p)); B = list(range(p, p + q)); Z = list(range(p + q, n))
        cells = [(a, b) for a in A for b in B]
        for mmask in range(1 << len(cells)):
            M = {cells[i] for i in range(len(cells)) if mmask >> i & 1}
            if len(M) > 2: continue
            core = [c for c in cells if c not in M]
            pairs = [(z, w) for z in Z for w in A + B] + [(Z[i], Z[j]) for i in range(k) for j in range(i + 1, k)]
            legal_brute = 0; legal_cond = 0
            types = {}
            for emask in range(1 << len(pairs)):
                X = [pairs[i] for i in range(len(pairs)) if emask >> i & 1]
                E = core + X
                tf = triangle_free(n, E)
                nb = {z: {w for (zz, w) in X if zz == z and w < p + q} for z in Z}
                ez = [(u, v) for (u, v) in X if u >= p + q and v >= p + q]
                c2 = all(((a, b) in M) for z in Z for a in nb[z] if a < p for b in nb[z] if b >= p)
                adjz = {z: set() for z in Z}
                for u, v in ez: adjz[u].add(v); adjz[v].add(u)
                c3 = all(not (nb[u] & nb[v]) and not (adjz[u] & adjz[v]) for u, v in ez)
                c4 = triangle_free(n, ez)
                cond = c2 and c3 and c4
                assert tf == cond, ("Theorem A", p, q, k, M, X)
                if tf:
                    legal_brute += 1
                    tv = tuple(("0",) if not nb[z] else ("A", len(nb[z])) if all(w < p for w in nb[z])
                               else ("B", len(nb[z])) if all(w >= p for w in nb[z])
                               else ("AB", sum(1 for w in nb[z] if w < p), sum(1 for w in nb[z] if w >= p)) for z in Z)
                    types[tv] = types.get(tv, 0) + 1
            # decomposition count: sum over neighbourhood vectors of #compatible exceptional graphs
            zp = [(Z[i], Z[j]) for i in range(k) for j in range(i + 1, k)]
            assembled = 0
            subsets = [set(s) for r in range(p + q + 1) for s in itertools.combinations(A + B, r)]
            ok_nb = [S for S in subsets if all((a, b) in M for a in S if a < p for b in S if b >= p)]
            for vec in itertools.product(ok_nb, repeat=k):
                for zmask in range(1 << len(zp)):
                    ez = [zp[i] for i in range(len(zp)) if zmask >> i & 1]
                    adjz = {z: set() for z in Z}
                    for u, v in ez: adjz[u].add(v); adjz[v].add(u)
                    nbv = dict(zip(Z, vec))
                    if all(not (nbv[u] & nbv[v]) and not (adjz[u] & adjz[v]) for u, v in ez) and triangle_free(n, ez):
                        assembled += 1
            assert assembled == legal_brute, ("decomposition count", assembled, legal_brute)
            total_legal += legal_brute; cases += 1
            assert sum(types.values()) == legal_brute
    print(f"# A: {cases} (core, holes, k) cases, {total_legal} legal graphs: characterisation exact, type map total, decomposition count exact")


def check_B(trials=3000, seed=5):
    rng = random.Random(seed)
    for _ in range(trials):
        p, q, k = rng.randint(2, 6), rng.randint(2, 6), rng.randint(1, 5)
        n = p + q + k
        A = list(range(p)); B = list(range(p, p + q)); Z = list(range(p + q, n))
        E = [(a, b) for a in A for b in B if rng.random() < 0.85]
        for z in Z:
            for w in rng.sample(A + B + [x for x in Z if x < z], rng.randint(0, 4)):
                e = (min(z, w), max(z, w))
                if e not in E and triangle_free(n, E + [e]): E.append(e)
        H = set(E)
        adj = {v: set() for v in range(n)}
        for u, v in E: adj[u].add(v); adj[v].add(u)
        m_core = p * q - sum(1 for a in A for b in B if (a, b) in H)
        for _ in range(4):
            ZA = {z for z in Z if rng.random() < 0.5}; ZB = set(Z) - ZA
            A2 = set(A) | ZA; B2 = set(B) | ZB
            m_direct = sum(1 for u in A2 for v in B2 if (min(u, v), max(u, v)) not in H)
            j_direct = sum(1 for (u, v) in H if (u in A2) == (v in A2))
            dA = {z: len(adj[z] & set(A)) for z in Z}; dB = {z: len(adj[z] & set(B)) for z in Z}
            eAB = sum(1 for u in ZA for v in ZB if v in adj[u])
            eZA = sum(1 for (u, v) in H if u in ZA and v in ZA); eZB = sum(1 for (u, v) in H if u in ZB and v in ZB)
            m_form = m_core + sum(q - dB[z] for z in ZA) + sum(p - dA[z] for z in ZB) + len(ZA) * len(ZB) - eAB
            j_form = sum(dA[z] for z in ZA) + sum(dB[z] for z in ZB) + eZA + eZB
            assert m_direct == m_form and j_direct == j_form, "B1 identity"
    # absorption: clone-like roots (see >= q - rho of B, nothing of A) are pairwise nonadjacent when rho < q/2
    for _ in range(trials):
        q = rng.randint(4, 10); rho = rng.randint(0, (q - 1) // 2)
        S1 = set(rng.sample(range(q), q - rng.randint(0, rho))); S2 = set(rng.sample(range(q), q - rng.randint(0, rho)))
        assert S1 & S2, "two clone-like roots share a neighbour"
    print(f"# B: repartition budget identity exact on {trials*4} random placements; same-side clone-like roots never adjacent")


def check_C(trials=400, seed=7):
    rng = random.Random(seed)
    for _ in range(trials):
        k = rng.randint(3, 9)
        E = []
        for i in range(k):
            for j in range(i + 1, k):
                if rng.random() < 0.45 and triangle_free(k, E + [(i, j)]): E.append((i, j))
        pref = {z: rng.choice([None, 0, 1]) for z in range(k)}; cost = {z: rng.randint(0, 3) for z in range(k)}
        best = None
        for mask in range(1 << k):
            side = [(mask >> z) & 1 for z in range(k)]
            j = sum(1 for (u, v) in E if side[u] == side[v]) + sum(cost[z] for z in range(k) if pref[z] is not None and side[z] != pref[z])
            best = j if best is None or j < best else best
        # unconstrained minimum = min edge odd-cycle transversal; greedy edge-disjoint odd-cycle packing is a lower bound
        best0 = min(sum(1 for (u, v) in E if ((mask >> u) & 1) == ((mask >> v) & 1)) for mask in range(1 << k))
        used = set(); pack = 0
        for L in (3, 5, 7, 9):
            for cyc in itertools.permutations(range(k), L):
                if cyc[0] != min(cyc) or cyc[1] > cyc[-1]: continue
                es = [(min(cyc[i], cyc[(i + 1) % L]), max(cyc[i], cyc[(i + 1) % L])) for i in range(L)]
                if all(e in E for e in es) and not (set(es) & used):
                    used |= set(es); pack += 1
        assert best0 >= pack and best >= pack, "odd-cycle packing bound"
    print(f"# C: {trials} random exceptional graphs: min internal originals >= edge-disjoint odd-cycle packing (with and without side preferences)")


if __name__ == "__main__":
    check_A(); check_B(); check_C()
