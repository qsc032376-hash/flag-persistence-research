"""Direct labelled chronology checker. No optimization, search, or local file input."""
from dataclasses import dataclass
from itertools import combinations


class Rejection(ValueError):
    """A concrete edge, support, counter, or certificate violates the specification."""


def require(ok, message):
    if not ok:
        raise Rejection(message)


def clock_increments(before, after):
    """Use event counts or exact masses (x²/2, y²/2) in a clique limit."""
    ax, by = before
    cx, dy = after
    da, db = cx-ax, dy-by
    require(min(ax, by) >= 0, "negative initial clock")
    require(min(da, db) >= 0, f"decreasing side clock, increments {da}, {db}")
    return da, db


def edges(items):
    seq = tuple(tuple(e) for e in items)
    require(all(len(e) == 2 and all(type(x) is int for x in e) and e[0] < e[1]
                for e in seq), "use distinct endpoints in increasing order")
    require(len(frozenset(seq)) == len(seq), "duplicate edge")
    return frozenset(seq)


def pairs(U):
    return frozenset(combinations(sorted(U), 2))


def support(F):
    return frozenset(x for e in F for x in e)


def activate(added, available):
    """Minimum new edges covering added labels. Forbidden pairs there are triangle-free."""
    def edge(u, v):
        return min(u, v), max(u, v)

    matching = set()
    free = set(added)
    for f in sorted(pairs(added) & available):
        if free.issuperset(f):
            matching.add(f)
            free.difference_update(f)
    require(len(free) <= 2, "forbidden triangle on new labels")
    if len(free) == 2:
        p, q = sorted(free)
        left, right = {}, {}
        for a, b in sorted(matching):
            for u, v in ((a, b), (b, a)):
                if edge(p, u) in available and edge(q, v) in available:
                    return (matching - {(a, b)}) | {edge(p, u), edge(q, v)}
            side = left if edge(p, a) in available else right
            side[a], side[b] = b, a
        for u in sorted(left):
            for v in sorted(right):
                if edge(u, v) in available:
                    return (matching - {edge(u, left[u]), edge(v, right[v])}) | {
                        edge(p, left[u]), edge(u, v), edge(q, right[v])}
    for u in sorted(free):
        f = min((e for e in available if u in e), default=None)
        require(f is not None, f"label {u} cannot be activated")
        matching.add(f)
    return matching


@dataclass(frozen=True)
class Cut:
    """Cumulative suffix counters. Supports depend on the fixed mode."""
    counts: tuple  # A-internal, B-internal, cross
    active: tuple  # actual A labels, actual B labels


@dataclass(frozen=True)
class State:
    inserted: frozenset
    missing: frozenset
    live: frozenset
    present_cut: Cut
    suffix_cut: Cut


@dataclass(frozen=True)
class Window:
    lower: int
    upper: int
    witness_score: int
    order: tuple


