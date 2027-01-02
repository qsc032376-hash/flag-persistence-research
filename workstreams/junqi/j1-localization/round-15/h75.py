"""H75 finite rational controls; no sampled-prefix realization asserted."""
from fractions import Fraction as Q
from itertools import product
from random import Random


def subsets(U):
    U=tuple(U)
    for bits in product((0,1),repeat=len(U)):
        yield {u for u,v in zip(U,bits) if v}


def maxmatch(edges,L,R):
    edges=tuple(edges);L=list(L);R=list(R)
    def rec(i):
        if i==len(edges):return 0
        x,y=edges[i];best=0
        for v in range(min(L[x],R[y])+1):
            L[x]-=v;R[y]-=v
            best=max(best,v+rec(i+1))
            L[x]+=v;R[y]+=v
        return best
    return rec(0)


def marg(mu,n,m):
    return ([sum(v for (x,y),v in mu.items() if x==i) for i in range(n)],
            [sum(v for (x,y),v in mu.items() if y==j) for j in range(m)])


def checkmatch(mu,edges,L,R):
    assert all(v>=0 and k in edges for k,v in mu.items())
    x,y=marg(mu,len(L),len(R))
    assert all(a<=b for a,b in zip(x,L)) and all(a<=b for a,b in zip(y,R))
    return sum(mu.values())


def hall_controls():
    all_edges=list(product(range(2),range(2)))
    n=0;half_tight=False;upper_tight=False
    for bits in product((0,1),repeat=4):
        edges=[e for e,v in zip(all_edges,bits) if v]
        physical=[(x,2+y) for x,y in edges]
        for U in subsets(range(4)):
            if not all(x in U or y in U for x,y in physical):continue
            V=set(range(4))-U
            for b in product((0,1,2),repeat=4):
                ub=sum(b[x] for x in U)
                M=maxmatch(edges,b[:2],b[2:]);e=ub-M
                def N(D):
                    return {y for x,y in physical if x in D and y in V} | {x for x,y in physical if y in D and x in V}
                def deficit(D):return sum(b[x] for x in D)-sum(b[y] for y in N(D))
                raw=ind=rep=0
                for D in subsets(U):
                    c=deficit(D);raw=max(raw,c)
                    doubled=[(x,y) for x,y in physical if x in D and y in D]
                    if not doubled:ind=max(ind,c)
                    # For each repair, explicitly certify the full cover.
                    for S in subsets(D):
                        if not all(x in S or y in S for x,y in doubled):continue
                        cover=(U-D)|S|N(D)
                        assert all(x in cover or y in cover for x,y in physical)
                        cost=sum(b[x] for x in cover)
                        assert M<=cost==ub-c+sum(b[x] for x in S)
                        rep=max(rep,c-sum(b[x] for x in S))
                    DI=D&{0,1};DX=D&{2,3}
                    assert N(DI).isdisjoint(N(DX)) and c==deficit(DI)+deficit(DX)
                assert e==ind==rep and raw<=2*e<=2*raw
                half_tight |= raw>0 and raw==2*e
                upper_tight |= raw>0 and raw==e
                n+=1
    assert half_tight and upper_tight
    print('PASS',n,'exact independent Hall and repaired-cover controls; both bracket endpoints sharp')


def normalized(xi,L,R,w):
    potential=[sum(xi.get((x,y),0)*w[y] for y in range(len(R))) for x in range(len(L))]
    base={(x,y):L[x]*w[y]*v/potential[x] if potential[x] else Q(0) for (x,y),v in xi.items()}
    p,q=marg(base,len(L),len(R))
    assert p==[cap if potential[x] else Q(0) for x,cap in enumerate(L)]
    trimmed={(x,y):v*min(Q(1),R[y]/q[y]) if q[y] else v for (x,y),v in base.items()}
    lost=sum(L[x] for x,v in enumerate(potential) if not v)+sum(max(Q(0),a-b) for a,b in zip(q,R))
    assert checkmatch(trimmed,xi,L,R)==sum(L)-lost
    return trimmed,lost


def normalized_controls():
    rng=Random(7515);n=0
    for _ in range(100):
        L=[Q(rng.randrange(3),2) for i in range(3)];R=[Q(rng.randrange(3),2) for i in range(3)]
        xi={(x,y):Q(rng.randrange(1,4),2) for x,y in product(range(3),repeat=2) if rng.randrange(2)}
        w=[r*Q(rng.randrange(3),2) for r in R]
        mu,lost=normalized(xi,L,R,w)
        # Integer half-unit lattice exact bipartite flow control.
        maximum=Q(maxmatch(xi,[int(2*v) for v in L],[int(2*v) for v in R]),2)
        assert sum(mu.values())<=maximum
        for D in subsets(range(3)):
            N={y for x,y in xi if x in D}
            assert sum(L[x] for x in D)-sum(R[y] for y in N)<=lost
        n+=1
    print('PASS',n,'normalized actual-kernel controls with exact lost mass and Hall upper')


