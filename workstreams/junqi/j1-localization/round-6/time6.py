"""Finite analogues with strict survival and baseline h^2/2."""
from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb


def rectangle(r):
    a, b, c, e = 2*r, 16*r, r, 7*r
    p, q = a+c, b+e
    h = p*q-a*e
    lo = (comb(h+1, 2) + p*b*comb(e, 2) + c*comb(e, 3)
          + e*(a*b*b+c*comb(b, 2)) + a*b*comb(c, 2) + a*comb(b, 3))
    up = comb(p*q+1, 2)+q*comb(p, 3)+p*comb(q, 3)
    return lo-up


# Two polynomials of degree <=4.
assert all(2*rectangle(r) == r*r*(79*r*r+753*r-80) for r in range(1, 6))
assert F(79, 2*26**4) == F(79, 913952)
h = F(1, 16)
ranked = h*h/2 + h/6
first = h*h/2 + h*(F(1, 4)-h)
assert first == F(7, 512) and ranked == F(19, 1536)
assert first-ranked == F(1, 768)
B = F("0.043727294221441")
assert 8*B/(1-8*B) > F(".538031726673")
assert 4*B-F(".17382") > F(".001089")
assert B-F(25, 121)**2/2-F(1, 48) > F(".001")
price = F(".92")
assert F(3, 32)-price/12+price**2/32 < B-F(".00019")
print("Disconnected and connected ranked controls, slopes and matching price OK")


def pair(i, j):
    return (i, j) if i < j else (j, i)


V = range(5)
K = set(combinations(V, 2))
cross = sorted((i, j) for i, j in K if i < 2 <= j)
legs = {e: [(pair(e[0], w), pair(e[1], w)) for w in V if w not in e] for e in K}


def direct(W, order):
    present = set(W)
    total = len(W)**2
    for e in order:
        present.add(e)
        total += 2*sum(not any(i in present and j in present for i, j in legs[g])
                       for g in W)
    return total


def check(W, holes, order):
    b = dict.fromkeys(W, 0)
    b.update({e: k+1 for k, e in enumerate(order)})
    D = {g: min(max(b[i], b[j]) for i, j in legs[g]) for g in W}
    T = {x: max((D[g] for g in W if x in g), default=0) for x in V}
    U = {e: max(map(T.get, e)) for e in order}
    rank = {x: (T[x], x) for x in V}
    n = {g: min(map(rank.get, g)) for g in W}
    m = {e: max(map(rank.get, e)) for e in order}
    ds = list(D.values())
    alive = [sum(t < v for v in ds) for t in range(len(order)+1)]
    q = len(W)**2+2*sum(alive[1:])
    assert q == direct(W, order)
    Z = sum(m[e] < n[g] for g in W for e in order)
    debit = Z-sum(alive[U[e]] for e in order)
    advance = sum(alive[b[e]]-alive[U[e]] for e in order)
    assert advance == sum((b[e] < t)-(U[e] < t) for t in ds for e in order)
    assert debit == sum((m[e] < n[g])-(U[e] < D[g]) for g in W for e in order)
    assert debit >= 0 and q-len(W)**2-2*Z == 2*(advance-debit)
    overlaps = 0
    for F0, omit in [(holes, set()), (holes, {min(W)}), ({min(holes)}, set())]:
        external = set(order)-F0
        deadline = {g: 0 if g in omit else D[g] for g in W}
        moved = {}
        for e in external:
            times = [deadline[g] for i, j in legs[e] for g, f in ((i, j), (j, i))
                     if g in W and f in F0]
            overlaps += int(sum(t > b[e] for t in times) >= 2)
            moved[e] = max([b[e]]+times)
        after = direct(W | F0, sorted(external, key=lambda e: (moved[e], e)))
        demand = len(F0)**2+2*sum(len(W)-alive[b[f]] for f in F0)
        discard = sum(deadline[g] <= b[e] < D[g] for e in external for g in W)
        loss = sum(b[e] < deadline[g] <= moved[e] for e in external for g in W)
        assert after-q >= demand-2*(discard+loss)
        if F0 != holes or omit:
            continue
        for t in set(ds):
            live = {g for g in W if t <= D[g]}
            active = set().union(*live)
            delta = sum(b[e] < t <= moved[e] for e in external)
            assert delta == sum(b[e] < t and bool(active.intersection(e)) for e in external)
            missing = {f for f in holes if t <= b[f]}
            fee = 0
            for y in V:
                rows = {x for x in active-{y} if pair(x, y) in external and b[pair(x, y)] < t}
                cols = {z for g in live for z in g if any(x in g and x != z for x in rows)}
                assert all(pair(y, z) in missing for z in cols)
                fee += (1 if y in active else 2)*max(len(rows)-len(cols), 0)
            assert 2*(delta-len(missing)) <= fee
    return overlaps, int(any(b[e] > U[e] for e in order))


count = hits = late = 0
for size in (3, 4, 5):
    for orig in combinations(cross, size):
        W = set(orig)
        for seq in permutations(sorted(K-W)):
            collision, delayed = check(W, set(cross)-W, seq)
            count += 1
            hits += collision
            late += delayed
assert count == 112320 and hits and late
print("K(2,3) masks 3..5 originals", count, "orders", count*3, "promotions")
print("Multi-witness events", hits, "histories with late pairs", late)
print("Signed clocks, tied horizons, clipped deadlines and live Hall fees OK")
