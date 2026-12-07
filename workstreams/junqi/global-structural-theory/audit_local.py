"""Independent rational decoder of the LIV, LV and LVI frozen certificate inputs.

Run with python3 -B -S audit_local.py. No upstream Python modules are imported.
The implementation constructs scores from side contributions and inequalities
from signed block sums. Binary paths are decoded individually and their
completeness is checked using Kraft equality.
"""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json

LEAN = Path(__file__).resolve().parents[3] / "lean"
MODES = tuple(product(range(3), repeat=2))


def fractions(words):
    return list(map(Q, words.split()))


def data(phase, file):
    return (LEAN / ("FlagPersistenceLean-" + phase) / file).read_text()


def density(v):
    return (v**4 - v**2 + 2*v) / (2*(1 + v**2)**2)


def live(v):
    return v / (1 + v**2)**2


def box(center, width):
    return [(x-width, x+width) for x in center]


def row(d=(), live_blocks=()):
    # Entries are (block, signed coefficient).
    out = [Q(0)] * 8
    for offset, terms in ((0, d), (4, live_blocks)):
        for i, v in terms:
            out[offset + i] += v
    return out


def incidence(indices, sign):
    return [(i, sign) for i in indices]


def shared(defect, survival):
    rows = [(row(d=incidence(range(4), 1)), defect),
            (row(live_blocks=incidence(range(4), -1)), -survival)]
    for blocks, sign in (((1, 3), 1), ((2, 3), 1), ((0, 2), -1), ((0, 1), -1)):
        rows.append((row(incidence(blocks, -sign), incidence(blocks, sign)), Q(0)))
    return rows


class Supports:
    def __init__(self, axes):
        a, x, y = axes
        opposite = (1 - a[1], 1 - a[0])
        assert 0 < x[0] <= x[1] <= a[0] and 0 < y[0] <= y[1] <= opposite[0]
        r = (a[0] - x[1], a[1] - x[0])
        s = (opposite[0] - y[1], opposite[1] - y[0])
        self.good = (x, y)
        self.bad = (r, s)
        self.total = (a, opposite)
        self.cap = [x[1]*y[1], r[1]*y[1], x[1]*s[1], r[1]*s[1]]
        self.base = (1 - x[0]**2 - y[0]**2) / 2

    def scores(self, weights, quadratic):
        assert len(weights) == 9 and min(weights) >= 0 and sum(weights) == 1
        coef = [Q(-1)]*4 + [Q(0)]*4
        for side in (0, 1):
            near, far = 1 + side, 2 - side
            own, other, bad = self.good[side], self.good[1-side], self.bad[side]
            c = (own[0]/other[1], own[1]/other[0])
            z = (bad[0]/other[1], bad[1]/other[0])
            b = sum(w for w, m in zip(weights, MODES) if m[side] >= 1)
            g = sum(w for w, m in zip(weights, MODES) if m[side] == 2)
            coef[near] += c[1]
            coef[4] -= z[0]
            coef[0] += b * z[1]
            coef[3] += b * c[1]
            coef[far] += g * z[1]
            coef[4 + near] -= b * c[0]
            coef[7] -= g * c[0]
            if quadratic:
                coef[near] += z[1] / 2
                coef[4 + near] -= z[0] / 2
        return coef

    def subsets(self, side):
        near = 1 + side
        for opposite, blocks in ((self.good[1-side], (near,)),
                                 (self.bad[1-side], (3,)),
                                 (self.total[1-side], (near, 3))):
            yield self.bad[side], opposite, blocks


def dot(v, w):
    assert len(v) == len(w)
    return sum(x*y for x, y in zip(v, w))


def support_bound(supports, signed, constant, constraints, prices):
    assert len(constraints) == len(prices) and min(prices) >= 0
    coef = signed.copy()
    for (lhs, rhs), price in zip(constraints, prices):
        constant += price * rhs
        coef = [x - price*y for x, y in zip(coef, lhs)]
    return constant + sum(m*max(0, coef[i], coef[4+i]) for i, m in enumerate(supports.cap))


def verify_primal(sup, defect, survival, vector, modes, quadratic):
    assert len(vector) == 8 and min(vector) >= 0
    assert all(vector[i] + vector[4+i] <= cap for i, cap in enumerate(sup.cap))
    assert all(dot(lhs, vector) <= rhs for lhs, rhs in shared(defect, survival))
    values = []
    for mode in modes:
        weights = [int(i == mode) for i in range(9)]
        values.append(sup.base + dot(vector, sup.scores(weights, quadratic)))
    return min(values)


