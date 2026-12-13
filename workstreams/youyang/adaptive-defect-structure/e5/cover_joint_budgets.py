"""Outer cover for arbitrary triples of blocks X,Y,E. Python 3.10+, stdlib only.

All coordinates are exact multiples of 1/N. Internally c, P, G, h, V and
sigma use scale N**2 and w uses N**3. Each emitted code certifies a whole
closed box or records it as unresolved. No optimizer is used.
"""
from collections import Counter
import gzip
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import sys

N = 10**9
ARCHIVE = Path(__file__).with_name("joint_cover.json")
CODES = {
    "G": "geometry or total edge capacity",
    "V": "negative variance ceiling",
    "M": "degree moment on E",
    "X": "one-edge triple discrepancy",
    "D": "ordinary original hole budget",
    "W": "witness second moment",
    "?": "unresolved by this outer test",
}


def interval_grid(count, hi=N):
    assert hi % count == 0
    step = hi // count
    return [(j*step, (j+1)*step) for j in range(count)]


def axes(focused):
    # h and sigma in the focused cover are actual moments, not lower bounds.
    return {
        "x": interval_grid(16 if focused else 8, N//2),
        "y": interval_grid(32 if focused else 16),
        "h": [(240070000, 240130000)] if focused else interval_grid(8, N//4),
        "sigma": [(7576368, 7636368)] if focused else interval_grid(8, N//16),
        "D": interval_grid(16 if focused else 8, N//4),
        "P": interval_grid(16 if focused else 8, N//4),
        "kappa": interval_grid(8 if focused else 4),
    }


def classify(x, y, h, sigma, d, p, kappa):
    """D = missing original area X by Y, P = originals touching E."""
    xl, xu = x
    yl, yu = y
    if xl > yu or xl+yl > N:
        return "G"
    el, eu = max(0, N-xu-yu), N-xl-yl
    hl, hu = h
    sl, su = sigma
    dl, du = N*d[0], min(N*d[1], xu*yu)
    pl, pu = N*p[0], min(N*p[1], eu*N, N*hu)
    kl, ku = kappa
    # The maximum internal original mass on X,Y is (x*x+y*y)/4.
    cl = max(0, xl*yl-du, N*hl-pu-(xu*xu+yu*yu+3)//4)
    cu = min(xu*yu-dl, N*hu-pl)
    if dl > du or pl > pu or cl > cu:
        return "G"

    stationary = min(hu, max(hl, N//8))
    vmax = stationary*(N-4*stationary) - N*sl
    if vmax < 0:
        return "V"
    # G = integral_E f = P + internal E originals.
    rmax = min(pu, (eu*eu+3)//4)
    gap = max(0, pl-2*eu*hu, 2*el*hl-pu-rmax)
    if gap*gap > vmax*eu*(N-el):
        return "M"

    # z = y*O_XE + x*O_YE, w = integral_E deg_X deg_Y.
    zl, zu = xl*max(0, pl-rmax), yu*pu
    # |e*c - z + 2w| <= sigma. Work first with 2w.
    lower = max(0, zl-eu*cu-N*N*su)
    upper = zu-el*cl+N*N*su
    if lower > upper:
        return "X"
    lower = max(lower, 2*(zl-eu*xu*yu))
    upper = min(upper, 2*eu*du)
    if lower > upper:
        return "D"
    # kappa*e*D <= w <= sqrt(kappa)*e*D. Scale again by N.
    lower = max(N*lower, 2*kl*el*dl)
    if lower > N*upper or lower*lower > 4*ku*N*(eu*du)**2:
        return "W"
    return "?"


def cover(focused, save, write):
    grid = axes(focused)
    codes = bytearray()
    for cell in product(*grid.values()):
        codes.append(ord(classify(*cell)))
    name = "focused" if focused else "global"
    ledger = ARCHIVE.with_name("joint_" + name + ".codes.gz")
    if write:
        ledger.write_bytes(gzip.compress(bytes(codes), mtime=0))
    assert gzip.decompress(ledger.read_bytes()) == codes
    if save:
        Path("joint_" + name + ".codes").write_bytes(codes)
    counts = Counter(codes.decode("ascii"))
    assert counts["?"] and all(code in CODES for code in counts)
    print(name, len(codes), dict(sorted(counts.items())))
    return {"axis_order": list(grid), "axes": grid, "boxes": len(codes),
            "sha256": sha256(codes).hexdigest(), "counts": counts}


def contains_point(focused, values):
    """Check one exact input per axis, expressed as integers on the N grid."""
    cell = []
    for key, intervals in axes(focused).items():
        cell.append(next((l, r) for l, r in intervals if l <= values[key] <= r))
    assert classify(*cell) == "?"


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled.")
    if sys.argv[1:] not in ([], ["--write"], ["--codes"]):
        raise SystemExit("usage: python3 -BS cover_joint_budgets.py [--write|--codes]")
    # K_{1/2,1/2} with E empty, and the 500-vertex witness in the focused box.
    for focused in (False, True):
        contains_point(focused, dict(x=N//2, y=N//2, h=240100000,
                                     sigma=7606368, D=9900000, P=0, kappa=0))
    contains_point(False, dict(x=N//2, y=N//2, h=N//4, sigma=0, D=0, P=0, kappa=0))
    records = {"scale": N, "codebook": CODES}
    for key in ("global", "focused"):
        records[key] = cover(key == "focused", "--codes" in sys.argv, "--write" in sys.argv)
    encoded = json.dumps(records, sort_keys=True, indent=2) + "\n"
    if "--write" in sys.argv:
        ARCHIVE.write_text(encoded)
    assert encoded == ARCHIVE.read_text()
    print("Exact joint cover matches archive.")
