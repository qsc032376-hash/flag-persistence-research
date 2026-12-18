"""No-search domain certificate. Only Fractions, integers, and pinned chart rows."""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
from math import isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parent
H = Q(".19459467983998")
SIGMA = Q(1, 10**3704)
B = Q(".0437272942214410")
SOURCE = {
    "global": ("651126e158cfe998f75b89461a34b84821d36d7338e1816c77fb6fb884bb0248", 76),
    "focused": ("06f6d7119adcae414e174fa8fd36a351c464b0948144c754c8f2d512cb9c87dd", 3),
}


def check(valid, details):
    if not valid:
        raise ValueError(details)


def benchmark_lower():
    # One realizable biclique schedule. Drop the positive tail.
    r = Q(".7623755319699")
    z = Q(3, 4)
    moment = Q(7, 12)
    coefficient = Q(1, 2)
    value = r*r/2+r/6
    for j in range(1, 41):
        moment = (j*moment-z**j/8)/(j+Q(3, 2))
        check(moment > 0, "radical moment")
        value += coefficient*(z**(j+1)/(j+1)+moment)*r**(2*j+3)/16
        coefficient *= Q(2*j-1, 2*j+2)
    check(value/(1+r)**4 > B, "strict benchmark lower")


def static_cap():
    u = Q("1.230852105874")
    t = (u**4-u**2+2*u)/(2*(1+u**2)**2)
    R = (3*u**7+11*u**5-43*u**3+48*u**2-3*u)/(96*(1+u**2)**4)
    # atan(1/u) through the positive term of degree 201, by Horner.
    acc = Q(1, 201)
    for j in reversed(range(100)):
        acc = Q(1, 2*j+1)-acc/(u*u)
    bound = H*t-H**2/2-R+acc/(32*u)
    cap = Q(".043727294221440456")
    check(Q(1,8) < H < Q(1,4) < t < Q(1,2), "static range")
    check(bound <= cap < B, "low-density upper")
    print("h <= .19459467983998, score <= .043727294221440456, strict margin", B-cap)


def grid(name):
    digest, size = SOURCE[name]
    raw = (ROOT.parent / (name+".chart.txt")).read_bytes()
    check(sha256(raw).hexdigest() == digest, name+" chart hash")
    header, *rows = raw.decode("ascii").splitlines()
    check(header == "x y h sigma D P kappa", "schema")
    listed = {tuple(map(int, row.split())) for row in rows}
    check(len(rows) == len(listed) == size, (name, "chart size"))
    global_grid = name == "global"
    n = 8 if global_grid else 16
    N = 8 if global_grid else 1
    for ix, ih, isigma, iD in product(range(n), range(N), range(N), range(n)):
        key = ix, 2*n-1-ix, ih, isigma, iD, 0, 0
        p = Q(ix,2*n), Q(ix+1,2*n)
        d = Q(iD,4*n), Q(iD+1,4*n)
        if global_grid:
            h = max(H,Q(ih,32)), Q(ih+1,32)
            s = max(SIGMA,Q(isigma,128)), Q(isigma+1,128)
            if not isigma:
                check(s[0] == SIGMA and 10**3704*s[0] == 1, "defect gate")
        else:
            h = Q(".24007"), Q(".24013")
            s = Q(".007576368"), Q(".007636368")
        if key in listed:
            check(h[0] <= h[1], "listed cell below gate")
            listed.remove(key)
            yield key, "listed"
        elif h[0] > h[1]:
            yield key, "below"
        else:
            yield key, ((p, h, d, s), ((1-p[1],1-p[0]), h, d, s))
    check(not listed, (name, "off-chart listed keys", listed))


