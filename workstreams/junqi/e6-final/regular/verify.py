"""Fixed dual certificate for regular original degree 7/16. No path search."""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path

T = 64
S = T*T
K = S//8


def check(valid, label):
    if not valid:
        raise ValueError(label)


def corners(i):
    # (active, strong), both scaled by S. Only the last strong coordinate
    # may be rounded down, by less than 1/S in unscaled units.
    x = i*T
    line = [(x, x), (S, S)]
    if x*x <= 2*K*S:
        return line + [(max(x, 4*i*i), 0), (S, 0)]
    rad = x*x - 2*K*S + K*K
    w = isqrt(rad)
    check(w*w <= rad < (w+1)*(w+1), "root enclosure")
    return line + [(S, K+w)]


def verify():
    check(Q(7,16) > Q(2,5) and 1-2*Q(7,16) == Q(K,S), "degree")
    rows = Path(__file__).with_name("potential.txt").read_text(encoding="ascii").splitlines()
    check(len(rows) == T+1, "table height")
    codes = [list(map(int, row.split())) for row in rows]
    check(all(len(row) == i+1 and all(c >= 0 for c in row)
              for i, row in enumerate(codes)), "triangular shape")
    check(codes[0][0] == 0, "initial potential")

    def potential(i, j):
        if i < j:
            i, j = j, i
        return codes[i][j] // 8

    points = [corners(i) for i in range(T+1)]
    checks = 0
    for i, row in enumerate(codes):
        for j, entry in enumerate(row):
            if i == 0:
                continue
            take_a, take_b, eps = entry & 1, (entry >> 1) & 1, (entry >> 2) & 1
            here = potential(i, j)
            for a in points[i]:
                for b in points[j]:
                    r, t = a[take_a], b[take_b]
                    w = ((S-r)*(S-t) + K*(r-a[1]+t-b[1]) + eps*K*(r+t-S))
                    check(here-potential(i-1, j) >= (2*i-1)*w, ("A", i, j, a, b))
                    checks += 1
                    if j:
                        check(here-potential(i, j-1) >= (2*j-1)*w, ("B", i, j, a, b))
                        checks += 1
    nominal = Q(63, 2048) + Q(potential(T,T), 32*T*T*S*S)
    window = Q(7*(2*T-1), 128*T*T)
    rounding = Q(1, 64*S)
    total = nominal + window + rounding
    check(total == Q(95420690617, 2199023255552) < Q(".04372"), "regular cap")
    return nominal, window, rounding, total, checks


if __name__ == "__main__":
    nominal, window, rounding, total, checks = verify()
    print("Regular degree 7/16, T =", T, "local inequalities", checks)
    print("nominal", nominal, "window", window, "rounding", rounding)
    print("total", total, "margin to .04372", Q(".04372") - total)
