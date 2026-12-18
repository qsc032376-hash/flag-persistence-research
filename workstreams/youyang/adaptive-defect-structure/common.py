"""Shared exact helpers (standard library only)."""
import subprocess, os, itertools
from functools import lru_cache

HERE = os.path.dirname(os.path.abspath(__file__))
BIN = os.path.join(HERE, "qstar")


def build():
    src = os.path.join(HERE, "qstar.cpp")
    if not os.path.exists(BIN) or os.path.getmtime(BIN) < os.path.getmtime(src):
        subprocess.check_call(["g++", "-O2", "-std=c++17", "-o", BIN, src])


def qstar_batch(instances):
    """instances: list of (n, edges, extra) ; returns list of tuples of ints."""
    build()
    lines = []
    for n, edges, extra in instances:
        parts = [str(n), str(len(edges))] + [f"{u} {v}" for u, v in edges]
        if extra is not None:
            parts += [str(len(extra))] + [f"{u} {v}" for u, v in extra]
        lines.append(" ".join(parts))
    out = subprocess.run([BIN], input="\n".join(lines) + "\n", capture_output=True,
                         text=True, check=True).stdout.split("\n")
    return [tuple(int(t) for t in l.split()) for l in out if l.strip()]


def kappa(e):
    """least k >= 0 with C(k,2) >= e."""
    k = 0
    while k * (k - 1) // 2 < e:
        k += 1
    return k


@lru_cache(maxsize=None)
def Sstar(p, q):
    """max over lattice paths of internal-edge counts of sum (p-kappa(eA))(q-kappa(eB))."""
    NA, NB = p * (p - 1) // 2, q * (q - 1) // 2
    w = lambda ea, eb: (p - kappa(ea)) * (q - kappa(eb))
    best = [[0] * (NB + 1) for _ in range(NA + 1)]
    for ea in range(NA, -1, -1):
        for eb in range(NB, -1, -1):
            if ea == NA and eb == NB:
                continue
            c = []
            if ea < NA:
                c.append(w(ea + 1, eb) + best[ea + 1][eb])
            if eb < NB:
                c.append(w(ea, eb + 1) + best[ea][eb + 1])
            best[ea][eb] = max(c)
    return best[0][0]


def biclique_Q(p, q):
    h = p * q
    return h * (h + 1) // 2 + Sstar(p, q)


def bip_edges(p, q, missing=()):
    miss = set(missing)
    return [(i, p + j) for i in range(p) for j in range(q) if (i, j) not in miss]
