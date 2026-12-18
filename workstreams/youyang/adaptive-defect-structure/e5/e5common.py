import gzip
from fractions import Fraction as Fr
import cover_joint_budgets as C
N = C.N
H0 = Fr(9729, 50000)              # certified static threshold (score_static.py)
H0N = 194580000                    # H0 * N
assert Fr(H0N, N) == H0
S_CRIT = H0 - 4*H0*H0              # sigma >= S_CRIT  =>  h <= H(sigma) <= H0

def load(name):
    foc = name == "focused"
    codes = gzip.decompress(open(f"joint_{name}.codes.gz", "rb").read()).decode()
    ax = C.axes(foc); keys = list(ax); shape = [len(ax[k]) for k in keys]
    return codes, ax, keys, shape

def cell(idx, ax, keys, shape):
    ii = []; r = idx
    for s in reversed(shape): ii.append(r % s); r //= s
    ii = ii[::-1]
    return [ax[k][i] for k, i in zip(keys, ii)]

def index_of(ii, shape):
    r = 0
    for i, s in zip(ii, shape): r = r*s + i
    return r
