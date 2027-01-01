"""Exact finite controls for H66. Not a substitute for the continuum proofs."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product

if not __debug__:
    raise RuntimeError("assertions required")


def midpoint(d):
    # Translation invariance: for each fixed starting residue all
    # pair incidence densities are determined by their difference.
    n = 3**d
    a = {sum(b*3**i for i, b in enumerate(v))
         for v in product((0, 1), repeat=d)}
    m = len(a)
    assert 2*max(a) < n and m == 2**d
    roles = [Counter() for _ in range(6)]
    exact = 0
    for u, v in product(a, repeat=2):
        k, j, i, ell = 0, 2*u, u, v
        for c, x in zip(roles, ((j-k), (ell-i), (i-k),
                               (ell-j), (j-i), (ell-k))):
            c[x % n] += 1
        is_exact = (j-ell) % n in a
        assert is_exact == (u == v)
        exact += is_exact
    assert exact == m and all(max(c.values()) <= m for c in roles)
    b, h = Q(m,16*n), Q(m,8*n)
    x, S = b*h, Q(1,2)-h
    raw = [Q(max(c.values()),m) for c in roles]
    event_load = [z*f for z,f in zip(raw[:4],(1,16,8,4))]
    orig_load = [z*h for z in raw[4:]]
    q = (b*h/4)/16
    assert max(event_load) <= 16 and max(orig_load) <= S
    assert q == x/64 and h/(16*n) == x/m
    # Rank/clock interval endpoints and the stable paid count.
    delta=h/8
    assert h/4+delta < h/2
    assert h/4+delta/2 < 3*h/8 < h/2
    assert h/2 < 3*h/4
    assert Q(6)-Q(exact,m*m) == 6-Q(1,m)
    # Approximate opposite pair capacity from the union with
    # either high-aux strip. For eps <= x/M this remains small.
    for eps in (Q(0),h/100,h/2,h,x/m):
        assert 0 <= eps <= h
        strip = h*Q(1,16)*(eps/h)
        assert h/(16*n)+2*strip == x/m+eps/8
    print("midpoint",d,n,m,"peak slots",*map(str,event_load),
          "q",q,"paid factor",6-Q(1,m))


def joint_cover():
    # Abstract capacity control (not a claimed realizable chronology).
    # A-B has one exceptional incidence of type 1, A-C type 2,
    # and B-C neither. Both bad types share physical slot A.
    edges = [(0,1,1,0),(0,2,0,1),(1,2,0,0)]
    cover={0:Q(1),1:Q(0),2:Q(0)}
    W=sum(cover.values())
    assert all(cover[u]+cover[v] >= a+b for u,v,a,b in edges)
    n=0
    for p in product((Q(0),Q(1,4),Q(1,2),Q(3,4),Q(1)), repeat=3):
        if any(sum(t for t,(u,v,a,b) in zip(p,edges)
                   if k in (u,v)) > 1 for k in range(3)):
            continue
        q=sum(p)
        A=sum(t*a for t,(u,v,a,b) in zip(p,edges))
        B=sum(t*b for t,(u,v,a,b) in zip(p,edges))
        N1=N2=Q(1)
        paid=6*q-A-B
        assert A+B <= W and A<=N1 and B<=N2
        separate=max(0,q-N1)+max(0,q-N2)
        joint=max(0,2*q-W)
        assert paid >= 4*q+max(separate,joint)
        n+=1
    q=Q(3,2)
    assert 4*q+max(0,2*q-W) > 4*q+2*max(0,q-Q(1))
    print("joint cover",n,"cases; strict improvement",2*q-W)


def glue():
    # An abstract union of tagged window resources sharing slots
    # and originals. Fractions are exact; original cap is S=1/2.
    rows=[(0,1,2,3,8,9),(2,3,4,5,9,10),(0,4,6,7,8,10)]
    cap={x:Q(1) if x<8 else Q(1,2) for x in range(11)}
    n=0
    for p in product((Q(0),Q(1,4),Q(1,2),Q(1),Q(3,2)),repeat=3):
        load={x:sum(z*row.count(x) for z,row in zip(p,rows)) for x in cap}
        f={x:min(1,cap[x]/load[x]) if load[x] else 1 for x in cap}
        reduced=[z*min(f[x] for x in row) for z,row in zip(p,rows)]
        assert all(sum(z*row.count(x) for z,row in zip(reduced,rows))
                   <= cap[x] for x in cap)
        assert sum(p)-sum(reduced) <= sum(max(0,load[x]-cap[x]) for x in cap)
        n+=1
    print("shared-window thinning",n,"cases")


def richness():
    # Check arithmetic for the conservative marginal envelope.
    n=0
    for eta,theta,w,delt,S in product(
        (Q(1,16),Q(1,4),Q(1)), (Q(1,12),Q(1,2),Q(1)),
        (Q(1,8),Q(1,4)), (Q(1,64),Q(1,32)), (Q(1,4),Q(1,3))):
        assert 0<delt<w
        eventbound=1+(6+8*w/delt)/(eta*theta)
        origbound=4*w/(eta*theta)
        rho=min(eta*theta/(eta*theta+6+8*w/delt),S*eta*theta/(4*w))
        assert 0<rho<=1 and rho*eventbound<=1 and rho*origbound<=S
        n+=1
    print("multi-witness envelope",n,"cases")


for d in (1,2,4,6,8):
    midpoint(d)
joint_cover()
glue()
richness()
print("PASS H66 exact finite controls; continuum arguments in H66.md")