def augment(xi,mu,L,R,k):
    n,m=len(L),len(R)
    checkmatch(mu,xi,L,R)
    oldA,oldB=marg(mu,n,m)
    freeA=[a-b for a,b in zip(L,oldA)];freeB=[a-b for a,b in zip(R,oldB)]
    xA,xB=marg(xi,n,m);lam=max([Q(1)]+xA+xB)
    endpointA=[Q(0)]*n;endpointB=[Q(0)]*m
    reverse=[{} for _ in range(k)];forward=[{} for _ in range(k+1)];total=Q(0)
    def put(d,e,v):d[e]=d.get(e,Q(0))+v
    # In these finite controls sigma is counting measure, so the
    # conditional kernel weights are exactly the specified entries.
    for xs in product(range(n),repeat=k+1):
        for ys in product(range(m),repeat=k+1):
            weight=freeA[xs[0]]*freeB[ys[-1]]
            for j in range(k+1):weight*=xi.get((xs[j],ys[j]),Q(0))
            for j in range(k):weight*=mu.get((xs[j+1],ys[j]),Q(0))
            if not weight:continue
            total+=weight;endpointA[xs[0]]+=weight;endpointB[ys[-1]]+=weight
            for j in range(k+1):put(forward[j],(xs[j],ys[j]),weight)
            for j in range(k):put(reverse[j],(xs[j+1],ys[j]),weight)
    B=lam**(k+1);scale=1/(max(1,k)*B)
    assert all(a<=B*b for a,b in zip(endpointA,freeA))
    assert all(a<=B*b for a,b in zip(endpointB,freeB))
    revsum={};fwdsum={}
    for d in reverse:
        assert all(v<=B*mu[e] for e,v in d.items())
        for e,v in d.items():put(revsum,e,v*scale)
    for d in forward:
        assert set(d)<=set(xi)
        for e,v in d.items():put(fwdsum,e,v*scale)
    assert all(v<=mu[e] for e,v in revsum.items())
    out={e:mu.get(e,0)-revsum.get(e,0)+fwdsum.get(e,0) for e in xi}
    assert checkmatch(out,xi,L,R)==sum(mu.values())+scale*total
    MA,MB=marg(out,n,m)
    assert MA==[v+scale*w for v,w in zip(oldA,endpointA)]
    assert MB==[v+scale*w for v,w in zip(oldB,endpointB)]
    return out,total,scale


def path_controls():
    rng=Random(7516);n=0;positive=0
    for _ in range(50):
        xi={(x,y):Q(rng.randrange(1,5),2) for x,y in product(range(3),repeat=2) if rng.randrange(2)}
        L=[Q(rng.randrange(3),2) for _ in range(3)];R=[Q(rng.randrange(3),2) for _ in range(3)]
        # Use a deliberately partial valid matching on actual edges.
        mu,_=normalized(xi,L,R,R);mu={e:v/2 for e,v in mu.items()}
        for k in range(3):
            out,raw,scale=augment(xi,mu,L,R,k)
            assert scale>0;positive+=bool(raw);n+=1
    assert positive>0
    xi={e:Q(1) for e in ((0,0),(1,0),(1,1),(2,1),(2,2))}
    mu={(1,0):Q(1),(2,1):Q(1)};L=R=[Q(1)]*3
    assert augment(xi,mu,L,R,0)[1]==0 and augment(xi,mu,L,R,1)[1]==0
    new,raw,scale=augment(xi,mu,L,R,2)
    assert raw==1 and scale==Q(1,16) and sum(new.values())==Q(33,16)
    full={(0,0):Q(1),(1,1):Q(1),(2,2):Q(1)}
    assert checkmatch(full,xi,L,R)==3
    print('PASS',n,'joint augmented-path controls;',positive,'positive raw chains')
    print('zero direct and three-edge paths, five-edge raw mass',raw,'certified gain',scale*raw,'explicit full gain',1)


def threshold_controls():
    dc,Do,Dn,qB1,sE=Q(1,1000),Q(4,1000),Q(18,1000),Q(0),Q(1,1000)
    target=(Dn-Do-2*dc-qB1-sE)/2
    assert target==Q(11,2000)
    lo,hi=Q(6,1000),Q(7,1000)
    assert 2*(lo-target)>0
    assert 2*(Q(4,1000)-target)<2*(Q(5,1000)-target)<0
    # A Hall set strictly above twice target is already an obstruction;
    # repair may close the target below that coarse factor-two threshold.
    delta,repair=Q(10,1000),Q(2,1000)
    assert delta<=2*target and delta-repair>target
    print('threshold target',target,'positive diagnosed interval',2*(lo-target),2*(hi-target))
    print('repair obstruction lower',delta-repair,'compared with target',target)


if __name__=='__main__':
    hall_controls()
    normalized_controls()
    path_controls()
    threshold_controls()