def parse_cover(phase):
    rows = {}
    for line in data(phase, "cover.txt").splitlines():
        path, *fields = line.split()
        assert path and set(path) <= {"0", "1"} and path not in rows
        rows[path] = fields
    assert all(p[:i] not in rows for p in rows for i in range(len(p)))
    assert sum(Q(1, 2**len(p)) for p in rows) == 1
    return rows


def follow(path, axes, key):
    out = axes.copy()
    for bit in path:
        i = max(range(len(out)), key=lambda i: key(i, *out[i]))
        low, high = out[i]
        mid = (low + high) / 2
        out[i] = (low, mid) if bit == "0" else (mid, high)
    return out


def norm(weights):
    assert sum(weights) > 0 and min(weights) >= 0
    return [Q(i, sum(weights)) for i in weights]


def audit_liii():
    center = fractions(".54 .41 .05")
    sup = Supports(box(center, 0))
    defect, survival = fractions(".008 .03")
    weights = [Q(0)] * 9
    weights[0], weights[3], weights[6] = fractions("59/82 18/82 5/82")
    coef = sup.scores(weights, True)
    prices = fractions("129/20 113/20 0 103/20 0 0")
    new = support_bound(sup, coef, sup.base, shared(defect, survival), prices)
    d = fractions("0 .0065 0 .0015")
    assert sum(d) <= defect and all(0 <= x <= m for x, m in zip(d, sup.cap))
    assert d[0]-d[1]-d[2]-2*d[3] <= sup.cap[0]-survival
    # In the older projection use total live >= survival, then the two bad
    # supports to substitute for excess coefficients above the XY coefficient.
    penalties = [-x for x in coef[4:]]
    left = penalties[0]-penalties[1]
    right = penalties[0]-penalties[2]
    assert min(left, right) >= 0 and left+right >= penalties[0]-penalties[3]
    old = sup.base-penalties[0]*survival + dot(coef[:4], d)
    old += left*(d[1]+d[3]) + right*(d[2]+d[3])
    oldquad = old-((d[1]/center[2])**2 + (d[2]/center[1])**2)/2
    assert oldquad > new and oldquad-new == Q(159, 20000)
    print("LIII older linear", old, "older quadratic", oldquad, "joint upper", new)


def audit_liv():
    center = fractions("1/2 27/100 13/50")
    v = Q(61, 20)
    eps = Q(1, 2500)
    defect, loss = Q(7, 1000), Q(111, 100000)
    constraints = shared(defect, live(v + Q(1, 20000)) - loss)
    uppers = []
    cover = parse_cover("LIV")
    for path, fields in cover.items():
        a = list(map(int, fields))
        assert len(a) == 7
        weights = [Q(0)] * 9
        for i, w in zip((0, 1, 3), norm(a[:3])):
            weights[i] = w
        prices = [Q(i, 10**6) for i in a[3:]] + [Q(0)]*2
        axes = follow(path, box(center, eps), lambda i, lo, hi: hi-lo)
        sup = Supports(axes)
        uppers.append(support_bound(sup, sup.scores(weights, True), sup.base, constraints, prices))
    maximum = max(uppers)
    assert len(cover) == 22 and maximum < density(v)
    assert maximum == Q(83338688387562956368520351502827, 212295581839078050012500000000000)
    print("LIV leaves", len(cover), "upper", maximum, "threshold", density(v))
    sup = Supports(box(center, 0))
    l0 = Q(35027078149, 1698264100000)
    for i, modes, t in ((2, (0, 3, 6), Q(93684431902949, 238436279640000)),
                        (1, (0, 1, 2), Q(31270147699723, 79478759880000))):
        vec = [Q(0)] * 8
        vec[4] = l0
        vec[i] = vec[4 + i] = defect
        assert t <= verify_primal(sup, defect, live(v)-loss, vec, modes, True)
        primal = t - (defect / center[3-i])**2 / 2
        assert primal > density(v)
        print("LIV center one-sided feasible", primal)


