"""H48. Rational constants and independent signed-comparison regressions."""
from fractions import Fraction as Q
from itertools import product

if not __debug__:
    raise RuntimeError("assertions required")


def constants():
    lower, slope = Q(".04372729422144"), Q(".538")
    assert 8*lower/(1-8*lower) > slope
    assert slope * 2**4 / 6 > 1
    assert Q(5, 6)**5 * 6**6 / 5**5 == 6
    assert 6*2*6 == 72  # quantile integration
    root = (Q(2, 3)-Q(3, 32)*Q(4, 9)*(6+Q(4, 12)+Q(1, 144)))/(1+Q(2, 12))
    assert root > Q(1, 3)
    assert Q(1, 16)/(14*lower) < Q(1, 8)
    directional = Q(8, 9*14) - Q(6, 14**2)
    assert directional > Q(1, 32)
    print("root and directional coefficients", root, directional)

    a, hmin, u, k = map(Q, [".47", ".24007", ".00004", ".033"])
    assert 4*lower-Q(".25")*Q(".06")-k > 0
    left = 2*((4*a-1)*lower - (a*(1-a))**2/2 - k*a*a)
    right = 2*(lower-Q(1, 32)-k*(1-a)**2)
    q = Q(1, 4000)
    assert min(left, right) > Q(".000329") > q + u/slope
    assert hmin-k > u
    assert u*(k-Q(".0328"))*32 == Q("2.56e-7")
    print("early event bounds", left, right, "common per side >", q)
    M = (q/4)*(q/2)**5
    m = (slope*q*q/2-u*q)/(Q(1, 2)-hmin)
    assert m > Q("2.6e-8")
    assert M*M/3 > Q("1e-48")
    assert m**6*4**4/72 > Q("1e-46")
    print("directional lower", M*M/3, "forced mass lower", m,
          "spread >", Q("1e-46"))


def comparisons():
    # Unit ranks 1,2,3. Three events carry 2,1,0 labels in U.
    # Test signed changes even on abstract lists without triangle feasibility.
    count = neutral = 0
    for a in product([0, 1], repeat=3):
        ranks = sorted(range(3), key=lambda i: -a[i])
        new_r = [ranks.index(i)+1 for i in range(3)]
        for price in product(range(4), repeat=3):
            for low in [(1, 1, 0), (1, 0, 0)]:
                new_p = [sum(a[:p]) if down else sum(a)+p-sum(a[:p])
                         for p, down in zip(price, low)]
                change = [[int(new_p[j] < new_r[i])-int(price[j] <= i)
                           for j in range(3)] for i in range(3)]
                for i, j in product(range(3), repeat=2):
                    assert change[i][j] == int(not a[i] and low[j] and price[j] > i) - int(
                        a[i] and not low[j] and price[j] <= i)
                old = sum(map(sum, change))
                assert old == sum(price)-sum(new_p)
                H = sum(row[0]-row[2] for row in change)
                assert H == sum(abs(row[0])+abs(row[2]) for row in change)
                M = sum(min(int(price[0] > i), int(price[2] <= i)) for i in range(3))
                assert H >= M
                neutral += old == 0 and H > 0
                for labels in product(range(3), repeat=3):
                    coeff = [0]*5
                    for i, j in product(range(3), repeat=2):
                        coeff[labels[i]+2-j] += change[i][j]
                    correction = sum((k-2)*s for k, s in enumerate(coeff))
                    assert abs(correction-H) <= 3*sum(k != 1 for k in labels)
                    if labels == (1, 1, 1):
                        assert correction == H and coeff[1] <= 0 <= coeff[3]
                        assert coeff[0] == coeff[4] == 0
                    count += 1
    assert neutral > 0
    print("abstract signed switches", count, "neutral with drift before coloring", neutral)


def controls():
    # H39 sparse compulsory-double example and equal-column neutral trial.
    a, b = Q(".00002"), Q(".001")
    assert 40*a <= b and (a*a+b*b)/(2*(1-a-b)*a) <= Q(".03")
    assert a*b/2 < Q(".0437")
    t = Q(1, 10)
    q0 = q1 = 5*t/2
    assert 4*t + q0 + q1 + t == 1
    gain = t*q0*(t*t/2+t*t)
    loss = t*q1*(t*t/2+t*t)
    assert gain-loss == 0 and gain+loss > 0
    assert gain/q0 == 3*t**3/2
    print("R8 sparse double lower", a*b/64,
          "neutral trial H", gain+loss, "column drift", gain/q0)


constants()
comparisons()
controls()
