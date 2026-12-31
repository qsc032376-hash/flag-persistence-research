#!/usr/bin/env python3
"""Exact regressions for H52. No search output is used as a continuum proof."""
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations, permutations, product


@dataclass(frozen=True)
class Quad:
    """x + y sqrt(2)."""
    x: Q = Q(0)
    y: Q = Q(0)

    def __add__(self, other):
        other = lift(other)
        return Quad(self.x + other.x, self.y + other.y)

    __radd__ = __add__

    def __neg__(self):
        return Quad(-self.x, -self.y)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        other = lift(other)
        return Quad(self.x * other.x + 2 * self.y * other.y,
                    self.x * other.y + self.y * other.x)

    __rmul__ = __mul__

    def __pow__(self, k):
        assert type(k) is int and k >= 0
        return Quad(1) if k == 0 else self * self ** (k - 1)

    def positive(self):
        if self.y == 0:
            return self.x > 0
        if self.y > 0:
            return self.x >= 0 or 2 * self.y ** 2 > self.x ** 2
        return self.x > 0 and self.x ** 2 > 2 * self.y ** 2


def lift(n):
    assert isinstance(n, (Quad, Q, int))
    return n if isinstance(n, Quad) else Quad(Q(n))


def trial():
    half = Q(1, 2)
    b = Quad(0, Q(1, 4))
    a = half - b
    h = a*a + b*b
    q = half*h*h + a*a*(b*b + 2*a*b)
    assert q == Quad(Q(1, 64))
    assert a*h + a*b*b + 3*a*a*b == b*h + a*a*(a+b) == 4*q
    x = a**3*b
    z = Q(101, 100)
    norm = (z+1)*half
    old = half*h*h*z*z + z*a*a*((z*z+1)*half*b*b + 2*a*b*z)
    new = old + x*z*z*(z-1)
    slack = q*norm**4-old
    assert slack == z*(z-1)**2*(half*q-half*a*a*b*b) + q*(z-1)**4*Q(1,16)
    assert slack.positive()
    gain = new*norm**(-4) - q
    assert (gain-Q(9,10**6)).positive() and (Q(11,10**6)-gain).positive()
    print("Two components over Q(sqrt(2))  q = 1/64, each root = 1/16")
    print("Side tilt alone strictly loses, switch alone ties")
    print("Joint normalized gain in (9/1000000,11/1000000)")


def pair(i, j):
    return min(i, j), max(i, j)


def cap(slot):
    (i, j), s = slot
    return (i + 2*j + s) % 4


def matching(graph):
    """Independent integer clone matching, including zero weights."""
    neighbors = {s: [(t, j) for t in sorted(ys) for j in range(cap(t))]
                 for s, ys in graph.items()}
    owners = {}

    def augment(s, seen):
        for t in neighbors[s]:
            if t in seen:
                continue
            seen.add(t)
            if t not in owners or augment(owners[t], seen):
                owners[t] = s
                return True
        return False

    for s in graph:
        for _ in range(cap(s)):
            augment(s, set())
    return len(owners)