def audit_lv():
    certificate = json.loads(data("LV", "certificate.json"))
    end = list(map(Q, certificate["box"]))
    axes = list(zip(end[::2], end[1::2]))
    center = [(lo + hi) / 2 for lo, hi in axes]
    assert center == fractions(".46 .43 .14") and axes == box(center, Q(".0002"))
    sup = Supports(axes)
    weights = list(map(Q, certificate["mixture"]))
    prices = list(map(Q, certificate["prices"]))
    signed = sup.scores(weights, False)
    assert len(certificate["tangents"]) == 2
    for side, values in enumerate(certificate["tangents"]):
        tangents = list(map(Q, values))
        assert len(tangents) == 24 and min(tangents) >= 0 and sum(tangents) <= 1
        for j, (bad, opp, blocks) in enumerate(sup.subsets(side)):
            h = bad[0] / (2*opp[1])
            for i in range(8):
                slope = Q(i+1, 8)
                price = tangents[8*j+i]
                for block in blocks:
                    signed[block] += price*h*slope**2
                    signed[4+block] -= price*h*(2*slope-slope**2)
    defect, survival, v, v1, target, gap = [Q(certificate[k]) for k in ("D","L","v","v1","T","gap")]
    assert [defect, v, v1, gap] == fractions(".009 2.5 2.50005 .005")
    assert survival == live(v1)-Q(".001")-gap and target == density(v)
    upper = support_bound(sup, signed, sup.base, shared(defect, survival), prices)
    assert upper == Q(certificate["upper"]) and upper < target
    point = Supports(box(center, 0))
    vec = list(map(Q, certificate["oldvec"]))
    old = verify_primal(point, defect, live(v)-Q(".001")-gap, vec, range(9), True)
    old -= ((vec[1]/center[2])**2 + (vec[2]/center[1])**2)/2
    assert old == Q(certificate["oldval"]) and old > target
    print("LV center old feasible", old, "box upper", upper, "threshold", target)


def omission(k):
    return 2*k / (1+k*k)


def audit_lvi():
    center = fractions(".5 .3 .1")
    v = Q(3)
    defect, loss = Q(".01"), Q(".002")
    point = Supports(box(center, 0))
    vec = fractions("0 0 0 .01 .008 .01 .01 0")
    old = verify_primal(point, defect, live(v)-loss, vec, range(9), False)
    for side in (0, 1):
        penalties = []
        for bad, opp, blocks in point.subsets(side):
            l = sum(vec[4+i] for i in blocks)
            d = sum(vec[i] for i in blocks)
            penalties.append(bad[0]*l*l/(2*opp[0]*(l+d)) if l+d else 0)
        old -= max(penalties)
    assert old == Q(119, 300) and old > density(v)
    print("LVI old feasible", old, "threshold", density(v))
    cover = parse_cover("LVI")
    assert len(cover) == 71
    tiles = []
    for path, (w, p) in cover.items():
        axes = follow(path, [(Q(0), Q(1))]*2,
                      lambda i, lo, hi: point.bad[i][0]**2 * (omission(hi)**2-omission(lo)**2))
        tiles.append((axes, norm(list(map(int, w.split(",")))), [Q(int(i), 10**7) for i in p.split(",")]))
    for width in fractions("0 .00001 .0001 .0002 .0005"):
        sup = Supports(box(center, width))
        uppers = []
        for tile, weights, prices in tiles:
            constant = sup.base
            constraints = shared(defect, live(v+width)-loss)
            for side, (lo, hi) in enumerate(tile):
                constant -= (sup.bad[side][0] * omission(lo))**2 / 2
                if hi == 1:
                    continue
                for bad, opp, inds in sup.subsets(side):
                    slope = 2*hi/(1-hi)
                    rhs = bad[1]*opp[1]*hi*omission(hi)
                    constraints.append((row(incidence(inds, -slope), incidence(inds, 1)), rhs))
            uppers.append(support_bound(sup, sup.scores(weights, False), constant, constraints, prices))
        upper = max(uppers)
        passes = upper < density(v)
        assert passes == (width <= Q(".0001"))
        if width == 0:
            assert upper == Q(15635273651658067589748734711, 40298577852923516035000000000)
        if width == Q(".0001"):
            assert upper == Q(453309674335716982954616076051773877025890346280971616887,
                              1165018558014393493194943775392739223687399000000000000000)
        print("LVI leaves", len(tiles), "halfwidth", width, "upper", upper, "passes", passes)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    audit_liii()
    audit_liv()
    audit_lv()
    audit_lvi()
