#!/usr/bin/env python3
"""H23 and L36–38. Integer clock replay and exact algebra regressions."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("assertions required")
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / 'round-3'),
                str(HERE.parents[1] / 'effective-local-radius')]
from focus2_certificate import run
from verify_curvature import critical_interval, split_jets

B0, B1 = map(F, ('.04372729422144104836', '.04372729422144104837'))


def deletion():
    # Every pair of originals contributes once. Index unordered edge types
    # by their count of discarded vertices. Ordered pairs carry weight 1/2.
    t = F('.1')
    for i, j in product(range(3), repeat=2):
        n = i+j
        if n < 2:
            continue
        c = {2: 1, 3: 2+t, 4: 3+3*t+t*t}[n]
        assert (1+t)**n-(1+t) == t*(1+t)*c
    inputs = [(4800, 4850, 278730366), (4850, 5000, 348873242)]
    for a, A, expected in inputs:
        loss = run(100, 46, 34, 3, a, A, 210, 230)
        assert loss*10**12//1 == expected and loss > F('.000278')
    e, U = F('.026'), B1-F('.000278')
    coefficient = 1+t-(1+t*e)**4
    gap = (coefficient*B0-t*(1-e)**4*U)/(1+t)
    assert coefficient > 0 and B0 > U > 0 and gap > F('.000005')
    print('H23 floor of gap from unrestricted C in trillionths', gap*10**12//1)
    a, b, m, r, delta = map(F, ('.47', '.508', '.00526', '.17', '.00000101'))
    d, w = m/b, delta/F('.001')
    x, y = a-w, b-w
    assert a*b-m == F('.2335') and 1-x-y <= e
    assert x/(x+b) >= F('.48') and a < y
    assert (r+F('.001'))/y < F('.34') and (d+F('.001'))/x < F('.03')
    kl, ku = (m-(r+d)*w-delta)/(a*b), (m+delta)/(x*y)
    assert F('.021') < kl < ku < F('.023')
    print('H23 closed cut ball radius 1/1000000, relative mean bracket', kl, ku)


def mixed():
    # Coefficients of all monomials in t and z before averaging.
    terms = Counter((x.count(1), x.count(2)) for x in product(range(3), repeat=4))
    assert terms == {(0, 0): 1, (0, 1): 4, (0, 2): 6, (0, 3): 4, (0, 4): 1,
                     (1, 0): 4, (1, 1): 12, (1, 2): 12, (1, 3): 4, (2, 0): 6,
                     (2, 1): 12, (2, 2): 6, (3, 0): 4, (3, 1): 4, (4, 0): 1}
    even = {(i, j): n for (i, j), n in terms.items() if not i % 2}
    assert sum(even.values()) == (3**4+1)//2
    print('L36 all 15 coefficients, 9 even in t PASS')
    # Nonpositive quartic model -(v-u^2)^2 in coordinates v=x+2y.
    # A=dd^T and v_mixed=2d. Include the kernel of A explicitly.
    d = (1, 2)
    A = [[x*y for y in d] for x in d]
    v = [2*x for x in d]
    assert A[0][0]*A[1][1] == A[0][1]**2
    assert all(v[i]*v[j] == 4*A[i][j] for i,j in product(range(2), repeat=2))
    assert 2*v[0]-v[1] == 0 and 2*v[0]-(v[1]+F(1, 10**25)) != 0
    # A bounded test interval necessitates the b/s_*^2 term.
    b, s = F(1, 16), F(1, 4)
    u = b/s
    assert s*u == b and u*u > 0 and u*u <= 4*b*b/s**2
    print('L37 singular equality, perturbed null projection and finite endpoint PASS')


def optimum():
    a = critical_interval()
    score, gradient, hessian, *_ = split_jets(a)
    assert F('.432584') < a.lo <= a.hi < F('.432585')
    assert B0 < score.lo <= score.hi < B1
    assert gradient.lo <= 0 <= gradient.hi and hessian.hi < 0
    assert a.hi/(1-F('.026')) < F('.48')
    print('L38 maximizing split, curvature sign and retained side guard PASS')


if __name__ == '__main__':
    mixed()
    optimum()
    deletion()
    print('PASS H23 algebra, directed comparisons and induced-prefix exclusion')
