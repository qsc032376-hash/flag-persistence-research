"""Check stored endpoint prices and supplement the R6 ledger. No optimizer."""
import csv
import json
from pathlib import Path
from fractions import Fraction as Q
import sys
import io

if not __debug__:
    raise RuntimeError("assertions required")
ROOT = Path(__file__).resolve().parent
CERT = ROOT/"certificates"
M = 10**6
S = 10**10
A = Q(432584, M)
B = Q(567415, M)
AB = Q(245456, M)
B0 = Q(".04372729422144104836")
GOAL = Q(".043727")
assert (1-B)*B < AB
assert Q(".044832") > Q(".044831038869781378")
assert (CERT/"e6_price.log").read_text().find(
    "cover through .25 22415519434890689/500000000000000000") >= 0


def caps():
    h = Q(13, 64)
    for p, w in [(Q(".662"), Q(".77")), (Q(".612"), Q(1))]:
        c = 1-p
        assert p*c >= h and h*h > (p*c)**2/2 and p*p/2 < h/w
        J = p*p*h/2-h**3/(3*c*c)
        if w == 1:
            margin = (4*p-2)*B0-J
        else:
            margin = GOAL-Q(".044832")*(c+p*w)**4/w**2-(1-w)*J
        assert margin > 0
        print("independent-set cap", p, "strict surplus", margin)


def bins(n, l, r, s, P):
    assert n in (500, 1000) and (P*n).denominator == 1
    C = (r+AB-s)/2
    data = []
    for i in range(int(P*n)):
        x, y = Q(i, n), Q(i+1, n)
        U = min(P, 1-x)
        if x:
            U = min(U, r/x, (C+min(max(1-B-x, y-A), max(1-A-x, y-B)))/x)
            if x >= 1-B:
                U = min(U, C/A)
            if x >= 1-A:
                U = min(U, C/B)
            if y <= B:
                t = B if y <= A else A
                v, w = t/(1-x), (t+Q(1, M))/(1-y)
                assert Q(1, 2) < v <= w <= 1
                U = min(U, (C-2*v*(1-w)*l)/(v*(2*v-1)*x))
        L = max(0, l-(1-x)**2/4, 2*l-P*(1-x))/y
        data.append((x, y, L, U))
    for _ in range(12):
        hi = max((y for x, y, L, U in data if L <= U), default=0)
        if not hi or hi == P:
            break
        P = hi
        data = [(x, y, max(L, (2*l-P*(1-x))/y), min(U, P))
                for x, y, L, U in data]
    return data


def check(s, D, p, slab):
    a, b, n, prices = slab
    l, r, P = Q(a, M), Q(b, M), Q(p, 1000)
    assert Q(13, 64) <= l < r <= Q(1, 4) and p in (612, 662)
    data = bins(n, l, r, Q(s, M), P)
    assert all(isinstance(x, int) and x >= 0 for x in prices)
    m = len(data)
    if not prices:
        prices = [0]*(1+2*m)
    assert len(prices) == 1+2*m
    theta = prices[0]
    base = (1-(Q(D, M)+Q(theta, S))/l)*S*S//1
    base = int(base)
    cells = []
    for i, (x, y, L, U) in enumerate(data):
        if L > U:
            continue
        u, v = prices[1+i], prices[1+m+i]
        # All rounding is down on favorable terms, up on feasibility caps.
        constant = int((Q(theta, S)/y-y)*S*S//1 + (v*L-u*U)*S//1)
        edge = int(-((P*x-y*U)*S//1))
        cells.append((int(x*S), int(y*S), u, v, constant, edge))
    t = int((2*l-P)*S)
    count, worst = 0, S*S
    for i, (x, y, u, v, ci, ei) in enumerate(cells):
        for z, w, f, g, cj, ej in cells[i:]:
            if x+z > S:
                break
            if ei+ej < t:
                continue
            val = base+ci+cj+u*z-v*w+f*x-g*y
            assert val > 0, (s, D, p, a, b, n, x, z, val)
            worst = min(worst, val)
            count += 1
    return count, worst


def receipts():
    for k, (s, D, p, slabs) in enumerate(json.loads((CERT/"endpoint.json").read_text()), 1):
        assert all(a[1] == b[0] for a, b in zip(slabs, slabs[1:]))
        sums, margins = zip(*(check(s, D, p, slab) for slab in slabs))
        gap = Q(min(margins), S*S)
        name = "A" if p == 662 else "G"
        idcode = name+str(k)
        print(idcode, s, D, p, slabs[0][0], slabs[-1][1], len(slabs), sum(sums), gap)
        yield (idcode, Q(s, M), Q(D, M), Q(slabs[0][0], M), Q(slabs[-1][1], M), gap)


def overlay(rules):
    with (ROOT/"remaining_boxes_v5.csv").open() as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == len(set(x["id"] for x in rows)) == 416
    totals = []
    for scope, base in [("all", 405), ("global", 392)]:
        ids = []
        count = 0
        for r in rows:
            k = "status_"+scope
            rule = "inherited"
            status = r[k]
            margin = score = ""
            if status in ("OPEN", "SPLIT"):
                count += 1
                l, a, b, D = [Q(r[key+"_v5_"+scope]) for key in
                              ("s_lo", "h_lo", "h_hi", "sigma_weak_hi")]
                for label, s, delta, x, y, gap in sorted(rules):
                    if label[0] == "G" and scope == "all":
                        continue
                    if s <= l and D <= delta and x <= a and b <= y:
                        rule = label
                        if label[0] == "A":
                            score, margin = GOAL, B0-GOAL
                            status = "CLOSED-ALL"
                        else:
                            margin = gap
                            status = "CLOSED-GLOBAL"
                        ids.append(int(r["id"]))
                        break
            r["final_"+scope] = status
            r["endpoint_rule_"+scope] = rule
            r["endpoint_score_"+scope] = score
            r["endpoint_margin_"+scope] = margin
        assert count == base
        print(scope, "additional whole IDs", ids, "remaining", count-len(ids))
        totals.append(count-len(ids))
    file = ROOT/"boxes_final.csv"
    buf = io.StringIO()
    w = csv.DictWriter(buf, list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    if sys.argv[1:] == ["--write"]:
        file.write_bytes(buf.getvalue().encode())
    assert file.read_bytes() == buf.getvalue().encode()
    return totals


if __name__ == "__main__":
    caps()
    overlay(list(receipts()))
