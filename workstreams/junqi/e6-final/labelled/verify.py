"""No-search replay, with independent post-step triangle tests and negative controls."""
from dataclasses import replace
from fractions import Fraction as F
from itertools import combinations
from labelled import Cut, Prefix, Rejection, clock_increments, pairs


def check(ok, message):
    if not ok:
        raise AssertionError(message)


def rejected(name, reason, call):
    try:
        call()
    except Rejection as ex:
        check(reason in str(ex), (name, ex))
        print("REJECT", name, "-", ex)
    else:
        raise AssertionError(name)


def direct(prefix, order, inserted=()):
    """Recompute live labels directly, without the reverse-cover representation."""
    H = prefix.original
    J = set(H).union(inserted)
    score = 0
    for f in order:
        check(f in prefix.actions and f not in J, f)
        J.add(f)
        dead = set()
        for u, v, w in combinations(sorted(prefix.sides[0] | prefix.sides[1]), 3):
            triangle = {(u, v), (u, w), (v, w)}
            if triangle <= J:
                dead.update(triangle)
        score += len(H - dead)
    return score


def weak(prefix, states):
    for s in states:
        check(s == prefix.state(s.inserted), "not locally feasible")
    for s, t in zip(states, states[1:]):
        check(t.live <= s.live, "live labels increase")
        for a, b in zip(s.present_cut.counts, t.present_cut.counts):
            check(a <= b, "clock reversal")
        for a, b in zip(s.present_cut.active, t.present_cut.active):
            check(len(a) <= len(b), "support size reversal")


def archival_regressions():
    """Both CHRONOLOGY.md examples, with no call to the archived verifier."""
    a, b, p, r = map(F, (".43", ".57", ".05", ".02"))
    zero = F(0)

    def integral(start, end, holes0=zero, holes1=zero):
        # Multiply the live quadratic and ds/dt in the monomial basis.
        x, y = start
        dx, dy = end[0]-x, end[1]-y
        check(0 <= x <= x+dx <= a and 0 <= y <= y+dy <= b, "bad radii")
        live = ((a-x)*(b-y)-holes0,
                -(b-y)*dx-(a-x)*dy+holes0-holes1, dx*dy)
        check(live[1] <= 0 and live[1]+2*live[2] <= 0 and sum(live) >= 0,
              "live polynomial not nonnegative and decreasing")
        rate = (x*dx+y*dy, dx*dx+dy*dy)
        return sum(c*d/(i+j+1) for i,c in enumerate(live)
                   for j,d in enumerate(rate))

    def radii(z):
        return tuple(q*q/2 for q in z)

    # The first false path loses a side clock at constant total internal time.
    left, right = (zero, F(".5125")), (F(".1435"), F(".492"))
    turn = F(".32"), right[1]
    check(sum(v*v for v in left) == sum(v*v for v in right), "switch time")
    check(p*r*(1-p-r) == F(".00093"), "one-hole defect")
    check(a*(b-left[1]) == F(".024725") >
          (a-right[0])*(b-right[1]) == F(".022347"), "switch lives")
    q = ((a*b)**2-(p*r)**2)/2
    q += integral((zero, zero), (zero, r), p*r, zero)
    q += integral((zero, r), left)
    q += integral(right, turn) + integral(turn, (a, b))
    check(q == F(87501755957, 2000000000000) > F(".043728"), "pseudo-score")
    print("PASS CHRONOLOGY 1 exact pseudo-score", q)
    rejected("CHRONOLOGY 1", "decreasing side clock",
             lambda: clock_increments(radii(left), radii(right)))

    # Use 100 actual labels to test the second path at the switch and both endpoints.
    # Only set masses and lives are read off this finite lift. Times use the limit.
    A, B = frozenset(range(43)), frozenset(range(43, 100))
    S1, S2, S3 = map(frozenset, (range(4), range(4, 7), range(7, 10)))
    T1, T2, T3 = map(frozenset, (range(43, 47), range(47, 49), range(49, 51)))
    holes = frozenset((i, j) for S, T in ((S1,T1), (S2,T2), (S3,T3))
                      for i in S for j in T)
    P = Prefix(A, B, {(i,j) for i in A for j in B} - holes)
    check(F(len(holes), 10000) == F(".0028"), "three-hole mass")
    filled = P.state(holes)

    def checkpoint(W,Z):
        s = P.state(holes | pairs(W) | pairs(Z))
        check(s.present_cut.active == (W,Z), "clique realization")
        expected = frozenset((i,j) for i,j in P.original if i not in W and j not in Z)
        check(s.live == expected, "fill-first live labels")
        return s

    t, h, f = map(F, (".04", ".02", ".03"))
    initial = checkpoint(frozenset(), T1)
    before = checkpoint(frozenset([4, 5]), T1)
    after = checkpoint(frozenset([0, 1]), T2 | T3)
    final = checkpoint(S1, T2 | T3)
    L1, L2 = a*(b-t)-2*f*h, (a-t)*(b-t)
    check(F(len(initial.live),10000) == L1 and F(len(final.live),10000) == L2,
          "archive endpoint lives")
    check(before.present_cut.counts == after.present_cut.counts and
          len(before.live) == len(after.live) and
          len(initial.live) > len(before.live) > len(final.live), "continuous switch")
    for s, u in zip((initial,before,after), (before,after,final)):
        clock_increments(s.present_cut.counts[:2], u.present_cut.counts[:2])
    # At x=0 and x=.04 the A supports are nested, isolating the forbidden B swap.
    rejected("CHRONOLOGY 2", "side 1 changed old labels",
             lambda: P.lift_supports([s.present_cut
                                      for s in (P.state(),filled,initial,final)]))

    def g(x, k):
        return 2*f*h + (t-f)*k - x*max(k,h)

    check(g(h,zero) == g(h,t) == (a-h)*(b-t)-F(len(before.live),10000),
          "hole debit at switch")
    fake = integral((zero,t), (h,t), g(zero,zero), g(h,zero))
    fake += integral((h,t), (t,t), g(h,t), g(t,t))
    gaps, losses = [], []
    for k in (zero, h, t):  # both expressions affine on either side of h
        gaps.append(3*(g(zero,k)-2*f*h)+g(t,k))
        losses.append(fake-integral((zero,t), (t,t), g(zero,k), g(t,k)))
    check(min(gaps) == gaps[0] == F(".0004"), "sharp weighted endpoint loss")
    check(min(losses) == losses[2] == F(1,37500000) and
          losses[0] == F(1,7500000), "sharp integrated loss")
    # Equality at the two cuts and equality for the integral use different supports.
    sharp_end = checkpoint(S2 | frozenset([7]), T1)
    sharp_start = checkpoint(frozenset(), T2 | T3)
    check(L2-F(len(sharp_end.live),10000) == min(gaps), "attained endpoint loss")
    check(F(len(sharp_start.live),10000) == a*(b-t)-g(zero,t), "attained start")
    P.window(initial, sharp_end)
    P.window(sharp_start, after)
    P.window(after, final)
    print("PASS CHRONOLOGY 2 maxima", L1, L2, "weighted loss", min(gaps),
          "integrated loss", min(losses))


