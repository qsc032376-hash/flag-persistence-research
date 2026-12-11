"""Exhaust the states of three binary rectangle examples for (5) and (6)."""
from itertools import combinations
import json


def verify(p, q, hole_rows, hole_cols):
    a = set(range(p))
    b = set(range(p, p + q))
    xside = set(range(hole_rows))
    yside = set(range(p, p + hole_cols))
    cside, uside = a - xside, b - yside
    missing = {(x, y) for x in xside for y in yside}
    original = {(x, y) for x in a for y in b} - missing
    internal = set(combinations(sorted(a), 2)) | set(combinations(sorted(b), 2))
    suffix = sorted(internal | missing)
    bit_for = {edge: 1 << j for j, edge in enumerate(suffix)}
    internal_mask = sum(bit_for[e] for e in internal)
    complete_mask = (1 << len(suffix)) - 1
    memo = {}

    def neighbors(edges):
        sets = [set() for _ in range(p + q)]
        for u, v in edges:
            sets[u].add(v)
            sets[v].add(u)
        return sets

    def live(edges, consider):
        adj = neighbors(edges)
        return {e for e in consider if adj[e[0]].isdisjoint(adj[e[1]])}

    positive = 0
    saved_max = 0
    for mask in range(complete_mask + 1):
        inserted = {e for e in suffix if mask & bit_for[e]}
        internals = inserted & internal
        present = original | inserted
        got = live(present, original)
        ref = live(original | missing | internals, original)
        assert ref <= got
        adj = neighbors(internals)
        contacts = neighbors(present)
        predicted = {(x, v) for x in xside for v in uside
                     if not adj[x] and adj[v] and adj[v] <= yside and
                     adj[v].isdisjoint(contacts[x])}
        predicted |= {(w, y) for w in cside for y in yside
                      if not adj[y] and adj[w] and adj[w] <= xside and
                      adj[w].isdisjoint(contacts[y])}
        assert predicted == got - ref
        saved = len(predicted)
        positive += bool(saved)
        saved_max = max(saved_max, saved)
        # Three separate longest-path recurrences. At a transition compare
        # the arbitrary reward, the concomitant filled-order reward, and (5).
        memo[mask] = (len(got), len(ref), saved)

    order = [0] * (complete_mask + 1)
    filled = [0] * (complete_mask + 1)
    residual = [0] * (complete_mask + 1)
    for mask in range(1, complete_mask + 1):
        got, ref, saved = memo[mask]
        options = []
        for e in suffix:
            bit = bit_for[e]
            if not mask & bit:
                continue
            prev = mask ^ bit
            base = ref if bit & internal_mask else len(original)
            difference = saved if bit & internal_mask else got - len(original)
            assert difference == got - base
            assert order[prev] + got == filled[prev] + base + residual[prev] + difference
            options.append((order[prev] + got, filled[prev] + base, residual[prev] + difference))
        order[mask], filled[mask], residual[mask] = max(options)
    return dict(sizes=[p, q, hole_rows, hole_cols], checked_states=len(memo),
                states_with_saved_credits=positive, largest_saved_set=saved_max)


if __name__ == "__main__":
    print(json.dumps([verify(*sizes) for sizes in [(2, 3, 1, 1), (3, 3, 2, 1), (3, 4, 2, 2)]],
                     indent=2))
