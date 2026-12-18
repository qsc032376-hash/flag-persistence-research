"""Exact finite checks for the common alarm repair and prefix demotion."""
from itertools import combinations
import json
from random import Random


def norm(x, y):
    return (x, y) if x < y else (y, x)


def state_neighbors(n, edges):
    result = [0] * n
    for u, v in edges:
        result[u] |= 1 << v
        result[v] |= 1 << u
    return result


def live(edges, nbr):
    return {e for e in edges if not nbr[e[0]] & nbr[e[1]]}


def instance(n, holes, roots, root_edges):
    a = set(range(3))
    b = set(range(3, 6))
    groups = {v: (a if v in a else b) for v in a | b}
    opposite = {v: (b if contacts <= a else a) for v, contacts in roots.items() if contacts}
    original = {(u, v) for u in a for v in b} - holes
    original.update(norm(v, u) for v, contacts in roots.items() for u in contacts)
    original |= root_edges
    assert live(original, state_neighbors(n, original)) == original
    k = max(sum(v in e for e in holes) for v in a | b)
    assert 0 < k < 2
    suffix = sorted(set(combinations(range(n), 2)) - original)
    for v in opposite:
        groups[v] = opposite[v]
    group_masks = {v: sum(1 << u for u in g) for v, g in groups.items()}
    triggers = {}
    for edge in suffix:
        u, v = edge
        if u < 6 and v in groups[u]:
            triggers[edge] = (u, v)
        elif v >= 6 and u in opposite.get(v, ()):
            triggers[edge] = (v,)
        else:
            triggers[edge] = ()
    return n, original, holes, root_edges, suffix, k + 1, group_masks, triggers


def state_check(data):
    n, original, holes, _, suffix, threshold, masks, triggers = data
    count = 0
    improved = 0
    for mask in range(1 << len(suffix)):
        included = {edge for bit, edge in enumerate(suffix) if mask >> bit & 1}
        old = original | included
        nbr = state_neighbors(n, old)
        passed = {v for v, domain in masks.items() if (nbr[v] & domain).bit_count() >= threshold}
        repaired = original | holes | {e for e in included if all(v in passed for v in triggers[e])}
        new_live = live(original, state_neighbors(n, repaired))
        old_live = live(original, nbr)
        assert old_live <= new_live
        count += 1
        improved += new_live != old_live
    return dict(states=count, strict_old_survivor_inclusions=improved)


def score(n, original, suffix):
    state = set(original)
    values = [len(original)]
    for e in suffix:
        assert e not in state
        state.add(e)
        values.append(len(live(original, state_neighbors(n, state))))
    assert len(state) == n * (n - 1) // 2
    return len(original) * (len(original) + 1) // 2 + sum(values[1:]), values


def schedule_check(data, rng):
    n, original, holes, internal, suffix, threshold, masks, triggers = data
    ords = [suffix, suffix[::-1]]
    for _ in range(30):
        perm = suffix.copy()
        rng.shuffle(perm)
        ords.append(perm)
    for perm in ords:
        first, alarm = {}, {}
        state = set(original)
        internal_rewards = 0
        for j, edge in enumerate(perm, 1):
            state.add(edge)
            nbr = state_neighbors(n, state)
            internal_rewards += len(live(internal, nbr))
            for v, domain in masks.items():
                degree = (nbr[v] & domain).bit_count()
                if degree:
                    first.setdefault(v, j)
                if degree >= threshold:
                    alarm.setdefault(v, j)
        old, L = score(n, original, perm)
        promoted_order = sorted((max([j] + [alarm[v] for v in triggers[edge]]), j, edge)
                                for j, edge in enumerate(perm, 1) if edge not in holes)
        new, _ = score(n, original | holes, [edge for _, _, edge in promoted_order])
        receipt = threshold * sum(L[first[v]] - L[alarm[v]] for v in range(6))
        receipt += threshold * (n - 6) * n**2
        assert old - new <= receipt
        demoted, _ = score(n, original - internal, sorted(internal) + perm)
        assert old - demoted == len(internal) * (len(internal) + 1) // 2 + internal_rewards
    return len(ords)


def partial_check():
    """One mixed root and a retained column exceeding the promoted threshold."""
    n, z, threshold = 7, 6, 2
    sides = (set(range(3)), set(range(3, 6)))
    side_masks = [sum(1 << v for v in vertices) for vertices in sides]
    side_of = {v: s for s, vertices in enumerate(sides) for v in vertices}
    promoted = {(0, 3)}
    other_holes = {(1, 4), (2, 4)}
    original = {(x, y) for x in sides[0] for y in sides[1]} - promoted - other_holes
    original.update({(1, z), (4, z)})
    assert live(original | promoted, state_neighbors(n, original | promoted)) == original | promoted
    assert live(original | other_holes, state_neighbors(n, original | other_holes)) != original | other_holes
    touches = {v for e in promoted for v in e}
    suffix = sorted(set(combinations(range(n), 2)) - original)
    comparisons = 0
    for selector in range(1 << len(suffix)):
        seen = {edge for bit, edge in enumerate(suffix) if selector >> bit & 1}
        nbr = state_neighbors(n, original | seen)
        new = original | promoted
        for u, v in seen:
            if v == z:
                allowed = (nbr[z] & side_masks[side_of[u]]).bit_count() >= threshold
            elif side_of[u] == side_of[v]:
                allowed = all((nbr[x] & side_masks[side_of[x]]).bit_count() >= threshold
                              for x, y in [(u, v), (v, u)] if y in touches)
            else:
                allowed = True
            if allowed:
                new.add((u, v))
        assert live(original, nbr) <= live(original, state_neighbors(n, new))
        comparisons += 1
    return comparisons


if __name__ == "__main__":
    rng = Random(78413)
    cases = [instance(7, {(0, 3), (1, 4)}, {6: {3}}, set()),
             instance(8, {(0, 3)}, {6: {1}, 7: {2}}, {(6, 7)})]
    print(json.dumps(dict(full=[dict(**state_check(data), schedules=schedule_check(data, rng))
                                for data in cases], partial_mixed_states=partial_check()), indent=2))