class Prefix:
    def __init__(self, A, B, original):
        A, B = frozenset(A), frozenset(B)
        require(A.isdisjoint(B) and all(type(x) is int for x in A | B),
                "partition needs disjoint integer labels")
        self.sides = A, B
        self.original = edges(original)
        K = pairs(A | B)
        require(self.original <= K, "unknown original endpoint")
        self.actions = K - self.original
        self.inside = pairs(A), pairs(B)
        self.cross = K - self.inside[0] - self.inside[1]
        # A third vertex gives one two-edge witness, possibly with original legs.
        self.legs = {
            e: tuple(frozenset(tuple(sorted((x, w))) for x in e)
                     for w in sorted((A | B) - set(e)))
            for e in self.original
        }
        require(all(mask & self.actions for family in self.legs.values()
                    for mask in family), "original triangle")

    def state(self, inserted=()):
        I = edges(inserted)
        require(I <= self.actions, "unknown action or repeated original")
        M = self.actions - I
        live = frozenset(e for e, family in self.legs.items()
                         if all(mask & M for mask in family))
        counts = tuple(len(I & block) for block in (*self.inside, self.cross))

        def cut(F):
            return Cut(counts, tuple(support(F & block) for block in self.inside))
        return State(I, M, live, cut(self.original | I), cut(I))

    def window(self, left, right, order=None):
        """Verify any two checkpoints. Supply an order or request a canonical lift."""
        for s in (left, right):
            require(self.state(s.inserted) == s, "endpoint disagrees with fixed prefix")
        require(left.inserted <= right.inserted,
                f"lost actions {sorted(left.inserted - right.inserted)}")
        batch = right.inserted - left.inserted
        seq = tuple(sorted(batch)) if order is None else tuple(tuple(e) for e in order)
        require(edges(seq) == batch, "order does not realize this batch")
        k = len(seq)
        rank = {f: j for j, f in enumerate(reversed(seq), 1)}
        lo = k * len(right.live)
        hi = k * len(left.live)
        score = 0
        for e in left.live:
            masks = [legs & batch for legs in self.legs[e] if not legs & right.missing]
            require(all(masks) and (not masks) == (e in right.live),
                    "inconsistent survival labels")
            hi -= len(masks)
            lo += int(bool(masks) and all(len(mask) == 2 for mask in masks))
            # First reverse prefix hitting every mask. Empty families need no cover.
            tau = max((min(rank[f] for f in mask) for mask in masks), default=0)
            score += k - tau
        require(lo <= score <= hi and
                hi - lo <= max(0, k-1) * len(left.live - right.live),
                "window envelope violated")
        return Window(lo, hi, score, seq)

    def drop_cap(self, left_live, right_live, increments):
        """Necessary test with forgotten action identities. Passing is inconclusive."""
        require(right_live <= left_live <= self.original, "non-nested live labels")
        require(len(increments) == 3 and all(type(k) is int and k >= 0
                                              for k in increments), "invalid increments")
        lost = left_live - right_live
        cap = 0
        for block, k in zip((*self.inside, self.cross), increments):
            loads = sorted((sum(bool(set(f) & set(e)) for e in lost)
                            for f in block & self.actions), reverse=True)
            require(k <= len(loads), "too many actions in a block")
            cap += sum(loads[:k])
        require(len(lost) <= cap, f"lost {len(lost)} above incident bound {cap}")
        return cap

    def chain(self, states, orders=None, complete=False):
        states = tuple(states)
        require(states and states[0] == self.state(), "start at the designated prefix")
        if complete:
            require(not states[-1].missing, "incomplete suffix")
        orders = (None,) * (len(states)-1) if orders is None else tuple(orders)
        require(len(orders) == len(states)-1, "one action list per window required")
        windows = tuple(self.window(s, t, order)
                        for s, t, order in zip(states, states[1:], orders))
        h = len(self.original)
        offset = h*(h+1)//2
        return Window(offset + sum(w.lower for w in windows),
                      offset + sum(w.upper for w in windows),
                      offset + sum(w.witness_score for w in windows),
                      tuple(f for w in windows for f in w.order))

    def lift_supports(self, cuts, *, mode="present", cross_orders=None):
        """Construct one lift of counts and supports only. The first cut is at H."""
        require(mode in ("present", "suffix"), "unknown activation convention")
        cuts = tuple(cuts)
        field = mode + "_cut"
        start = self.state()
        require(cuts and cuts[0] == getattr(start, field), "wrong initial supports")
        cross_orders = ((None,) * (len(cuts)-1) if cross_orders is None
                        else tuple(None if seq is None else tuple(tuple(e) for e in seq)
                                   for seq in cross_orders))
        require(len(cross_orders) == len(cuts)-1, "wrong number of cross lists")
        reserved = edges(f for block in cross_orders if block is not None for f in block)
        require(reserved <= self.cross & self.actions, "bad cross fills")
        states, orders = [start], []
        for prev, cur, fills in zip(cuts, cuts[1:], cross_orders):
            require(len(cur.counts) == 3 and len(cur.active) == 2 and
                    all(type(x) is int for x in cur.counts), "malformed cut")
            old = states[-1].inserted
            new = []
            increments = clock_increments(prev.counts[:2], cur.counts[:2])
            for j in (0, 1):
                U, V = prev.active[j], cur.active[j]
                require(U <= V <= self.sides[j], f"side {j} changed old labels")
                added = sorted(V - U)
                k = increments[j]
                allowed = pairs(V) & self.actions
                require(len(V) != 1, f"side {j} singleton active support")
                require(2*k >= len(added), f"side {j} too few insertions")
                require(cur.counts[j] <= len(allowed), f"side {j} over capacity")
                chosen = activate(added, allowed - old)
                require(len(chosen) <= k, f"side {j} below the edge-cover minimum")
                new.extend(sorted(chosen))
                new.extend(sorted(allowed - old - chosen)[:k-len(chosen)])
            count = cur.counts[2] - prev.counts[2]
            available = (self.cross & self.actions) - old
            require(0 <= count <= len(available), "invalid cross clock")
            block = (tuple(sorted(available - reserved)[:count]) if fills is None
                     else fills)
            require(len(block) == count and edges(block) <= available, "bad cross fills")
            new.extend(block)
            nxt = self.state(old | edges(new))
            require(getattr(nxt, field) == cur, "constructed cut mismatch")
            states.append(nxt)
            orders.append(tuple(new))
        return tuple(states), tuple(orders)
