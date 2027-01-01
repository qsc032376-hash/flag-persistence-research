"""H59. Exact discrete controls. See the proofs for continuum statements."""
from fractions import Fraction as Q
from collections import Counter
from itertools import product

if not __debug__:
    raise RuntimeError("assertions required")


def support(d):
    n = 3**d
    s = {sum(b*3**j for j, b in enumerate(v)) for v in product(range(2), repeat=d)}
    m = len(s)
    assert m == 2**d and 2*max(s) < n
    # Translate k to 0. For each f the row triggers and column
    # triggers have precisely the same unique residue.
    exact, extended = Counter(), Counter()
    for j in {(2*a) % n for a in s}:
        rows = s & {(j-c) % n for c in s}
        cols = {c for c in s if (j-c) % n in s}
        assert rows == cols and len(rows) == 1
        for i in rows:
            for col in cols:
                exact[(col-i) % n] += 1
            for col in s:
                extended[(col-i) % n] += 1
    assert exact == {0:m} and sum(extended.values()) == m*m
    assert max(extended.values()) == m
    # Two output auxiliary restrictions each multiply the density by 4.
    assert max(Q(c,m)*4*4/16 for c in extended.values()) == 1
    b = Q(m,16*n)
    h, x = 2*b, 2*b*b
    restricted = h/(16*n)
    broadened = b*(h/4)/16
    assert restricted == x/m and broadened == x/64
    assert (restricted < broadened) == (m > 64)
    print("midpoint N",n,"M",m,"x",x,"exact cap",restricted,"replacement lower",broadened)


def arms(n):
    # Local midpoint cell. Integrate 2*n-scaled ranks at midpoints.
    # n clones of k and j, n each of i and ell.
    # Every edge through the common residue is constrained.
    h = 2*n
    levels = list(range(0,h+1,2))
    def saved(q):
        return sum(r for r in range(1,h,2) if r <= q)
    for q in levels:
        assert Q(saved(q),n) == Q(q*q,2*h)
    eq = total = 0
    for cost in product(levels, repeat=n*n):
        row = sum(saved(min(cost[k*n:k*n+n])) for k in range(n))
        col = sum(saved(min(cost[j::n])) for j in range(n))
        assert (row+col)*h <= sum(c*c for c in cost) <= h*sum(cost)
        eq += (row+col == sum(cost))
        total += 1
    assert eq == 2
    print("midpoint cell",n,"price arrays",total,"neutral",eq)


def dual():
    # Abstract slot test. Two paths of lengths 2 and 3 with identical ends.
    edges = [(0,3),(3,6),(0,2),(2,4),(4,6)]
    vertices = sorted(set(sum(([u,v] for u,v in edges), [])))
    lag = Q(7,2)
    assert all(lag/2 < v-u < lag for u,v in edges)
    covers = [sum(z.values()) for t in product([0,Q(1,2),1],repeat=5)
              for z in [dict(zip(vertices,t))] if all(z[u]+z[v]>=1 for u,v in edges)]
    assert min(covers) == Q(5,2)
    for v in vertices:
        assert sum(Q(1,2) for e in edges if v in e)==1
    bad = [(0,3),(3,6),(2,4)]
    assert all(len(set(col))==3 for col in zip(*bad)) and len(bad)>min(covers)
    for a in product([0,Q(1,2),1,2], repeat=5):
        load = {v:sum(b for b,e in zip(a,edges) if v in e) for v in vertices}
        trimmed = [Q(b)/max(1,load[u],load[v]) for b,(u,v) in zip(a,edges)]
        assert all(sum(b for b,e in zip(trimmed,edges) if v in e)<=1 for v in vertices)
        assert sum(a)-sum(trimmed) <= sum(max(0,l-1) for l in load.values())
    print("single-capacity odd cycle optimum",min(covers),"invalid split",len(bad))


def constants():
    count=0
    for a,h,w,D in product(map(Q,[".31",".5",".57"]),[Q(1,8),Q(6,25)],
                           [Q(1,16),Q(1,8)], [Q(1,256),Q(1,16)]):
        S=Q(1,2)-h
        k=1/((2+(4*a-2)**2)*Q(3,32))
        for x in (w*D,w*D/10):
            for n in (0,x/2,x):
                m=x-n
                A=1+2*k*max(m,n)
                delta=k*x*x/(8*D)
                theta=k*x*x/(8*A*S)
                bound=k*x*x/(8*(1+2*w*A/(theta*delta)))
                assert 0<delta<w and x<=Q(1,64)
                assert (k*x*x/8+delta*D+A*S*theta+
                        (1+2*w*A/(theta*delta))*bound)<=k*(m*m+n*n)
                count+=1
    print("H59 pressure arithmetic",count)

for d in (2,5,7,9):
    support(d)
for n in (1,2,3):
    arms(n)
dual()
constants()
# Weak upper tails, including repeated ranks and threshold equality
for ranks in product(range(4),repeat=5):
    for theta in range(1,7):
        assert sum(sum(y>=x for y in ranks)<theta for x in ranks) <= theta
print("PASS H59 weak tails, residue loads, two arms and joint capacity")