def negatives():
    # Five vertices are necessary for an A insertion and a B label switch.
    P = Prefix(range(2), range(2, 5), [(a, b) for a in range(2) for b in range(2, 5)])
    s, t = P.state([(2, 3)]), P.state([(0, 1), (3, 4)])
    path = [P.state(), s, t]
    weak(P, path)
    rejected("no B event, swapped B labels", "side 1 changed old labels",
             lambda: P.lift_supports([z.present_cut for z in path]))
    rejected("no B event, replaced B edge", "lost actions", lambda: P.chain(path))

    # Monotone active sets and even individual degrees still allow a false splice.
    P = Prefix([0, 1], [2, 3], [(1, 2)])
    s, t = P.state([(0, 3)]), P.state([(0, 2), (1, 3)])
    path = [P.state(), s, t]
    weak(P, path)
    check(s.present_cut.active == t.present_cut.active, "supports changed")
    for x in range(4):
        check(sum(x in f for f in s.inserted) <= sum(x in f for f in t.inserted),
              "vertex degree decreased")
    P.lift_supports([z.present_cut for z in path])
    rejected("cross labels replaced", "lost actions", lambda: P.chain(path))
    rejected("reused cross fill", "duplicate edge", lambda: P.lift_supports(
        [z.present_cut for z in path], cross_orders=[[(0, 3)], [(0, 3)]]))
    _, orders = P.lift_supports([z.present_cut for z in path],
                                cross_orders=[None, [(0, 2)]])
    check(orders[0] == ((0, 3),) and orders[1] == ((0, 2),), "future reservation")

    # Even if all the action labels are forgotten, one fill cannot kill three
    # matching originals. Both snapshots below have identical active sets.
    P = Prefix(range(3), range(3, 6), [(0, 3), (1, 4), (2, 5)])
    common = [(0, 1), (3, 4), (4, 5)]
    s = P.state(common + [(0, 5)])
    t = P.state(common + [(0, 4), (2, 4)])
    weak(P, [P.state(), s, t])
    check(s.present_cut.active == t.present_cut.active and
          len(s.live) == 3 and len(t.live) == 0, "wrong matching projection")
    rejected("no lift even after forgetting all action labels", "incident bound 2",
             lambda: P.drop_cap(s.live, t.live, (0, 0, 1)))

    # No cross fills. All labels keep their active status, but one action disappears.
    P = Prefix([0], range(1, 5), [(0, b) for b in range(1, 5)])
    s = P.state([(1, 2), (3, 4)])
    t = P.state([(1, 3), (2, 4), (3, 4)])
    weak(P, [P.state(), s, t])
    check(s.present_cut.active == t.present_cut.active, "supports changed")
    rejected("internal labels replaced", "lost actions", lambda: P.window(s, t))
    # Each adjacent pair of layers has a valid transition using a different middle.
    m = P.state([(1, 3), (2, 4)])
    first = P.state([(1, 2)])
    check(m.present_cut == s.present_cut and m.live == s.live,
          "middle projected observations differ")
    P.window(first, s)
    P.window(m, t)
    weak(P, [P.state(), first, s, t])
    rejected("adjacent windows cannot splice", "lost actions", lambda: P.window(first, t))
    rejected("forged cover", "endpoint disagrees", lambda: P.window(
        s, replace(t, missing=s.missing)))
    rejected("forged live set", "endpoint disagrees", lambda: P.window(
        s, replace(t, live=P.original)))

    # K_3 plus an isolated vertex is the complement of a triangle-free star.
    P = Prefix(range(4), [4], [(0, 1), (0, 2), (0, 3)])
    rejected("forbidden activating pairs", "cannot be activated",
             lambda: P.lift_supports([P.state().suffix_cut,
                 Cut((2, 0, 0), (P.sides[0], frozenset()))], mode="suffix"))
    # Two odd components with no isolated vertex force four edges, not three.
    P = Prefix(range(6), [6], [(a, b) for a in range(3) for b in range(3, 6)])
    cuts = [P.state().suffix_cut, Cut((3, 0, 0), (P.sides[0], frozenset()))]
    rejected("two odd components", "edge-cover minimum",
             lambda: P.lift_supports(cuts, mode="suffix"))


