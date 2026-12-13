"""Locate a parameter point (exact Fractions) in the PR #9 grids; returns every closed box index containing it."""
from fractions import Fraction as Fr
import itertools
import cover_joint_budgets as C
from e5common import N, index_of

def boxes_containing(pt, focused):
    ax = C.axes(focused); keys = list(ax); shape = [len(ax[k]) for k in keys]
    choices = []
    for k in keys:
        v = pt[k]*N
        cand = [i for i, (l, r) in enumerate(ax[k]) if l <= v <= r]
        if not cand: return []
        choices.append(cand)
    return [index_of(ii, shape) for ii in itertools.product(*choices)]
