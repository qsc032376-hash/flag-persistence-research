"""Rational comparisons used in (P), uniform over the full interval 0 < d <= a."""
from fractions import Fraction as F

alo, ahi = F(432,1000), F(433,1000)
blo, bhi = 1-ahi, 1-alo
R, gamma = F(48,100), F(1,50000)
c = F(1,10**14)
eps = c*ahi**6
ke = 8*ahi*c*ahi**5
volume = (ahi**2+bhi**2)/2

# Lower bounds for the early and terminal excursions, divided by d^3.
assert F(1,100)*(F(49,100)*(blo-F(49,100))-3*ahi**2/16)>gamma
assert F(1,1000)/ahi>F(1,500) and alo/(256*bhi)>F(1,500)
terminal = F(1,500*32)*11*alo/(32*16)
early = gamma/(128*ahi**2)
assert min(terminal, early)>F(1,2*10**6)>F(1,10**7)
assert volume<F(256,1000) and 3*volume<1

# eps/d <= c*ahi^5, eta >= d/500, zeta >= d/(4*ahi).
assert c*ahi**5 < (blo-R)/(4*ahi)
assert 500*c*ahi**5<F(1,2000)
assert ke<F(1,1000)
assert 32*ahi**2*c*ahi**3<F(3,8)  # Lambda K eps / d
assert volume*eps<gamma
# (1-zeta)(a-d/128) >= a-d/2.
assert F(1,4)+F(1,128)<F(1,2)
# s/(1-d/(4a)) <= s+d/2 follows from s+d/2 <= a.
# Fiber trims in the three relevant ranges.
q = F(4799,10000)
assert R**2-2*bhi*eps>q*q
assert 2*(bhi-q)/(R+q)<F(38,100)
ratio = 1+F(1,1999)  # max active mass divided by radius for small g
assert 2*(ratio-F(1,2))/F(3,2)<F(67,100)
assert ratio/(2-ratio)<F(101,100)
assert F(2,8)/(F(15,16)+F(7,8))<F(60,100)

# Lambda*d <= 4*ahi. The late part of the debit must exceed .205.
assert 4*ahi/256 < (blo-2*eps)/2
early_charge = (4*ahi*ahi/128**2+F(3,8)*ahi*ke)/2
late_charge = F(139,100)*(ahi**2+bhi**2-R**2)/2
assert early_charge<F(1,1000) and late_charge<F(195,1000)
assert alo**2*(R**2-2*bhi*eps)>(F(205,1000)+ahi*eps)**2
assert 128*ahi**2*c*ahi**3<F(1,4)

print("All rational enclosures for (P) passed.")
print("Normalized excursion lower bounds (early, terminal):", early, terminal)
print("Maximum late-region charge:", late_charge)
print("Maximum cubic error divided by D^2:",128*ahi**2*c*ahi**3)

rho = eps/alo
assert min(terminal,early)>F(2,10**7)
assert volume*(3+rho)<2
assert (4*ahi+rho*ahi)/256 < (blo-2*eps)/2
assert 32*ahi**2*c*ahi**3+(c*ahi**5/alo)*R<F(3,8)
assert early_charge+late_charge+volume*rho<F(205,1000)
assert (rho/2+128*ahi**2*c*ahi**3+32*rho*ahi*c*ahi**4)<F(1,4)
print("All rational internal-original slack inequalities passed.")


def check_live_internal_vertices(a, b):
    from itertools import combinations

    vertices = set(range(a+b))
    side_a = set(range(a))
    side_b = vertices-side_a
    pairs = list(combinations(sorted(vertices), 2))
    cuts = [index for index,(i,j) in enumerate(pairs) if i in side_a and j in side_b]
    internals = [index for index,(i,j) in enumerate(pairs) if i in side_b and j in side_b]
    all_bits = (1<<len(pairs))-1
    cross = sum(1<<index for index in cuts)
    prefixes = 0
    states = 0

    for cross_set in range(1<<len(cuts)):
        c_edges = [cuts[j] for j in range(len(cuts)) if (cross_set>>j)&1]
        c_mask = sum(1<<index for index in c_edges)
        c_graph = {v:set() for v in vertices}
        for index in c_edges:
            i,j = pairs[index]
            c_graph[i].add(j)
            c_graph[j].add(i)
        if any(not c_graph[j] for j in side_b):
            continue
        max_missing = max(b-len(c_graph[i]) for i in side_a)
        for subset in range(1,1<<len(internals)):
            i_edges = [internals[j] for j in range(len(internals)) if (subset>>j)&1]
            graph = {v:set(c_graph[v]) for v in vertices}
            for index in i_edges:
                i,j = pairs[index]
                graph[i].add(j)
                graph[j].add(i)
            if any(graph[i]&graph[j] for i in vertices for j in graph[i]):
                continue
            assert max(len(graph[v]&side_b) for v in side_b)<=max_missing
            prefixes+=1
            prefix=c_mask|sum(1<<index for index in i_edges)
            available=all_bits^prefix
            suffix=available
            while True:
                current=prefix|suffix
                present={v:set() for v in vertices}
                for index,(i,j) in enumerate(pairs):
                    if (current>>index)&1:
                        present[i].add(j)
                        present[j].add(i)
                live=sum(not(present[pairs[i][0]]&present[pairs[i][1]]) for i in i_edges)
                holes=(cross&~current).bit_count()
                assert a*live <= max_missing*holes
                states+=1
                if not suffix:
                    break
                suffix=(suffix-1)&available
    return prefixes, states


tallies = [check_live_internal_vertices(a,b) for a,b in ((2,2),(2,3),(3,2),(3,3))]
print("Live-internal capacity checks:",sum(v[0] for v in tallies),"prefixes,",
      sum(v[1] for v in tallies),"suffix states.")
