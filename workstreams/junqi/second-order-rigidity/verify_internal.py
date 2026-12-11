"""Directly replay the signed internal-original identity on all four-vertex orders."""
from itertools import combinations, permutations


def live(originals, present, n):
    return {edge for edge in originals & present
            if all(z in edge or tuple(sorted((edge[0], z))) not in present
                   or tuple(sorted((edge[1], z))) not in present for z in range(n))}


def trajectory(order, original, n):
    graph = set()
    states = []
    for edge in order:
        graph.add(edge)
        states.append(live(original, graph, n))
    return states


def check(order, length, part, n):
    originals = set(order[:length])
    internal = {e for e in originals if ((e[0] in part) == (e[1] in part))}
    core = originals - internal
    suffix = list(order[length:])
    replay = [e for e in order[:length] if e in core] + suffix + sorted(internal)
    states = trajectory(order, originals, n)
    other = trajectory(replay, core, n)
    actual = sum(map(len, states))-sum(map(len, other))
    rank = {e: j for j, e in enumerate(suffix, 1)}
    i,c = len(internal),len(core)
    signed = c*i+i*(i+1)//2
    signed += sum(len(st & internal) for st in states[length:])
    for edge in core:
        d0 = next((j+1 for j,st in enumerate(other[c:c+len(suffix)]) if edge not in st),
                  len(suffix)+1)
        candidates = []
        for f in internal:
            end = set(edge) ^ set(f)
            if len(end) == 2:
                candidates.append(rank[tuple(sorted(end))])
        signed -= max(0,d0-min(candidates, default=len(suffix)+1))
    signed -= sum(map(len, other[c+len(suffix):]))
    assert signed == actual
    return signed


def main():
    n = 4
    edges = tuple(combinations(range(n), 2))
    checks = 0
    for order in permutations(edges):
        for length in range(len(edges)+1):
            originals = set(order[:length])
            if live(originals, originals, n) != originals:
                break
            # Fix vertex 0 on the first side and omit the unseparated cut.
            for mask in range(2**(n-1)-1):
                side = {0} | {v for v in range(1,n) if mask >> (v-1) & 1}
                check(order, length, side, n)
                checks += 1
    print(f'{checks} order-prefix-cut triples verify the signed identity.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    main()
