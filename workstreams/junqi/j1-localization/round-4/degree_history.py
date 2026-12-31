"""M20. Directed rank integration adapted from e6-chain/levels/verify.py.

This version has no threshold switch and uses the stronger late incidence
prices in DEGREE_HISTORY.md. No floating-point arithmetic or graph search.
"""
from fractions import Fraction as F
from math import isqrt
from itertools import accumulate

S, U = 10**13, 10**6
LO = F('.1997')
HI = F('.2001')
CAP = F('.043726')


def density_level(lo, hi, n=10000):
    assert 199700 <= lo < hi <= 200100
    nu = n*U
    floor, k, e = [0]*n, [0]*n, [0]*n
    for i in range(1, n):
        floor[i] = (S-isqrt(S*S*(nu-4*i*lo)//nu)-1)//2
        if 100*i*hi <= 3*nu:
            k[i] = 2592*S//10000 - 4*S*i*lo//nu
            e[i] = (2*S*i*hi+nu-1)//nu
            assert 1392*S <= k[i]*10000 <= 2592*S
            assert 100*e[i] <= 6*S and 1000*e[i]*nu <= 2002*S*i*lo
    assert k[1:] == sorted(k[1:], reverse=True)
    a = [0]+[45*S//100]*(n-1)
    h = (lo+hi)//2
    # Deterministic references. No convergence claim.
    for _ in range(7):
        z, b, total = [0], 0, list(accumulate(a))
        for i in range(1, n):
            b += S*S//a[i]
            denom = nu*S-h*b-(4*h*i*S if k[i] else 0)
            assert denom > 0
            arg = isqrt(h*(total[i]-i*e[i])*S*S//denom)
            z.append(max(floor[i], min(S//2, arg), z[-1]))
        mass, inv = 0, 0
        for j in range(n-1, 0, -1):
            mass += S-z[j]-k[j]
            inv += S*S//z[j]
            a[j] = isqrt(mass*S*S//(inv+n-j))
            assert (a[j]+2)**2*inv >= mass*S*S
    assert z[0] == 0 < z[1] and z == sorted(z) and z[-1] <= S//2
    assert 3*min(a[1:]) >= S
    for i in range(1, n):
        if k[i]:
            assert e[i] <= z[i] <= 15*S//100
    total, b, sums = list(accumulate(a)), 0, [0, 0]
    for i in range(1, n):
        Z = z[i]
        b += S*S//(a[i]+2)
        A = total[i]-i*e[i]
        assert A > 0
        intercept = 2*A*S//Z + b-2*i*S
        negative = (A+2*i)*S*S//(Z*Z)+1+b
        if k[i]:
            intercept += 144*i*S//100-(b*k[i]+S-1)//S
            negative += 4*i*S
        for j, h in enumerate((lo, hi)):
            g = S*nu-h*negative
            endpoint = floor[i] if g >= 0 else S//2
            lower = max(g*endpoint//S, g*Z//S-(4*g*g*Z//(S*S*i*h)+1))
            sums[j] += h*intercept+lower
    d, ehi = (F(x, n*S*nu) for x in sums)
    left, right = F(lo, U), F(hi, U)
    slope = (ehi-d)/(right-left)
    c = 1-d+left*slope

    def score(x):
        return x*(c-(1+slope)*x)/2

    values = [score(left), score(right)]
    if 1+slope > 0:
        mid = c/(2*(1+slope))
        if left < mid < right:
            values.append(score(mid))
    top = F(-(-max(values)*10**18//1), 10**18)
    print("history", lo, hi, n, min(a[1:]), z[-1], *sums, top)
    assert top < CAP
    return top


def verify():
    assert __debug__
    x = F('.64')
    assert F(1, 3)/F('.15')-(1-F('.15')-F('.1392'))*3 > -F('.1')
    assert x*(x+F('.1')) < 1-2*F('.2592')
    assert 2*(x-F('.18'))-(1-x*x)**2/(x*(x*x+F('.48'))) > F(1, 16)
    assert F('.06')*F('2.1')/F('.7408') < F('.18')
    for x in [F(1), F('4.1')]:
        assert x-F('.12')*(1+x*(x+F('.1')))/F('.7408') > F(1, 16)
    assert F('4.1')-2*F('2.003') > F(1, 16)
    value = max(density_level(lo, hi) for lo, hi in
               [(199700, 199850), (199850, 200000), (200000, 200100)])
    assert value == F(43724416332481131, 10**18)
    return value


if __name__ == '__main__':
    verify()
