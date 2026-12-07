"""Independent census and checks for the unrestricted 12-vertex certificate."""

import argparse
import csv
import io
import json
import subprocess
import tempfile
from collections import Counter
from functools import cache
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / 'n12'


def vertices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def decode(code):
    assert len(code) == 12 and code[0] == 'K' and all(63 <= ord(c) <= 126 for c in code)
    n = ord(code[0]) - 63
    bits = ''.join(f'{ord(c)-63:06b}' for c in code[1:])
    rows = [0]*n
    j = 0
    for v in range(n):
        for u in range(v):
            if bits[j] == '1':
                rows[v] |= 1 << u
                rows[u] |= 1 << v
            j += 1
    return tuple(rows)


def canonical(rows):
    """Individualization/refinement. Only actual transpositions suppress branches."""
    n = len(rows)
    def visit(parts):
        while True:
            refined = []
            for group in parts:
                buckets = {}
                for v in vertices(group):
                    signature = tuple((rows[v] & cell).bit_count() for cell in parts)
                    buckets[signature] = buckets.get(signature, 0) | 1 << v
                refined.extend(buckets[s] for s in sorted(buckets))
            if refined == parts:
                break
            parts = refined
        choices = [(p.bit_count(), i) for i, p in enumerate(parts) if p & (p-1)]
        if not choices:
            order = [p.bit_length()-1 for p in parts]
            return tuple(sum(1 << j for j, w in enumerate(order) if rows[v] >> w & 1)
                         for v in order)
        _, i = min(choices)
        answers, representatives = [], []
        for v in vertices(parts[i]):
            if any(not ((rows[u] ^ rows[v]) & ~((1 << u) | (1 << v))) for u in representatives):
                continue
            representatives.append(v)
            split = [1 << v, parts[i] ^ (1 << v)]
            answers.append(visit(parts[:i] + split + parts[i+1:]))
        return min(answers)
    return visit([(1 << n)-1])


def connected(rows):
    seen, todo = 1, 1
    while todo:
        v = (todo & -todo).bit_length()-1
        todo &= todo-1
        more = rows[v] & ~seen
        seen |= more
        todo |= more
    return seen == (1 << len(rows))-1


def split_size(graph):
    colors = [0]*len(graph)
    colors[0] = 1
    stack = [0]
    while stack:
        v = stack.pop()
        for w in vertices(graph[v]):
            if colors[w] == colors[v]:
                return 0
            if not colors[w]:
                colors[w] = -colors[v]
                stack.append(w)
    assert all(colors)
    return min(colors.count(1), colors.count(-1))


def census(codes):
    floors = {12: 28}
    for n in range(12, 1, -1):
        floors[n-1] = floors[n] - 2*floors[n]//n
    level = {(0,)}
    for n in range(2, 13):
        following = set()
        for rows in level:
            degrees = [r.bit_count() for r in rows]
            m = sum(degrees)//2
            for subset in range(1 << (n-1)):
                d = subset.bit_count()
                if m+d < floors[n] or (n == 12 and m+d > 34):
                    continue
                if any(d > old + ((subset >> i) & 1) for i, old in enumerate(degrees)):
                    continue
                if any(rows[v] & subset for v in vertices(subset)):
                    continue
                extra = 1 << (n-1)
                child = tuple(r | (extra if subset >> i & 1 else 0) for i, r in enumerate(rows))
                following.add(canonical(child + (subset,)))
        level = following
    level = {g for g in level if connected(g)}
    supplied = {canonical(decode(code)) for code in codes}
    assert len(supplied) == len(codes) and supplied == level
    print('Independent augmentation census:', sorted(Counter(sum(r.bit_count() for r in g)//2
                                                             for g in level).items()))


@cache
def partitions(n, minimum=1):
    if n == 0:
        return [()]
    return [(k,) + rest for k in range(minimum, n+1) for rest in partitions(n-k, k)]


def prefix_bound(rows):
    """Enumerate vertex partitions by size instead of using the solver's knapsack."""
    n = len(rows)
    dense = [0]*(n+1)
    inside = [0]*(1 << n)
    for s in range(1, 1 << n):
        bit = s & -s
        rest = s ^ bit
        inside[s] = inside[rest] + (rows[bit.bit_length()-1] & rest).bit_count()
        size = s.bit_count()
        dense[size] = max(dense[size], inside[s])
    by_rank = [0]*n
    for sizes in partitions(n):
        r = n-len(sizes)
        by_rank[r] = max(by_rank[r], sum(dense[s] for s in sizes))
    return sum(m - next(r for r, cap in enumerate(by_rank) if cap >= m)
               for m in range(1, inside[-1]+1))