def discrete(name, n, originals, masks):
    """Cell analogues use slot j = (j-1,j) and prices at integer endpoints."""
    pairs = tuple(combinations(range(n), 2))
    W = set(originals)
    E = sorted(set(pairs)-W)
    witnesses = {g: [(pair(i, k), pair(j, k)) for k in range(n)
                     if k not in g] for g in W for i, j in [g]}
    orders = directions = exchanges = extras = guarded = deficiencies = invalid = 0
    for order in permutations(E):
        orders += 1
        time = dict.fromkeys(pairs, 0)
        time.update({e: i for i, e in enumerate(order, 1)})
        death = {g: min(max(time[e], time[f]) for e, f in witnesses[g]) for g in W}
        assert min(death.values()) > 0
        ranked = sorted(W, key=lambda g: (death[g], g))
        r = {g: i for i, g in enumerate(ranked, 1)}
        p = {e: sum(d <= time[e] for d in death.values()) for e in pairs}

        def feasible(cost):
            return all(r[g] <= max(cost[e], cost[f]) for g in W for e, f in witnesses[g])

        assert feasible(p)
        for mask in masks:
            A = {i for i in range(n) if mask & (1 << i)}
            ac = {e: len(A.intersection(e)) for e in pairs}
            G = {g for g in W if ac[g] == 1}
            M = W-G
            if not G:
                continue
            chi = [sum(r[g] <= i for g in G) for i in range(len(W)+1)]
            low = [chi.index(i) for i in range(len(G)+1)]
            high = [max(j for j, q in enumerate(chi) if q == i) for i in range(len(G)+1)]
            P = {e: chi[p[e]] for e in E}
            B = dict.fromkeys(E, 0)
            a = dict.fromkeys(E, 0)
            conflicts = []
            for g in W:
                for e, f in witnesses[g]:
                    if g in M:
                        leg = max((e, f), key=lambda t: (p[t], t))
                        B[leg] = max(B[leg], r[g])
                    elif e in W or f in W:
                        leg = f if e in W else e
                        a[leg] = max(a[leg], chi[r[g]])
                    else:
                        assert (ac[e] == 1) != (ac[f] == 1)
                        conflicts.append((e, f, chi[r[g]]))
            d = {e: max(a[e], chi[B[e]]) for e in E}
            assert all(d[e] <= P[e] for e in E)
            for cross in (False, True):
                directions += 1
                side = {e for e in E if (ac[e] == 1) == cross}
                source = sorted(e for e in side if d[e] < P[e])
                graph = {(e, j): set() for e in source for j in range(d[e]+1, P[e]+1)}
                arcs = [(e, f, k) if e in side else (f, e, k) for e, f, k in conflicts]
                for e, f, k in arcs:
                    for j in range(d[e]+1, min(k, P[e])+1):
                        graph[e, j].update((f, t) for t in range(P[f]+1, k+1))
                if any(a[e] < d[e] for e in side):
                    guarded += 1
                    # Negative control. Protect the crossed originals only.
                    bad = p.copy()
                    for e in side:
                        if a[e] < P[e]:
                            bad[e] = high[a[e]]
                    for e, f, k in arcs:
                        if chi[bad[e]] < k:
                            bad[f] = max(bad[f], low[k])
                    assert all(r[g] <= max(bad[e], bad[f]) for g in G
                               for e, f in witnesses[g])
                    invalid += int(not feasible(bad))
                best = 0
                for levels in product(*(range(d[e], P[e]+1) for e in source)):
                    x = dict(zip(source, levels))
                    X = {(e, j) for e, j in graph if j > x[e]}
                    if not X:
                        continue
                    exchanges += 1
                    Y = set().union(*(graph[s] for s in X))
                    new = p.copy()
                    for e in x:
                        if x[e] < P[e]:
                            new[e] = high[x[e]]
                    for f, t in Y:
                        new[f] = max(new[f], low[t])
                    assert all(new[e] >= B[e] for e in E)
                    assert feasible(new)
                    assert Y == {(f, t) for f in E if f not in side
                                 for t in range(P[f]+1, chi[new[f]]+1)}
                    dx = sum(p[e]-new[e] for e in side)
                    dy = sum(new[e]-p[e] for e in E if e not in side)
                    xi = sum(new[e] < r[g] <= p[e] for g in M for e in E)
                    eta = sum(p[e] < r[g] <= new[e] for g in M for e in E)
                    extras += int(xi + eta > 0)
                    assert dx == len(X)+xi and dy == len(Y)+eta
                    shortage = sum(map(cap, X)) - sum(map(cap, Y))
                    best = max(best, shortage)
                    assert 3*(dy-dx) == (sum(3-cap(s) for s in Y) + 3*eta
                                           - sum(3-cap(s) for s in X) - 3*xi - shortage)
                    if not cross:
                        color = sum((ac[g] + ac[e] - 2) *
                                    ((new[e] < r[g]) - (p[e] < r[g])) for g in W for e in E)
                        aa = sum(ac[e] == 2 for e, j in X)
                        assert abs(color) >= abs(2*aa-len(X))-2*xi-eta
                assert sum(map(cap, graph))-best == matching(graph)
                deficiencies += int(best > 0)
    print(f"{name}  orders={orders} directions={directions} nonempty_switches={exchanges}"
          f" with_M_lengths={extras} deficient={deficiencies}")
    print(f"  guarded_directions={guarded} negative_control_failures_without_guards={invalid}")
    return exchanges, extras, deficiencies, invalid


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    trial()
    stats = [
        discrete("C5", 5, [(0,1), (1,2), (2,3), (3,4), (0,4)], range(1,16)),
        discrete("K22+I", 5, [(0,1), (1,2), (2,3), (0,3)], [5, 7, 3]),
        discrete("P5", 5, [(0,1), (1,2), (2,3), (3,4)], [10, 2, 5]),
    ]
    assert all(sum(column) > 0 for column in zip(*stats))
    print("Directed matching, inverse lifting, guards and signed costs checked")
