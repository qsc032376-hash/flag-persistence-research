"""Exact finite bookkeeping checks for H70; no continuum inference."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, combinations

if not __debug__:
    raise RuntimeError("assertions required")


def paid(state, order):
    # 0 = old only, 1 = new only, 2 = both, 3 = neither.
    return state in ((0, 2) if order == 0 else (1, 2))


def identity():
    # Four H60 roles remain in their exact paid/unpaid states.
    states = {0:0, 1:1, 2:0, 3:2, 4:1, 5:2, 6:0, 7:1}
    tuple_rows = [(0,1,2,4), (0,7,3,4), (6,1,2,5), (6,7,3,5)]
    omega = {j: Q(j+2, 10) for j in states}
    n = 0
    for p in product((Q(0),Q(1,4),Q(1,2),Q(3,4)), repeat=len(tuple_rows)):
        load = Counter()
        for v,row in zip(p,tuple_rows):
            for s in row: load[s] += v
        if any(v > 1 for v in load.values()):
            continue
        q = sum(p)
        a = sum(v*(states[row[2]]==0) for v,row in zip(p,tuple_rows))
        b = sum(v*(states[row[3]]==1) for v,row in zip(p,tuple_rows))
        X = sum(v for s,v in load.items() if states[s]==0)
        Y = sum(v for s,v in load.items() if states[s]==1)
        P2 = sum(v for s,v in load.items() if states[s]==2)
        assert X == q+a and Y == q+b
        assert P2 == 2*q-a-b == 4*q-X-Y
        base = sum(omega[s]*v for s,v in load.items())
        extra = sum(omega[s]*v for s,v in load.items() if states[s]==2)
        actual = sum(omega[s]*v for s,v in load.items() for o in (0,1)
                     if paid(states[s],o))
        assert actual == base+extra
        assert extra >= min(omega.values())*P2
        # Independent subpacking all tuples from a fixed two-row set.
        vsub = [p[0], 0, 0, p[3]]
        qsub = sum(vsub)
        asub = sum(v*(states[row[2]]==0) for v,row in zip(vsub,tuple_rows))
        bsub = sum(v*(states[row[3]]==1) for v,row in zip(vsub,tuple_rows))
        psub = sum(v for v,row in zip(vsub,tuple_rows) for s in row if states[s]==2)
        assert psub == 2*qsub-asub-bsub
        n += 1
    print("actual reserved identity and subpacking",n,"exact cases")


def alignment():
    # Pairing (old-only,new-only) and (both,both), mass q on each.
    states = (0,1,2,2)
    edges = ((0,1),(2,3),(0,3),(2,1))
    assert all(any(paid(states[s],o) for s in e) for e in edges for o in (0,1))
    q=Q(1,2)
    rho=(q,q,0,0)
    n=0
    for mu in product((Q(0),Q(1,4),Q(1,2),Q(3,4),Q(1)),repeat=4):
        d=[sum(v*(s in e) for v,e in zip(mu,edges)) for s in range(4)]
        if any(x>1 for x in d): continue
        eta=[min(x,y) for x,y in zip(mu,rho)]
        zeta=[sum(v*(s in e) for v,e in zip(eta,edges)) for s in range(4)]
        eps=sum(rho)-sum(eta)
        oldcost=sum(paid(x,0) for x in states)
        newcost=sum(paid(x,1) for x in states)
        J=oldcost-sum(mu)
        L=newcost-oldcost
        U=sum((1-d[s])*(paid(x,0)+paid(x,1)) for s,x in enumerate(states))
        Eeta=sum(zeta[s] for s,x in enumerate(states) if x==2)
        EA=2*q
        assert Eeta >= EA-2*eps
        assert L >= Eeta+U-2*J
        n+=1
    # The alignment that keeps only the high-surplus conflict.
    eta=(0,q,0,0)
    eps=sum(rho)-sum(eta)
    Eeta=2*eta[1]
    assert Eeta==2*q and Eeta>2*q-2*eps
    print("surplus-restricted alignment",n,"exact cases; strict improvement",Eeta)


def cone(s,h,U,d):
    """H70 measurable cone on a union of half-open intervals."""
    return any(max(l,s-d) < min(r,s-d/2,h-d) for l,r in U)


def shared():
    # Finite target controls only. One tagged source interval, delta=2.
    U=[(Q(1), Q(5,4))]
    delta=Q(2)
    s=Q(5,2)
    assert cone(s,Q(4),U,delta)
    assert not cone(s,Q(11,4),U,delta) # within lag but short top
    assert not cone(Q(4),Q(6),U,delta) # high common outside lag
    # A and B both capacity 1, D=0 by height/time. All singles sharp.
    m=I=J=Q(1)
    K=Q(0)
    LB=max(max(0,m-I)+max(0,m-J),max(0,m-K))
    assert LB==1
    n=0
    for u,v,w in product((Q(0),Q(1,4),Q(1,2),Q(3,4),Q(1)),repeat=3):
        if u+v+w>m or u+w>I or v+w>J or w>K: continue
        assert 2*m-(u+v+2*w)>=LB
        n+=1
    assert 2*m-(Q(1,2)+Q(1,2))==LB
    print("strict rank-height cone",n,"finite sharp controls")


def overlap():
    # Two source cells share a single crossing capacity. Each B_i and D_i
    # is the same physical slot, so all v_i and w_i together fit 1.
    m=(Q(1),Q(1))
    B=(frozenset({0}),frozenset({0}))
    D=B
    cap={0:Q(1)}
    subsets=[()] + [(i,) for i in range(2)] + [(0,1)]
    n=0
    for v0,v1,w0,w1 in product((Q(0),Q(1,4),Q(1,2),Q(3,4),Q(1)),repeat=4):
        V=(v0,v1); W=(w0,w1)
        if any(V[i]+W[i]>m[i] for i in range(2)): continue
        if sum(V)+sum(W)>1: continue
        for P,Q_ in product(subsets,repeat=2):
            union=set().union(*(B[i] for i in P),*(D[i] for i in Q_))
            assert sum(V[i] for i in P)+sum(W[i] for i in Q_) <= sum(cap[s] for s in union)
        n+=1
    # Separate per-category upper capacities would admit this impossible row.
    assert sum((Q(1),Q(0)))<=1 and sum((Q(0),Q(1)))<=1
    assert sum((Q(1),Q(0),Q(0),Q(1)))>1
    print("shared single/double crossing union",n,"exact cases")


def midpoint():
    for d in (1,2,4,6,8):
        N=3**d; M=2**d
        b=Q(M,16*N); h=2*b; x=b*h; q=x/64
        a=q/M
        B=Q(0)
        X=q+a; Y=q
        E=2*q-a-B
        assert E==4*q-X-Y==(2-Q(1,M))*q
        # Old exact capacity bound remains distinct from actual surplus.
        assert x/M==h/(16*N)
    print("midpoint density consistency 5 controls")


def zero_surplus():
    # Conditional rank coordinates are permutations on a shifted grid.
    # This is finite verification of the restriction-density factors,
    # not a claim the grid itself has continuous original rank law.
    h=Q(1,8); S=Q(1,2)-h
    for n in (4,8,12,16):
        for j in range(n):
            ranks=[Q(((i+j)%n)*2+1,2*n) for i in range(n)]
            assert len(set(ranks))==n
            assert sum(Q(1,2)<r<Q(3,4) for r in ranks)==n//4
            assert sum(Q(3,4)<r<1 for r in ranks)==n//4
    first=h/64
    q=first/16
    x=h/8
    assert h<S and max(1,16,8,4)/16<=1
    assert q==h/1024==x/128
    assert 2*q-q-q==0 and 4*q-(2*q+2*q)==0
    T=h*(1-h)/2
    assert T-Q(1,32)==Q(3,128)
    print("zero surplus continuous-model arithmetic; 40 conditional rank permutations")


identity()
alignment()
shared()
overlap()
midpoint()
zero_surplus()
print("PASS H70 exact finite controls; continuum proofs in H70.md")
