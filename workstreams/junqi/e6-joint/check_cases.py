"""Independent examples for the repaired ledgers and the root debit."""
from bisect import bisect_right
from collections import Counter
from fractions import Fraction as F
import gzip
from functools import cache
from itertools import combinations, permutations
from pathlib import Path
import sys

from verify import S, axes

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from verify_cut_moments import triangle_free_graphs

assert __debug__


@cache
def read(focus):
    key = 'focus' if focus else 'global'
    grid = axes(focus)
    tape = gzip.decompress((HERE/(key+'.codes.gz')).read_bytes())
    return grid, tape


def locate(row, focus):
    grid, tape = read(focus)
    idx = 0
    indices = []
    for endpoints, v in zip(grid.values(), row, strict=True):
        i = min(bisect_right(endpoints, S*v)-1, len(endpoints)-2)
        assert 0 <= i and endpoints[i] <= S*v <= endpoints[i+1]
        idx = idx*(len(endpoints)-1)+i
        indices.append(i)
    return idx, indices, chr(tape[idx])


def examples():
    # Five-cycle classes E, T1, Y0, X0, T2. Retained sides are (T1,X0),(T2,Y0).
    e = F('.013421174')
    t = F('.0721116577')
    x = (1-e)/2
    sizes = (e,t,x-t,x-t,t)
    deg = [sizes[j-1]+sizes[(j+1)%5] for j in range(5)]
    h = sum(v*d for v, d in zip(sizes, deg))/2
    sigma = h-sum(v*d*d for v, d in zip(sizes, deg))
    assert e*t == min(sizes[j]*sizes[j-1] for j in range(5))
    assert t/x < F('.16') and 1-t/x > F('.16')
    # Removing E first is legal in the maximum cut missing the E,T2 adjacency.
    for focus, answer in [(True, 'C'), (False, '?')]:
        cell = locate((h, sigma, e, 0, t*t, 1), focus)
        assert cell[2] == answer
        print('pentagon', 'focus' if focus else 'global', cell)
    # Two disjoint patches. Removing all affected rows gives D=0, kappa=0.
    k = F('.000847592')/F('.0049')
    a, b = F('.02'), F('.0049')/k
    assert F('.08') < k < F('.25')
    h = F(1, 4)-a/4-b*k
    sigma = F(1, 4)-h-a/16-b*k*k-(a*a+(4*k*b)**2)/4
    assert (h, sigma) == (F('.2401'), F('.007606368'))
    for focus in (True, False):
        cell = locate((h, sigma, a+b, a+b, 0, 0), focus)
        assert cell[2] == '?'
        print('two patches', 'focus' if focus else 'global', cell)


def peeled(adj, edges):
    n = len(adj)
    # Fix the last vertex in B, and use a deterministic rule at ties.
    def crossing(mask):
        return sum((adj[u] & ~mask).bit_count() for u in range(n) if mask >> u & 1)

    best = max(range(1 << (n-1)), key=crossing)
    parts = [[u for u in range(n) if (best >> u & 1) == side] for side in (0,1)]
    while all(parts):
        candidate = None
        for j, side in enumerate(parts):
            other = parts[1-j]
            for u in side:
                if 25*sum(adj[u] >> v & 1 for v in other) < 21*len(other):
                    candidate = j,u
        if candidate is None:
            break
        parts[candidate[0]].remove(candidate[1])
    if not all(parts):
        parts = [[], []]
    x, y = sorted(parts, key=len)
    exc = set(range(n)).difference(x, y)
    assert not any(adj[u] >> v & 1 for group in (x, y) for u in group for v in group)
    d = k2 = 0
    for u in x:
        for v in y:
            d += 1-(adj[u] >> v & 1)
            k2 += sum((adj[u] & adj[v]) >> z & 1 for z in exc)**2
    e = len(exc)
    sigma = n*edges-sum(t.bit_count()**2 for t in adj)
    return (F(edges,n*n), F(sigma,n**3), F(e,n), F(len(y)-len(x),n),
            F(d,n*n), F(k2,e*e*d or 1))


def small():
    hist = Counter()
    for n in range(1, 7):
        for adj, edges in triangle_free_graphs(n):
            h = F(edges, n*n)
            if F('.1945') <= h <= F('.249935'):
                hist[locate(peeled(adj, edges), False)[2]] += 1
    assert set(hist) <= set('CLS?')
    print('labeled triangle-free prefixes through order six in global density range', hist)


def single_root():
    count = with_mixed_missing = 0
    for x, y in ((1, 3), (2, 2), (2, 3), (3, 3)):
        for mask in range(1 << (x*y)):
            cross = [(i, x+j) for i in range(x) for j in range(y)]
            pairs = {pair for i, pair in enumerate(cross) if mask >> i & 1}
            for contacts in range(1 << (x+y)):
                hit = [contacts >> i & 1 for i in range(x+y)]
                if any(hit[i] and hit[j] for i, j in pairs):
                    continue
                p, q = sum(hit[:x]), sum(hit[x:])
                c, d = len(pairs), x*y-len(pairs)
                L = sum(hit[i]+hit[j] for i,j in cross if (i,j) not in pairs)
                actual = sum(hit[i]+hit[j]+((i,j) in pairs) == 1
                             for i,j in combinations(range(x+y), 2))
                assert actual == c+(x-y)*(p-q)-p*p-q*q+2*L-2*p*q
                assert 2*p*q <= L <= d+p*q
                count += 1
                with_mixed_missing += L > 2*p*q
    assert with_mixed_missing
    print('single-root triple decompositions', count,
          'with one-contact holes', with_mixed_missing)


def debit():
    count = 0
    for x, y in ((1, 3), (2, 2), (2, 3), (3, 3)):
        for mask in range(1 << (x*y)):
            pairs = [(i, x+j) for i in range(x) for j in range(y)
                     if mask >> (i*y+j) & 1]
            c = len(pairs)
            for perm in permutations(range(x+y)):
                touched = set()
                cost = 0
                for i in perm:
                    touched.add(i)
                    cost += sum(u in touched and v in touched for u,v in pairs)
                # Post-contact sums dominate the continuous lower integral.
                assert 2*y*cost >= c*c
                count += 1
    print('all single-root post-contact sums on four rectangle sizes', count)


if __name__ == '__main__':
    examples()
    small()
    single_root()
    debit()
