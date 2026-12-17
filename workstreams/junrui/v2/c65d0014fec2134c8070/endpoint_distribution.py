from fractions import Fraction as F
from itertools import combinations, permutations
import json

# Standard library, exact arithmetic, no imports or execution of upstream code.
def lower_tail(xs, mass, t):
    total=F(0)
    for x in sorted(xs):
        used=min(mass,t)
        total+=used*x
        t-=used
    assert t==0
    return total

def main():
    counts=dict(graphs=0, orders=0, prefix_checks=0, support_checks=0)
    for n in range(2,6):
        edges=list(combinations(range(n),2)); full=(1<<len(edges))-1
        hs=range(1,full) if n<5 else [sum(1<<i for i,(u,v) in enumerate(edges) if u<2<=v),sum(1<<i for i,(u,v) in enumerate(edges) if v-u==1 or (u,v)==(0,4))]
        for H in hs:
            counts['graphs']+=1
            h=F(H.bit_count(),n*n)
            f=[F(sum(bool(H>>i&1) and v in e for i,e in enumerate(edges)),n) for v in range(n)]
            X=[v-2*h for v in f]; V=sum(v*v for v in X)/n
            xs=[(X[u]+X[v])/2 for i,(u,v) in enumerate(edges) if not H>>i&1]
            mass=F(2,n*n); k=len(xs); b=list(range(k-1,-1,-1))
            assert mass*sum(xs)==-V
            lower=[lower_tail(xs,mass,mass*j) for j in range(1,k)]
            exact=-mass*sum(bj*x for bj,x in zip(b,sorted(xs)))
            assert exact==b[-1]*V-sum((b[j-1]-b[j])*lower[j-1] for j in range(1,k))
            # A threshold at each sorted boundary attains the tail variational formula.
            for j in range(1,k):
                r=sorted(xs)[j-1]
                stop=mass*sum(max(F(0),r-x) for x in xs)
                assert r*mass*j-stop==lower[j-1]
                # Downward endpoint bins give an upper stop loss and a safe lower tail.
                lows=[F((x*100).__floor__(),100) for x in xs]
                assert r*mass*j-mass*sum(max(F(0),r-x) for x in lows)<=lower[j-1]
            attained=False
            for order in permutations(xs):
                counts['orders']+=1
                for j in range(1,k):
                    assert mass*sum(order[:j])>=lower[j-1]
                    counts['prefix_checks']+=1
                support=-mass*sum(bj*x for bj,x in zip(b,order))
                assert support<=exact
                attained |= support==exact
                counts['support_checks']+=1
            assert attained
    # K(2,3) histogram: genuine graph, but candidate increment vector is only a relaxation witness.
    h,V,mass=F(6,25),F(6,625),F(2,25)
    xs=[F(-2,25)]*3+[F(3,25)]
    candidate=[F(-27,200),F(-13,200),F(1,200),F(3,40)]
    R=(F(1,2)-F(1,5))*V-V*V/(2*h)
    energy=mass*sum(x*x for x in candidate)
    assert mass*sum(candidate)==-V
    assert all(-2*h<=x<=1-F(1,5)-2*h for x in candidate)
    assert energy==F(281,125000)<R==F(42,15625)
    true=-mass*sum(b*x for b,x in zip([3,2,1,0],xs))
    proposed=-mass*sum(b*x for b,x in zip([3,2,1,0],candidate))
    assert true==F(24,625) and proposed==F(53,1250)
    assert proposed-true==F(1,250)
    assert mass*candidate[0]<lower_tail(xs,mass,mass)
    print(json.dumps(counts,sort_keys=True))
    print('PASS exact lower tails, threshold certificates, outward bins and attained support')
    print('PASS K(2,3) scalar relaxation: energy 281/125000 < pair budget 42/15625')
    print('PASS impossible support 53/1250 exceeds exact 24/625 by 1/250')
    print('Residual annulus OPEN; no graph counterexample or full histogram cover claimed')

if __name__=='__main__':
    main()
