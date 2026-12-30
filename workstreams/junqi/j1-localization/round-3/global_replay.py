"""M10. Exact continuum checks and deterministic comparison of all parent rows."""
from math import isqrt
from functools import lru_cache
from collections import Counter
import sys
from multi_projection import Q, AM, AP, ZM, ZP, inputs, audit_csv

M = Q(10, 29)
DENSE = Q(".2257124098789")
SCALE = 10000
HALF = Q(1, 2)


def sqrt_up(x, unit=10**10):
    assert x >= 0
    return Q(1+isqrt(int(x*unit**2)), unit)


def quadratic_max(u, v, y_min):  # max on [y_min,1] of u*y-v*y^2
    if y_min > 1:
        return 0
    if v == 0:
        return max(u, u*y_min)
    assert v > 0
    y = max(y_min, min(Q(1), u/(2*v)))
    return u*y-v*y*y


@lru_cache(None)
def losses(L, m, concentrated=False, *, sharp=False):
    """Upper cumulative excess over 2ah, normalized as crossing shortfall."""
    assert Q(10, 29) <= m <= Q(".37")
    assert L > 1-4*m+5*m*m > m/2
    assert 2*AP*(1-m) < 1-AP
    c, cp = 1-2*AP, 1-2*AM
    floors = [Q(0)]
    for i in range(1, 2601):
        l, u = Q(i-1, SCALE), Q(i, SCALE)
        excess = (1-l)**2-4*(L-m*l*(1-l/2))
        if excess < 0:
            break
        assert m+(Q(1, 4)-m/2)*u < 2*L
        assert u < 2*c
        # An outward bound on the imbalance from retained Mantel.
        delta = sqrt_up(excess)
        p0 = (1-u-delta)/2
        q1 = min((1-l+delta)/2, (1-m)*(1-l))
        Mmax = m*u*(1-u/2)
        assert 0 < L-Mmax and p0 > 0 and q1 > 0
        overflow = 2*AP*L-(1-AP)*(L-Mmax)/q1
        if sharp:
            assert L == DENSE
            # Pivot argument for q >= .61. Remaining q is at most .61.
            overflow = 2*AP*L-(1-AP)*(L-Mmax)/min(q1, Q(".61"))
        if concentrated:
            assert 2*L*(1-2*AP) > (1-AM)*sqrt_up(Q(".003")*AP/(1-AP))
            overflow = 0
        small = Mmax/2+u*u/8-c*L-c*max(0, l-cp)/4
        minority = m*(1-l/2)*max(0, AP-p0)-c*L
        minority = min(minority, Mmax-c*L)
        val = 2*l*L-l*l/4
        y_min = max(HALF, (1-AP-q1)/u)
        majority = quadratic_max(Mmax+val+2*L*cp, 2*val, y_min)-L*cp-c*L
        majority = min(majority, Mmax-c*L)
        floors.append(max(floors[-1], overflow, small, minority, majority))
    return floors


def variance_price(L, t, m):
    beta = Q(1, 4)-m/2
    xi = 2*L-m-beta*t
    assert 0 < t < 1 and xi >= beta*t*(1-t)
    return t*xi**2/(1-t)+beta**2*t**3/3


def bound(L, d):
    if L < Q(".205"):
        return ("", "", "", "", "")
    base = (1-4*AM)*L+ZP
    if L >= Q(".225712409879"):
        return (M, "DENSE", "", 0, base)
    m = (Q(".37") if L < Q(".21") else Q(".36") if L < Q(".215")
         else Q(".35") if L < Q(".22") else M)
    table = losses(L, m, L-4*L**2-d <= Q(".003"))
    k = len(table)-1
    # Price a prefix of the fixed-cutoff run. No inference from a failed trial.
    if variance_price(L, Q(k, SCALE), m) >= L-4*L**2-d:
        lo, hi = 0, k
        while hi-lo > 1:
            mid = (hi+lo)//2
            if variance_price(L, Q(mid, SCALE), m) >= L-4*L**2-d:
                hi = mid
            else:
                lo = mid
        t = Q(hi, SCALE)
        price = variance_price(L, t, m)
        assert price >= L-4*L**2-d
        return (m, t, price, table[hi], base+2*table[hi])
    if k < 2600:
        return (m, "DENSITY", "", table[k], base+2*table[k])
    return ("", "", "", "", "")


def recertify():
    rm, rp = (1-AP)/(2*AP), (1-AM)/(2*AM)
    assert HALF < rm < rp < 1
    assert DENSE < rp*(1-rp) < rm*(1-rm) < Q(".225712409879")
    assert DENSE/(1-Q(".61")) > 1-AM
    assert 2*DENSE > rp**2
    threshold = losses(DENSE, M, sharp=True)
    assert len(threshold) < 2601 and threshold[-1] == 0
    print("s <= s0 from sharp h >= r*(1-r), r=(1-a)/(2a),", len(threshold)-1,
          "closed deletion slabs, step 1/10000")
    table = [["id", "s_lo", "s_hi", "h_lo", "h_hi", "sigma_strict_lo",
              "sigma_weak_hi", "status", "rule", "gram_sigma_ub", "m", "peel_cut",
              "V_floor_if_cut", "cross_shortfall_ub", "s_ub", "new_s_hi",
              "new_sigma_weak_hi"]]
    # Uniform upper for the derivative in GLOBAL_RECERTIFICATION.
    assert 1-8*Q(".1997")+(4*AP-1)/2 < 0
    for k, row, x in inputs():
        l, u, L, U, d, D, _, _ = x
        gram = L-4*L**2-max(0, (1-4*AP)*L+ZM-u)**2/(4*ZP)
        rule_data = bound(L, d)
        cap = rule_data[-1]
        sigma2, s2 = min(D, gram), min(u, cap) if cap != "" else u
        if d >= sigma2 or l > s2:
            status = "INFEASIBLE"
            rule = "GRAM" if d >= sigma2 else "CORE_"+(
                rule_data[1] if isinstance(rule_data[1], str) else "PREFIX")
            sigma2, s2 = "", ""
        else:
            rule = "+".join(t for t, q in [("GRAM", sigma2 < D), ("CORE", s2 < u)] if q)
            status = "SPLIT" if rule else "OPEN"
            rule = rule or "PASS"
        table.append([k, *row[:6], status, rule, gram, *rule_data, s2, sigma2])
    print("Original parent counts", sorted(Counter(r[7] for r in table[1:]).items()))
    print("First exclusion counts", sorted(Counter(
        r[8] for r in table[1:] if r[7] == "INFEASIBLE").items()))
    return table


if __name__ == "__main__":
    assert __debug__ and sys.argv[1:] in ([], ["--write"])
    audit_csv("remaining_boxes_v2.csv", recertify(), "--write" in sys.argv)
