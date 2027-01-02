#!/usr/bin/env python3
"""Exact arithmetic controls of H85's opposite-circle rank family."""
from fractions import Fraction as Q
from itertools import combinations
from math import lcm


def dist(x, y):
    z = abs(x - y) % 1
    return min(z, 1-z)


def orig(c, x, y):
    return dist(x,y) > c


def rank(c, x, y):
    assert orig(c,x,y)
    return dist(x,y)-c


def price(c, x, y):
    s = dist(x,y)
    return Q(0) if s > c else min(Q(1,2)-c, max(Q(0), 1-c-2*s))


def arc(x,c):
    a=(x+c)%1
    b=(x+1-c)%1
    return [(a,b)] if a<b else [(a,Q(1)), (Q(0),b)]


def overlap_arcs(a,b):
    return [(max(x,z), min(y,w)) for x,y in a for z,w in b
            if max(x,z)<min(y,w)]


def intervals_len(a):
    return sum((y-x for x,y in a), Q(0))


def floor_exact(c,s):
    inter=overlap_arcs(arc(Q(0),c),arc(s,c))
    if not inter:
        return Q(0)
    # Rank distance is piecewise linear; endpoint/antipode maxima give
    # the essential supremum for positive-length interval components.
    values=[]
    antipodes=[Q(1,2),(s+Q(1,2))%1]
    for a,b in inter:
        cand=[a,b]+[t for t in antipodes if a<=t<=b]
        values += [max(dist(Q(0),t)-c,dist(s,t)-c) for t in cand]
    return max(values)