def boundary_layers():
    from verify_bipartite import layer_upper, one_hole, restricted
    upper = [0] + [m - next(s for s in range(2, 13) if s*s//4 >= m) + 1
                   for m in range(1, 37)]
    upper.extend(layer_upper(12, m) for m in range(37, 67))
    assert upper == list(map(int, (DATA/'envelope.txt').read_text().split()))
    small = max(sum(upper[:h+1])+sum(min(b, h-11) for b in upper[h+1:])
                for h in range(11, 28))
    assert small == 518
    assert one_hole() == restricted(6, 6) == 519
    assert restricted(5, 7) == 520
    print('Boundary layers: h<=27 at most 518; K(6,6)-e and K(6,6) at most 519.')


def witness():
    from verify_bipartite import components
    from verify_transfer import barcode
    data = json.loads((DATA/'witness.json').read_text())
    n = data['n']
    a, b = data['bipartition']
    order = [tuple(e) for e in data['edge_order']]
    assert n == 12 and sorted(a+b) == list(range(n)) and (len(a), len(b)) == (5, 7)
    assert len(order) == 66 and set(order) == set(combinations(range(n), 2))
    cross = {tuple(sorted((u, v))) for u in a for v in b}
    assert set(order[:35]) == cross
    graph, betti = set(), []
    for i, e in enumerate(order, 1):
        graph.add(e)
        # Only for the prefix use the component routine on all vertices.
        if i <= 35:
            value = i-n+components(range(n), graph)
        else:
            value = (components(a, graph)-1)*(components(b, graph)-1)
        betti.append(value)
    assert betti == data['betti_after_each_edge'] and sum(betti) == data['total'] == 520
    bars = [tuple(pair) for pair in data['barcode_GF2_GF3_half_open']]
    assert len(bars) == 24 and sum(d-b for b, d in bars) == 520
    for p in (2, 3):
        assert sorted(barcode(n, order, p)) == bars
    print('Attainment: all 66 edge stages, total 520 over every field; 24 bars over GF(2), GF(3).')


def read_ledger():
    codes = (DATA/'prefixes.g6').read_text().splitlines()
    with (DATA/'certificates.csv').open() as f:
        rows = list(csv.DictReader(f))
    assert codes == sorted(set(codes)) and [r['graph6'] for r in rows] == codes
    assert len(codes) == 946
    census(codes)
    for row in rows:
        graph = decode(row['graph6'])
        assert int(row['h']) == sum(r.bit_count() for r in graph)//2
        assert int(row['smaller_side_or_zero']) == split_size(graph)
        assert int(row['prefix_upper']) == prefix_bound(graph)
        assert 0 <= int(row['quotient_upper']) <= int(row['ceiling']) == 519
    with (DATA/'unresolved.csv').open() as f:
        assert not list(csv.DictReader(f))
    return rows


def replay(executable, ledger, mode):
    output = subprocess.run([executable, DATA/'prefixes.g6', DATA/'envelope.txt'],
                            check=True, capture_output=True, text=True)
    records = list(csv.DictReader(io.StringIO(output.stdout)))
    assert len(records) == len(ledger)
    for record, cert in zip(records, ledger):
        for name in ('graph6', 'h', 'prefix_upper'):
            assert record[name] == cert[name]
        claimed = cert['ceiling' if mode == 'labeled' else 'quotient_upper']
        assert 0 <= int(record['upper']) == int(claimed) <= 519, record
        for counter in ('expanded', 'generated'):
            assert record[counter] == cert[f'{mode}_{counter}'], (record, counter)
    total = sum(int(r['generated']) for r in records)
    print(f'{mode}: {len(records)} class certificates, {total} legal children inspected.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--labeled-solver', type=Path, help='precompiled standard C++17 executable')
    parser.add_argument('--quotient-solver', type=Path, help='also replay the nauty-enabled search')
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit('Run without -O so all certificate checks execute.')
    witness()
    boundary_layers()
    ledger = read_ledger()
    with tempfile.TemporaryDirectory() as temp:
        solver = args.labeled_solver
        if solver is None:
            solver = Path(temp)/'labeled'
            subprocess.run(['c++', '-std=c++17', '-O3', HERE/'search_n12.cpp', '-o', solver],
                           check=True)
        replay(solver.resolve(), ledger, 'labeled')
    if args.quotient_solver:
        replay(args.quotient_solver.resolve(), ledger, 'quotient')
    print('M_12 = 520 over every field. Unresolved prefix classes: 0.')


if __name__ == '__main__':
    main()
