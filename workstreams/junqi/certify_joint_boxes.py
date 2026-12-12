"""Rational outer certificates for the two LX boxes. Run with python3 -BS.

This is a projection of necessary constraints. No LP, floating point, or
realizability inference from a surviving cell. Use --write to update the JSON.
"""
from fractions import Fraction as F
import json
from pathlib import Path
import sys


ARCHIVE = Path(__file__).with_name("joint_boxes.json")
KEYS = "a x y D L k_R k_S h sigma_min V_min I".split()
CENTERS = {
    "positive_defect": ".43 .41 .34 .015 .023 .63 .4 .2401 237699/31250000 0 .001",
    "variance": ".57 .52 .19 .018 .104 .21 .75 .1971 0 1042659/25000000 .001",
}
EPS = F(3, 100000)


def box(which, eps=EPS):
    centers = list(map(F, CENTERS[which].split()))
    assert len(centers) == len(KEYS)
    return {key: (max(F(0), v - eps), v + eps) for key, v in zip(KEYS, centers)}


def interval_farkas():
    """Add four tangent rows to a deliberately decoupled outer system."""
    p = box("positive_defect")
    al, ah = p["a"]
    xl, xh = p["x"]
    yl, yh = p["y"]
    hl, hh = p["h"]
    u, v = F(1, 2), F(2, 5)
    # Coefficients in order Q, total O, internal A, internal B, RHS.
    # Rows are pre-multiplied by their nonnegative prices.
    rows = [
        (1, 0, 0, 0, hh - p["sigma_min"][0]),
        (-1, 2*(u+v), 2*(u-v), -2*(u-v),
         (xh + ah-xl)*u*u + (yh + 1-al-yl)*v*v),
        (0, -2*(u+v), 0, 0, -2*(u+v)*hl),
        (0, 0, 2*(u-v), 2*(u-v), 2*(u-v)*p["I"][1]),
    ]
    total = tuple(map(sum, zip(*rows)))
    assert total == (0, 0, F(2, 5), 0, F("-.000629468"))
    return {"tangents": [u, v], "weighted_rows": rows, "sum": total}


def jensen_bound(eps):
    p = box("positive_defect", eps)
    a, h, i = p["a"][1], p["h"][0], p["I"][1]
    u, v = (h-i)/a, (h+i)/(1-a)
    # Constant multipliers, so these coefficient signs select the extrema.
    assert u > v > 0 and 1-2*(u+v) < 0
    bound = (1-2*(u+v))*h + 2*(u-v)*i + a*u*u + (1-a)*v*v
    assert bound == h - (h-i)**2/a - (h+i)**2/(1-a)
    required = p["sigma_min"][0]
    assert bound < required
    return {"halfwidth": eps, "tangents": [u, v], "sigma_upper": bound,
            "sigma_required": required, "gap": required-bound}


def variance_upper(h, i, b):
    # h in [.19707,.24013], 0<=i<=.00103 and b=max(side masses).
    assert F(".19707") <= h <= F(".24013") and 0 <= i <= F(".00103")
    assert F(1, 2) <= b <= 1
    return b*h - 4*h*h + i + (h-i)**2/b


def variance_bound():
    p = box("variance")
    bound = variance_upper(p["h"][0], p["I"][1], p["a"][1])
    required = p["V_min"][0]
    assert bound == F(580060860367, 22801200000000) < required
    return {"V_upper": bound, "V_required": required, "gap": required-bound}


def free_split_ledger(which):
    """Relax all support and suffix coordinates, use smaller side in [0,1/2]."""
    p = box(which)
    h, i = p["h"][0], p["I"][1]
    v_cap = h-4*h*h-p["sigma_min"][0]
    assert v_cap >= p["V_min"][0]
    scale = 10000
    runs = []
    for j in range(scale//2):
        lo, hi = F(j, scale), F(j+1, scale)
        if hi*(1-hi) < h-i:
            rule = "cross_capacity"
        elif max(0, (1-2*hi)*h-i)**2 > hi*(1-hi)*v_cap:
            rule = "Jensen"
        elif variance_upper(h, i, 1-lo) < p["V_min"][0]:
            rule = "variance"
        else:
            rule = "unresolved"
        if runs and runs[-1][2] == rule:
            runs[-1][1] = hi
        else:
            runs.append([lo, hi, rule])
    assert runs[0][0] == 0 and runs[-1][1] == F(1, 2)
    assert all(l[1] == r[0] for l, r in zip(runs, runs[1:]))
    return runs


def finite_witness():
    """Count degrees in the cyclic deletion construction on 250+250 vertices."""
    gaps = [0]*226 + [104]*3 + [103]*9
    for offset in (58, 10, 2, 1, 1, 1):
        gaps.extend((103-offset, 103+offset))
    assert len(gaps) == 250
    start = 0
    cols = [250]*250
    for width in gaps:
        assert 0 <= width <= 250
        for pos in range(start, start+width):
            cols[pos % 250] -= 1
        start += width
    rows = [250-v for v in gaps]
    assert sum(rows) == sum(cols) == 60025
    h = F(sum(cols), 500**2)
    q = F(sum(v*v for v in rows+cols), 500**3)
    return h, h-q, q-4*h*h


def projection_witnesses():
    """Analytical graphons outside the original split windows."""
    p = box("positive_defect", F(0))
    h, s = p["h"][0], p["sigma_min"][0]
    v = h-4*h*h-s
    assert finite_witness() == (h, s, v)
    u = h*h/(v+2*h*h)
    prob = 2*h/u
    assert 0 < u < F(1, 2) and 0 < prob < 1
    q = u*(prob/2)**2 + F(1, 2)*(u*prob)**2
    assert u*prob/2 == h and h-q == s and q-4*h*h == v
    a = F(".27")
    hv = a*(1-a)
    pv = box("variance", F(0))
    assert hv == pv["h"][0] and hv-4*hv*hv == pv["V_min"][0]
    return {"positive_defect": {"a": F(1, 2), "active_A": u, "probability": prob,
                               "h": h, "sigma": s, "V": v},
            "variance": {"a": a, "h": hv, "sigma": 0, "V": hv-4*hv*hv}}


def certificate():
    return {
        "domains": {k: box(k) for k in CENTERS},
        "outer_farkas": interval_farkas(),
        "positive_defect": [jensen_bound(e) for e in (EPS, F(".00005"), F(".001"))],
        "variance": variance_bound(),
        "free_split_ledger": {k: free_split_ledger(k) for k in CENTERS},
        "projection_only_witnesses": projection_witnesses(),
    }


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled.")
    data = certificate()
    encoded = json.dumps(data, default=str, indent=2, sort_keys=True) + "\n"
    if sys.argv[1:] == ["--write"]:
        ARCHIVE.write_text(encoded)
    elif len(sys.argv) != 1:
        raise SystemExit("usage: python3 -BS certify_joint_boxes.py [--write]")
    assert ARCHIVE.read_text() == encoded
    print("Outward Farkas sum", data["outer_farkas"]["sum"])
    for item in data["positive_defect"]:
        print("halfwidth", item["halfwidth"], "strict sigma gap", item["gap"])
    print("Strict variance gap", data["variance"]["gap"])
    for name, runs in data["free_split_ledger"].items():
        print(name, [(str(lo), str(hi)) for lo, hi, r in runs if r == "unresolved"])
    print("Two projection witnesses checked. Exact certificate matches archive.")
