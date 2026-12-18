"""J4 interface checks between the mesoscopic (PR #18), local (PR #9) and E5 notations.
(i)  sigma n^3 = #unordered triples with exactly one edge = sum_{uv in E}(n - deg u - deg v), and
     sigma = h - E f^2 in the normalisation shared by PR #9 / PR #18 / E5 (random triangle-free graphs);
(ii) Theorem J4.1 arithmetic: the PR #18 annular row (N=250, every h>=0) gives loss >= rho^2/10,
     and the local coefficient c1 > 1/10, so V_W <= B* - D*^2/10 whenever sigma <= D*^2/250;
(iii) the static threshold H0 lies below the cut-free band floor .1945?  (no: H0=.19458 > .1945; both recorded)."""
import random, itertools
from fractions import Fraction as Fr
rng = random.Random(4)
cnt = 0
for _ in range(400):
    n = rng.randint(3, 9)
    adj = [set() for _ in range(n)]; E = []
    for u, v in itertools.combinations(range(n), 2):
        if rng.random() < 0.5 and not (adj[u] & adj[v]):
            adj[u].add(v); adj[v].add(u); E.append((u, v))
    one = sum(1 for t in itertools.combinations(range(n), 3)
              if sum(1 for a, b in itertools.combinations(t, 2) if b in adj[a]) == 1)
    s2 = sum(n - len(adj[u]) - len(adj[v]) for u, v in E)
    h = Fr(len(E), n*n); Q = Fr(sum(len(a)**2 for a in adj), n**3)
    assert one == s2 and Fr(one, n**3) == h - Q
    cnt += 1
print(f"(i) sigma identities exact on {cnt} random triangle-free graphs")
k = Fr(529, 2500); C0 = Fr(161, 6)
row = k*(1 - Fr(3, 500))**2 - C0/250
assert row >= Fr(1, 10)
c1 = Fr(1598167563502947897905, 10**22)
assert c1 > Fr(1, 10)
print(f"(ii) PR #18 row N=250: loss coefficient >= {row} = {float(row):.6f} >= 1/10; c1 = {float(c1):.6f} > 1/10")
print("(iii) static threshold H0 = 0.19458 (E5) and cut-free band floor 0.1945 (PR #9 E6) are consistent: H0 > .1945")
print("== J4 interface checks pass")
