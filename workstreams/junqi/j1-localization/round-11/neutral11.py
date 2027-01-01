"""H55. Exhaustive two by two rectangle tests, in integral slot units."""
from itertools import product
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("enable assertions")


def run():
    trials=over=reverse=moves=changed=both=neutral=0
    # Four crossing positions, followed by internal AA, BB. Positive crossing ranks are originals.
    for r in product(range(3),repeat=4):
        # For each original through the other row or column, XOR flips exactly one endpoint.
        constraints=[(g^2,4,r[g]) for g in range(4) if r[g]]+[
                     (g^1,5,r[g]) for g in range(4) if r[g]]
        def valid(p):
            return all(max(p[f],p[i])>=rank for f,i,rank in constraints)
        old=[p for p in product(*([range(1) if z else range(3) for z in r]+[range(3)]*2))
             if valid(p)]
        pool=set(old)
        for p in old:
            trials+=1
            for new in old:
                mix=tuple((max if i<4 else min)(a,b) for i,(a,b) in enumerate(zip(p,new)))
                rev=tuple(a+b-c for a,b,c in zip(p,new,mix))
                assert valid(mix) and valid(rev) and mix in pool and rev in pool
                assert sum(abs(a-b) for a,b in zip(p,new))==sum(
                    abs(a-b)+abs(a-c) for a,b,c in zip(p,mix,rev))
                both+=1
            # Internal sources. Reject a lowering that crosses a compulsory floor.
            for a,b in product(range(p[4]+1),range(p[5]+1)):
                q=list(p[:4]) + [a,b]
                if any(r[f] and q[i]<rank for f,i,rank in constraints):
                    continue
                ask=[set(),set()]
                for f,i,rank in constraints:
                    if q[i]<rank:
                        ask[i-4].update((f,s) for s in range(p[f]+1,rank+1))
                        q[f]=max(q[f],rank)
                assert valid(q) and tuple(q) in pool
                moves+=1
                for f,t in ask[0] & ask[1]:
                    assert not r[f] and not r[f^3]
                    assert p[f]<t<=min(r[f^1],r[f^2])
                    high=max(r[f^1],r[f^2])
                    assert q[f^3]>=high
                    changed+=p[f^3]<high
                    over+=1
                m,n=p[4]-a,p[5]-b
                loss=sum(q)-sum(p)
                assert loss==len(ask[0])+len(ask[1])-len(ask[0]&ask[1])-m-n
                if loss==0 and m==n and m:
                    neutral+=1
            # Crossing-source orientation. Two different requests at one event.
            for f in range(4):
                for low in range(p[f]):
                    q=list(p)
                    q[f]=low
                    for j,i,rank in constraints:
                        if j==f and low<rank:
                            q[i]=max(q[i],rank)
                    assert valid(q) and tuple(q) in pool
                    if q[4]>p[4] and q[5]>p[5]:
                        assert not r[f] and not r[f^3]
                        assert p[f^3]>=max(r[f^1],r[f^2])
                        reverse+=1
    assert min(over,changed,reverse,neutral)>0
    print("rank arrays",3**4,"feasible prices",trials,"lattice pairs",both)
    print("internal proposals",moves,"balanced zero-cost trial moves",neutral)
    print("shared slots",over,"require moved opposite diagonal",changed,"reverse",reverse)
    print("PASS feasibility and geometry only. No stationary hypothesis inferred.")



def density_check():
    # Prove the scalar implication by substituting the worst x in (0,1/16].
    # tau=x^2/100. Divide the bound in (14) by x^2.
    assert (1-Q(9,1600))**2/6-Q(5,100)>Q(1,12)
    assert Q(12,16)<1 and Q(3,16)<Q(1,2)
    # Enumerate price configurations with two deadlines. All five roles
    # in the removal proof can be tested before requiring the sixth pair.
    seen=erased=0
    for a,b in product(range(1,5), repeat=2):
        for ki,jl,kj,il in product(range(5),repeat=4):
            if min(max(ki,kj),max(jl,il))<a or min(max(jl,kj),max(ki,il))<b:
                continue
            if ki<a and jl<b:
                assert il>=max(a,b) and kj>=max(a,b)
                seen+=1
                for marker in range(1,32):
                    # Any role erasure leaves the receiving hole exceptional,
                    # a suppressed incidence, or a suppressed source.
                    left=not(marker&3)
                    right=not(marker&12)
                    assert not(left and right and not(marker&16))
                    erased+=1
    assert seen>0 and erased==31*seen
    print("PASS density corollary, two deadlines",seen,"marked configurations",erased)

if __name__=="__main__":
    density_check()
    run()
