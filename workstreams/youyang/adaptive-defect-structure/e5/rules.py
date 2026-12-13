"""All exclusion rules applied to a closed box (integer endpoints on the N=10^9 grid).
reject(box) returns a code or None:
  'S' score: every graph in the box has h <= H0, hence q < B*  (static envelope, score_static.py)
  PR #9 codes on the box shrunk to h >= H0: 'G','V','M','X','D','W'
  coupled Mantel rules: 'K','U','E'."""
from fractions import Fraction as Fr
import cover_joint_budgets as C
from coupled import coupled_reject
from e5common import N, H0N, S_CRIT

def reject(box):
    x, y, h, sg, d, p, k = box
    if h[1] <= H0N or Fr(sg[0], N) >= S_CRIT: return 'S'
    if h[0] < H0N: h = (H0N, h[1])
    b = [x, y, h, sg, d, p, k]
    c = C.classify(*b)
    if c != '?': return c
    return coupled_reject(b)

def split_all(box):
    import itertools
    parts = []
    for (l, r) in box:
        if r - l >= 2:
            m = (l + r)//2; parts.append([(l, m), (m, r)])
        else:
            parts.append([(l, r)])
    return [list(c) for c in itertools.product(*parts)]

def refine_reject(box, depth):
    """True if every leaf of the depth-level bisection is rejected (children cover the parent)."""
    if reject(box): return True
    if depth == 0: return False
    return all(refine_reject(ch, depth-1) for ch in split_all(box))
