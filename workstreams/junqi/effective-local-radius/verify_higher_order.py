"""Enumerate four-label edge orders and independently check their sharp envelope."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product


EDGES = tuple(combinations(range(4), 2))
MATCHINGS = tuple((i, j) for i, e in enumerate(EDGES) for j, f in enumerate(EDGES)
                  if i < j and set(e).isdisjoint(f))
TRIANGLES = tuple(tuple(EDGES.index(edge) for edge in combinations(vertices, 2))
                  for vertices in combinations(range(4), 3))


def check(test, message):
    if not test:
        raise ArithmeticError(message)


def enumerate_orders():
    maxima = {}
    orders = 0
    for chronology in permutations(range(6)):
        birth = [chronology.index(edge) for edge in range(6)]
        death = [min(max(birth[t] for t in tri) for tri in TRIANGLES if e in tri)
                 for e in range(6)]
        first_triangle = min(death)
        prefix = 0
        for length in range(first_triangle+1):
            if length:
                prefix |= 1 << chronology[length-1]
            actual = sum((birth[i] < length and birth[i] < birth[j] < death[i]) or
                         (birth[j] < length and birth[j] < birth[i] < death[j])
                         for i, j in MATCHINGS)
            maxima[prefix] = max(maxima.get(prefix, 0), actual)
            orders += 1
    check(len(maxima) == 41, 'not all labeled triangle-free four-vertex prefixes')
    return maxima, orders


def by_structure(prefix):
    eligible = sum(bool(prefix & ((1 << i) | (1 << j))) for i, j in MATCHINGS)
    degree = [sum(bool(prefix & (1 << j)) for j, edge in enumerate(EDGES) if v in edge)
              for v in range(4)]
    return eligible - 2*(max(degree) == 3)


def sharp_rooted_template(maxima):
    # c--X--Y--Z, with exceptional class masses 1/2, 1/4, 1/4.
    masses = {'X': Fraction(1, 2), 'Y': Fraction(1, 4), 'Z': Fraction(1, 4)}
    bonds = {frozenset(pair) for pair in ('cX', 'XY', 'YZ')}
    total = Fraction(0)
    for x, y, z in product(masses, repeat=3):
        labels = ('c', x, y, z)
        prefix = sum(1 << i for i, (u, v) in enumerate(EDGES)
                     if frozenset((labels[u], labels[v])) in bonds)
        total += masses[x]*masses[y]*masses[z]*maxima[prefix]
    check(total/6 == Fraction(13, 48), 'sharp rooted template value')


def regular_bipartite_sample(j, maxima):
    # Edge probability 2j across two equally likely sides. All four labels distinct.
    total = Fraction(0)
    for sides in product((0, 1), repeat=4):
        cross = [i for i, (u, v) in enumerate(EDGES) if sides[u] != sides[v]]
        for mask in range(1 << len(cross)):
            prefix = sum(1 << e for i, e in enumerate(cross) if mask >> i & 1)
            count = mask.bit_count()
            total += (2*j)**count * (1-2*j)**(len(cross)-count) * maxima[prefix]/16
    check(total == 6*j-3*j**2-8*j**3, 'regular bipartite four-pattern value')


def main():
    maxima, orders = enumerate_orders()
    for prefix, maximum in maxima.items():
        check(by_structure(prefix) == maximum, (prefix, maximum))
    sharp_rooted_template(maxima)
    for j in map(Fraction, ('0', '1/8', '1/4', '39/100', '1/2')):
        regular_bipartite_sample(j, maxima)
    # The strict rational enclosure is equivalent to bounds on sqrt(17).
    lo, hi = Fraction('0.05871'), Fraction('0.05873')
    check(((768*lo+25)/17)**2 < 17 < ((768*hi+25)/17)**2, 'four-root interval')
    print(f'{orders} permutation/prefix-cut pairs on four labels; {len(maxima)} prefix masks')
    print('maximum matching credits by number of prefix masks:', dict(sorted(Counter(maxima.values()).items())))
    print('rooted sharp four-label envelope 13/48; four-root regular law verified at five rational densities')
    print('four-root sharp four-label envelope (17 sqrt(17)-25)/768 between 0.05871 and 0.05873')


if __name__ == '__main__':
    main()