def positives():
    # A triangle-free prefix with an internal original on each side.
    P = Prefix(range(3), range(3, 6), [(0, 1), (3, 4), (0, 3), (1, 5), (2, 4)])
    cuts = [P.state().present_cut,
            Cut((1, 0, 1), (P.sides[0], frozenset({3, 4}))),
            Cut((1, 0, 2), (P.sides[0], frozenset({3, 4}))),
            Cut((2, 2, 6), P.sides)]
    states, orders = P.lift_supports(cuts, cross_orders=[[(0, 4)], [(2, 3)], None])
    result = P.chain(states, orders, complete=True)
    h = len(P.original)
    check(result.witness_score == h*(h+1)//2 + direct(P, result.order), result)
    windows = 0
    for i in range(len(states)):
        for j in range(i, len(states)):
            order = sum(orders[i:j], ())
            w = P.window(states[i], states[j], order)
            check(w.witness_score == direct(P, order, states[i].inserted), w)
            windows += 1
    check(result.upper-result.lower <= (max(map(len, orders))-1)*h, result)
    print("PASS complete chain", result)
    print("PASS all checkpoint windows including empty windows", windows)
    rejected("wrong order", "does not realize", lambda: P.window(
        states[0], states[1], reversed(orders[1])))
    rejected("one event twice", "duplicate edge", lambda: P.window(
        states[0], states[1], orders[0] + orders[0]))
    # Force the greedy matching to need the three-edge or five-edge exchange.
    for n, H, expected in [
        (4, [(2, 3)], {(0, 2), (1, 3)}),
        (6, [(0, 5), (1, 5), (2, 4), (3, 4), (4, 5)], {(0, 2), (1, 4), (3, 5)}),
    ]:
        P = Prefix(range(n), [n], H)
        states, orders = P.lift_supports([P.state().suffix_cut,
            Cut((n//2, 0, 0), (P.sides[0], frozenset()))], mode="suffix")
        check(set(orders[0]) == expected, orders)
        P.chain(states, orders)
        print("PASS activating matching", orders[0])
    P = Prefix([0, 1], [], [(0, 1)])
    check(P.chain([P.state()], complete=True).witness_score == 1, "empty suffix")
    print("PASS empty suffix")


if __name__ == "__main__":
    archival_regressions()
    negatives()
    positives()