def geometry(c):
    h=Q(1,2)-c
    n=lcm(c.denominator,12)
    # Pair rotation reduces all three-label checks to x=0.
    # Third-coordinate grid has twice the resolution to include
    # the midpoint of either arc for every sampled endpoint.
    count=floor_count=0
    for i in range(n//2+1):
        s=Q(i,n)
        common=intervals_len(overlap_arcs(arc(Q(0),c),arc(s,c)))
        assert common==max(Q(0),2*h-s)
        if s<=c:
            expected=min(h,max(Q(0),2*h-s))
            assert floor_exact(c,s)==expected
            assert price(c,Q(0),s)>=expected
            floor_count+=1
        else:
            D=s
            r=rank(c,Q(0),D)
            smallest=h
            for k in range(2*n):
                z=Q(k,2*n)
                p1,p2=price(c,Q(0),z),price(c,D,z)
                assert max(p1,p2)>=r
                assert not(orig(c,Q(0),z) and orig(c,D,z))
                smallest=min(smallest,max(p1,p2))
                count+=1
            midpoint=(1+D)/2
            assert not orig(c,Q(0),midpoint)
            assert not orig(c,D,midpoint)
            assert max(price(c,Q(0),midpoint),price(c,D,midpoint))==r
            assert smallest==r
    return floor_count,count


def level_controls(c):
    h=Q(1,2)-c
    count=0
    for j in range(1,32):
        u=h*Q(j,32)
        arm_a=2*h-u
        arm_b=c
        d0=c+u
        arm_right=(1-c,1-2*h+u)
        lam=3*c-1+u
        assert arm_a<arm_b and arm_b-arm_a==lam
        assert tuple(t-d0 for t in arm_right)==(arm_a,arm_b)
        assert d0<Q(1,2)
        midpoint=(1-c-u)/2
        assert arm_a<midpoint<arm_b
        # Canonical unpaid intervals have translated complementary
        # endpoints.  Positive measure at their common boundary is
        # never presumed as part of the continuum obstruction.
        left=(midpoint,c)
        right=(1-c,1-midpoint)
        right_back=tuple(t-d0 for t in right)
        assert right_back==(arm_a,midpoint)
        assert intervals_len([left])+intervals_len([right_back])==lam
        assert c-midpoint==lam/2
        assert price(c,Q(0),midpoint)==u
        assert price(c,Q(0),(midpoint+c)/2)<u
        assert price(c,Q(0),(arm_a+midpoint)/2)>u
        # Endpoint of forbidden-difference interval; choose
        # explicit positive-width subintervals in a hypothetical
        # overlap to verify all those paired labels are forbidden.
        e=min(lam/8,(1-2*d0)/8)
        aa=arm_a+e
        xx=(aa,aa+e)
        yy=(aa+2*e+d0,aa+3*e+d0)
        assert xx[1]<=arm_b and yy[1]<=arm_right[1]
        assert yy[0]-xx[1]>d0
        assert yy[1]-xx[0]<1-d0
        count+=1
    # Direct piecewise integration versus the layer-cake lower bound.
    cutoff=(1-c)/2
    direct=h/4 + h*(cutoff-Q(1,4))/2
    budget=h*(1-c)/2-h*h/4
    assert direct==budget
    score=h*(1-h)/2-direct
    assert score==h/4-3*h*h/4<=Q(1,48)
    sigma=h-4*h*h
    assert sigma>0
    # H38 terminal positive atom and R5 adjacent-window control.
    initial_atom=(3*c-1)/2
    final_atom=Q(1,4)
    continuous_mass=h/2
    assert initial_atom>=0 and initial_atom+continuous_mass+final_atom==c
    alpha=min(final_atom/32,h/4)
    assert Q(0)<alpha<continuous_mass and alpha<final_atom/16
    gain=(final_atom/16-alpha)*2*alpha
    assert gain>0
    return count,direct,score,sigma,gain


def local_metric_controls(c):
    h=Q(1,2)-c
    cap=2*h
    N=1
    while Q(1,2*N)>=cap:
        N+=1
    # Construct exact rational subdivisions of both shortest-arc
    # orientations; all step codegrees are strictly positive.
    count=0
    for D in [Q(0),Q(1,17),Q(1,3),Q(1,2)]:
        for sign in (-1,1):
            verts=[(sign*D*Q(i,N))%1 for i in range(N+1)]
            total=Q(0)
            for a,b in zip(verts,verts[1:]):
                s=dist(a,b)
                common=intervals_len(overlap_arcs(arc(a,c),arc(b,c)))
                assert common==cap-s>0
                total+=cap-common
            assert total==D==dist(verts[0],verts[-1])
            count+=1
    return N,count


def root_control(c,n):
    # Exact discrete rotational test of the summed symmetric four-root
    # law on disjoint pairs. Pair mass is unnormalized in this check.
    # Weight 1 on each ordered original-original comparison (half a
    # credit) and weight 2 on each original-event (strict credit).
    v=[Q(i,n) for i in range(n)]
    W=[]
    E=[]
    for i,j in combinations(range(n),2):
        if orig(c,v[i],v[j]):
            W.append((i,j,rank(c,v[i],v[j])))
        else:
            E.append((i,j,price(c,v[i],v[j])))
    roots=[0]*n
    credit=0
    for i,j,r in W:
        for k,l,_ in W:
            if i in (k,l) or j in (k,l):
                continue
            credit+=1
            for root in (i,j,k,l):
                roots[root]+=1
        for k,l,p in E:
            if i in (k,l) or j in (k,l) or p>=r:
                continue
            credit+=2
            for root in (i,j,k,l):
                roots[root]+=2
    assert credit>0 and sum(roots)==4*credit and len(set(roots))==1
    return n,credit,roots[0]


if __name__=="__main__":
    cs=[Q(1,3),Q(3,8),Q(2,5),Q(5,12),Q(9,20),Q(49,100)]
    floors=triples=levels=locals_checked=0
    for c in cs:
        nf,nt=geometry(c)
        nl,p,q,s,gain=level_controls(c)
        step_count,npaths=local_metric_controls(c)
        floors+=nf
        triples+=nt
        levels+=nl
        locals_checked+=npaths
        print("c",c,"price",p,"fixed-rank score",q,"defect",s,
              "local metric step count",step_count,"adjacent-window gain lower",gain)
    print("rational geometry",floors,"floors;",triples,"triples")
    print("translated level budgets",levels,"local-metric paths",locals_checked)
    for c,n in zip(cs,[12,16,20,24,20,20]):
        print("cyclic roots",c,*root_control(c,n))
