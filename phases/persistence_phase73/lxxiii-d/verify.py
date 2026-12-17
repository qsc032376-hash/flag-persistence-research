"""Exact scalar checks and small-graph checks; not a formal analytic proof."""

from fractions import Fraction as F
from itertools import combinations, permutations, product


def pow10(k):
    return F(10) ** k


def endpoint():
    tau = pow10(-54)
    rho = tau / 2
    s = pow10(-4039)
    H = 10 * s / tau
    E = pow10(-332)
    sqrt_E = pow10(-166)
    delta, p, v = pow10(9) * E, pow10(13) * E, pow10(31) * sqrt_E
    e = 102 * E
    K0 = 4 * E**2
    assert H == E**12 and sqrt_E**2 == E
    assert s <= tau**2 / 32 and 2 * H < E / 2
    t0 = 32 * s / (15 * tau)
    D0 = 8 * s
    R0 = t0/2 + 3*t0**2/4 + t0**3/3 + 3*t0**4/32 + 8*(D0+t0)**2
    assert D0 + R0 < H
    assert 2*R0 < pow10(-8) and 4*D0 < pow10(-16)
    assert pow10(6)*R0 < tau/2
    assert 448 < 6**4 and K0 < E
    assert 2216 < 7**4
    assert e < pow10(-9)*rho**3
    assert 100*e+20*E < delta
    assert 2020*e+20*E+K0 < delta
    assert 1640*e/F(".05")+20*E < delta
    assert 7020*e/rho < (v/8)**2
    assert K0+2020*e+20*E < v/8
    assert 1640*e/v+20*E < v
    assert v < F(".1") and 2*H/v+v*v/4 < v
    assert 2*delta/p < F(".0005")
    assert pow10(7)*H/tau <= F(1,2)
    ratio = ((5*p+10*delta)/tau
             +(4*v+5*pow10(11)*delta+pow10(7)*H/tau+H/3+3*H**2/32)/tau**2)
    assert ratio < pow10(140)*sqrt_E
    assert 2*H < E/4 and (delta+H/2)/tau < pow10(64)*E
    A = F(".4697960858862")/2-H
    B = F(1,2)-pow10(140)*sqrt_E
    C = 1+pow10(64)*E
    assert 25*B/(4*C*C) < 8
    assert A*B/(B+A*C*C) > F(".1598167563")
    print("PASS: exact endpoint comparisons for the effective radius and coefficient")


def finite():
    # Compare the one-fraction minimizer against all half-integral partitions.
    # For chronology independently enumerate all suffixes and detect deaths.
    cuts = orders = 0
    for n in range(3, 6):
        pairs = list(combinations(range(n), 2))
        for mask in range(1 << len(pairs)):
            G = {e for j,e in enumerate(pairs) if mask >> j & 1}
            if any((i,j) in G and (i,k) in G and (j,k) in G
                   for i,j,k in combinations(range(n), 3)):
                continue
            for k in range(n):
                def cut(S):
                    return sum(((i in S) != (j in S)) != ((i,j) in G) for i,j in pairs)
                rhs = min(4*(cut(set(S))+cut(set(S)|{i}))+2
                          for S in combinations(range(n),k) for i in range(n) if i not in S)
                # Cost in units of 1/8 before normalizing by n².
                def fx(x):
                    cost = 2*sum(a == 1 for a in x)
                    for i,j in pairs:
                        cross = 2*x[i]+2*x[j]-2*x[i]*x[j]  # in quarter units
                        cost += 2*(4-cross if (i,j) in G else cross)
                    return cost
                lhs = min(fx(x) for x in product(range(3), repeat=n) if sum(x)==2*k+1)
                assert lhs == rhs
                cuts += 1
            if n > 4 or not G:
                continue
            for order in permutations(set(pairs)-G):
                current, live = set(G), set(G)
                credits = len(G)*(len(G)+1)//2
                lifted = F(len(G)**2, 2)
                for event in order:
                    current.add(event)
                    dying = {e for e in live if any(tuple(sorted((e[0],z))) in current
                             and tuple(sorted((e[1],z))) in current
                             for z in range(n) if z not in e)}
                    assert all(len(set(e)&set(event)) == 1 for e in dying)
                    live -= dying
                    credits += len(live)
                    lifted += len(live)+F(len(dying),3)
                assert not live and F(credits)-lifted == F(len(G),6)
                orders += 1
    print(f"PASS: {cuts} half-integral cut checks, {orders} suffix replays")


if __name__ == "__main__":
    endpoint()
    finite()