def reduce_box(box):
    """Fixed contraction and ordered contradictions. No choice of subdivision."""
    (p,P),(h,U),(d,D),(s,S) = box
    p = max(p, 2*h)
    if p > P:
        return 'A', None
    b = 1-p  # upper bound for actual complement
    m = min(p*(1-p), P*(1-P))
    M = Q(1,4) if p <= Q(1,2) <= P else max(p*(1-p), P*(1-P))
    h, U = max(h, m-D), min(U, P/2, M-d/2)
    d, D = max(d, m-U), min(D, M, 2*(M-h))
    if h > U or d > D:
        return 'T', None
    i = max(Q(0), h+d-M)
    I = min(U+D-m, D/2, M-h, b*D, b*b/4)
    if i > I:
        return 'I', None
    if (1-2*P)*h > S:
        return 'Q', None
    V = h-4*h*h-s
    if V < 0:
        return 'V', None
    c = max(h-I, m-D, Q(0))
    if c*d > max(P,b)*(S+P*I):
        return 'C', None
    # Lower bound on the absolute value of (1-2p_actual)*h_actual-i_actual.
    gap = max(Q(0), (1-2*P)*h-I, (2*p-1)*(h if 2*p >= 1 else U)+i)
    spare = M*V-gap**2
    if spare < 0:
        return 'J', None
    if i > 0 and b > 0 and p > 0:
        # Only the root for the upper on the internal maximum degree is rounded.
        rad = b*b-4*i
        scale = 10**12
        top = Q(1+isqrt(rad.numerator*scale**2//rad.denominator), scale)
        check((top-Q(1,scale))**2 <= rad < top**2, "square root")
        G = (b+top)/2
        delta = (h+i)/b-max(G,D/p+Q(1,10)+P/2)
        if delta > 0:
            r = min(i/G, 1/(200*delta))
            if spare < M*r*delta**2:
                return 'E', None
    return None, ((p,P),(h,U),(d,D),(s,S))


def halves(box, code):
    axis = 'phd'.index(code)
    l, u = box[axis]
    check(l < u, "degenerate split")
    z = (l+u)/2
    return tuple(box[:axis]+(part,)+box[axis+1:] for part in ((l,z),(z,u)))


def verify_tree(key, box, transcript, counts):
    """Consume exactly one supplied prefix expression. No fallback subdivisions."""
    tokens = iter(transcript)

    def node(state):
        token = next(tokens, None)
        check(token is not None, (key, "missing node"))
        reason, contracted = reduce_box(state)
        if token in "phd":
            check(not reason, (key, "redundant split"))
            for child in halves(contracted, token):
                node(child)
        else:
            check(token == reason, (key, "invalid leaf", token, reason))
        counts[token] += 1

    node(box)
    check(next(tokens, None) is None, (key, "extra tokens"))


def replay(name):
    rows = iter((ROOT/(name+".proof")).read_text(encoding="ascii").splitlines())
    counts = Counter()
    below = listed = rejected = 0
    for key, entry in grid(name):
        if entry == "listed":
            listed += 1
        elif entry == "below":
            below += 1
        else:
            row = next(rows, "").split()
            check(len(row) == 6 and [int(x) for x in row[:4]] ==
                  [key[j] for j in (0,2,3,4)], (name, key, "proof key"))
            for orientation, tree in zip(entry, row[4:]):
                verify_tree(key, orientation, tree, counts)
            rejected += 1
    check(next(rows, None) is None, (name, "unconsumed proof rows"))
    total = below + listed + rejected
    check(total == (4096 if name == "global" else 256), name)
    forks = sum(counts[k] for k in "phd")
    leaves = sum(counts.values())-forks
    check(leaves == 2*rejected + forks, (name, "tree accounting"))
    print(name, "total", total, "low h", below, "contradictions", rejected, "listed", listed)
    print("orientations", 2*rejected, "splits", forks, "leaves", leaves,
          "rules", dict(sorted(counts.items())))


if __name__ == "__main__":
    benchmark_lower()
    static_cap()
    print("Exact positive gate sigma >= 10^-3704")
    for name in SOURCE:
        replay(name)
