"""Adapted from Junqi 54be840, verify_n12.py and verify_bipartite.py."""
from math import comb
from functools import cache
from collections import Counter
from pathlib import Path
import sys
here=Path(__file__).parent

def vertices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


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


@cache
def component_costs(x, y):
    """Missing edges across components, sorted by decreasing component count."""
    costs = set()
    def extend(left, right, aa, bb, ab, last, count):
        if left + right == 0:
            costs.add((count, comb(x, 2)-aa, comb(y, 2)-bb, x*y-ab))
            return
        for i in range(left+1):
            for j in range(right+1):
                if i+j and (i,j) >= last:
                    extend(left-i, right-j, aa+comb(i, 2), bb+comb(j, 2),
                           ab+i*j, (i,j), count+1)
    extend(x, y, 0, 0, 0, (0, 0), 0)
    return sorted(costs, reverse=True)


@cache
def link_bound(x, y, missing_a, missing_b, missing_cross):
    for c, aa, bb, ab in component_costs(x, y):
        if aa <= missing_a and bb <= missing_b and ab <= missing_cross:
            return max(0, c-1)
    raise ValueError('negative missing-edge budget')


@cache
def anchored(a, b, i, j, k):
    """Upper bound with an apex of maximum degree a, and b nonneighbors."""
    if b == 0:
        return 0
    maxima = [0, 0, 0]
    for x in range(max(0, k-a*(b-1)), min(k, a)+1):
        for y in range(max(0, j-comb(b-1, 2)), min(j, b-1)+1):
            if x+y > a:
                continue
            choices = [b*x >= k, b*y >= 2*j, b*(x+y) >= k+2*j]
            if not any(choices):
                continue
            if 2*i+k-x > a*(a-1) or 2*(j-y)+k-x > (b-1)*a:
                continue
            link = link_bound(x, y, comb(a, 2)-i, comb(b-1, 2)-(j-y),
                              a*(b-1)-(k-x))
            candidate = link + anchored(a, b-1, i, j-y, k-x)
            for t, allowed in enumerate(choices):
                if allowed:
                    maxima[t] = max(maxima[t], candidate)
    return min(maxima)


def layer_upper(n, m):
    upper = 0
    for a in range((2*m+n-1)//n, n):
        b = n-1-a
        for i in range(comb(a, 2)+1):
            for j in range(comb(b, 2)+1):
                k = m-a-i-j
                if not 0 <= k <= a*b:
                    continue
                if 2*i+k <= a*(a-1) and 2*j+k <= b*a:
                    upper = max(upper, anchored(a, b, i, j, k))
    return upper



N=int(sys.argv[1])
assert 7<=N<=15
lo,limit={7:(11,37),8:(14,74),9:(17,134),10:(20,221),11:(24,350),12:(28,520),13:(32,756),14:(36,1055),15:(41,1441)}[N]
def U(i):
    return i+1-next(s for s in range(1,N+1) if s*s//4>=i)
env=[U(i) if i<=N*N//4 else layer_upper(N,i) for i in range(comb(N,2)+1)]
print(env)
small=max(sum(env[:h+1])+sum(min(h-N+1,z) for z in env[h+1:]) for h in range(N-1,lo))
print('small prefix ceiling',small)
assert small<limit
(here/f'env{N}.txt').write_text(' '.join(map(str,env))+'\n')
floors={N:lo}
for v in range(N,1,-1):
    floors[v-1]=floors[v]-2*floors[v]//v
level={(0,)}
for n in range(2,N+1):
    following=set()
    for rows in level:
        deg=[r.bit_count() for r in rows]
        m=sum(deg)//2
        independent=[0]
        for v,row in enumerate(rows):
            independent += [s|(1<<v) for s in independent if not s&row]
        for s in independent:
            d=s.bit_count()
            if m+d<floors[n] or d>min(deg)+1:
                continue
            if any(d>a+((s>>i)&1) for i,a in enumerate(deg)):
                continue
            child=tuple(r|(((s>>i)&1)<<(n-1)) for i,r in enumerate(rows))+(s,)
            following.add(canonical(child))
    level=following
    print(n,len(level),flush=True)
def count(g):
    return sum(x.bit_count() for x in g)//2
graphs=sorted((g for g in level if connected(g)),key=lambda g:(count(g),g))
print(sorted(Counter(map(count,graphs)).items()))
(here/f'graphs{N}.txt').write_text(''.join(' '.join(map(str,g))+'\n' for g in graphs))
