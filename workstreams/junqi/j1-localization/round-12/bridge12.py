"""H60. Finite accounting controls, independent of the continuous dual."""
from fractions import Fraction as Q
from collections import Counter
from itertools import product

if not __debug__:
    raise RuntimeError("assertions required")


def charges():
    # Use half-integer slots by doubling integer deadlines and prices.
    # Earlier deadline A via (1,f),(2,d), later B via (2,f),(1,d).
    def safe(p,A,B):
        a,b,f,d=p
        return min(max(a,f),max(b,d))>=A and min(max(b,f),max(a,d))>=B
    def paid(p,levels):
        return tuple(a>=s for a,s in zip(p,levels))
    valid = 0
    extra = 0
    tight = [0,0]
    # t=1, delta=4, s=z=4. A>5, B>=A, choose y separately.
    for A,B in ((6,6),(6,8),(8,8)):
        prices = range(0,9,2)
        for a,b,d in product(prices,repeat=3):
            p=(a,b,0,d)
            if not safe(p,A,B):
                continue
            for u,v,F,D in product(prices,repeat=4):
                new=(u,v,F,D)
                if not (u<A and v<=b and D>=d and safe(new,A,B)):
                    continue
                assert a>=A and b>=B and F>=A and D>=B
                for y in range(max(3,u)+1,A):
                    levels=(y,4,1,4)
                    old_slots=paid(p,levels)
                    new_slots=paid(new,levels)
                    assert old_slots[:3]==(True,True,False)
                    assert new_slots[0] is False and all(new_slots[2:])
                    exact = v<B
                    cost = sum(old_slots)+sum(new_slots)
                    assert cost >= 4+(not exact)
                    tight[int(not exact)] += int(cost == 4+(not exact))
                    extra += int(not exact)
                    valid += 1
    assert all(tight) and 0<extra<valid
    print("slot incidences",valid,"nontrigger",extra,"tight",*tight)


def matching(w,edges):
    # Independent integer cloning and augmenting paths above floors
    left = sorted(set(i for i,j in edges))
    owner = {}
    def augment(token,seen):
        for i,j in edges:
            if i != token[0]:
                continue
            for k in range(w[j]):
                if (j,k) in seen:
                    continue
                seen.add((j,k))
                if (j,k) not in owner or augment(owner[(j,k)],seen):
                    owner[(j,k)]=token
                    return 1
        return 0
    return sum(augment((i,n),set()) for i in left for n in range(w[i]))


def reserve():
    # Two rectangles sharing physical slots 1 and 4, each used at half
    # capacity. Vertex 5 pays a floor. Other edges reach the residual.
    cycles=[(0,1,3,4),(1,2,4,5)]
    edges=sorted({(i,j) for t in cycles for i in t[:2] for j in t[2:]}
                 | {(0,6),(2,6),(7,3),(7,6)})
    z=[sum(i in t for t in cycles) for i in range(8)]
    assert max(z)==2
    assert max(sum(i in t for t in cycles)*Q(3,4) for i in range(8))>1
    covers=[v for v in product(range(2),repeat=8)
            if v[5] and all(v[i] or v[j] for i,j in edges)]
    nonfloor=[(i,j) for i,j in edges if j!=5]
    def dual(w):
        return w[5]+matching(w,nonfloor)
    def minimum(w):
        return min(sum(x*y for x,y in zip(w,v)) for v in covers)
    gain=count=0
    for w in product([1,3],repeat=8):
        total=[2*v for v in w]
        rem=[v*(2-n) for v,n in zip(w,z)]
        owed=sum(min(w[a]+w[b],w[c]+w[d]) for a,b,c,d in cycles)
        R,T=dual(rem),dual(total)
        assert R==minimum(rem) and T==minimum(total)
        assert T>=R+owed
        gain+=int(T==R+owed)
        count+=1
    # Taking both the pre-reservation optimum and the full cycle is invalid.
    cycle=[(i,j) for i in [0,1] for j in [2,3]]
    before=matching([1]*4,cycle)
    after=matching([0]*4,cycle)
    assert before==after+2==2 and before+2>2 and gain>0
    print("guarded integer optima",count,"tight",gain,"untrimmed error",before+2-2)


def arithmetic():
    for a in (Q(1,3),Q(1,2),Q(3,5)):
        k=1/((2+(4*a-2)**2)*Q(3,32))
        h,w,D,E=Q(6,25),Q(1,32),Q(1,100),Q(1,20)
        S=Q(1,2)-h
        x=w*D/2
        for n in (0,x/3,x/2,x):
            m=x-n
            A=1+2*k*max(m,n)
            g=D+A*E/2
            lag=k*x*x/(8*g)
            theta=k*x*x/(8*A*S)
            H=max(2*A,1+4*w*A/(theta*lag),2*w*A/lag+8*w/(theta*lag))
            assert 0<lag<w
            ell=k*x*x/8
            lower=(k*(m*m+n*n)-lag*g-A*S*theta-ell)/(6*H)
            assert lower>=k*x*x/(48*H)>0
            # The example in (6) uses a lower at zero loss.
            q0=lower+ell/(6*H)
            balance=-2*Q(9,4)*q0+4*q0
            assert balance<0<balance+q0-Q(1,4)*q0
    print("PASS H60 separation, six-resource specialization and fifth payment")


charges()
reserve()
arithmetic()


def recovery():
    # Two row labels, two column labels and one common contact k.
    # Original rectangles ij are all crossed. Each column has a shared
    # leg kj, with a second contact whose crossing leg stays put.
    # Synthetic incidence test including ties, not an attaining history.
    # Events are tested at prices in 1..6. Old deadline = min blocker price.
    trials=tight=0
    for v in product((1,3,5),repeat=5):
        row=v[:2]
        col=v[2:4]
        backup=v[4]
        for lift in ((2,0),(0,2),(2,2)):
            new_col=[min(6,p+d) for p,d in zip(col,lift)]
            for a,b in ((1,2),(2,4),(4,6)):
                # Distinct contacts use masses 1/2. Omit the rank
                # padding (b-c) by testing only ranks strictly below c.
                for c in range(1,a+1):
                    recovered=[0]*(b-a)
                    short=Q(0)
                    load=Counter()
                    for i,j in product(range(2),repeat=2):
                        old=max(row[i],col[j])
                        rank=min(old,backup)
                        if rank>=c:
                            continue
                        # normalized original masses 1/4
                        after=min(max(row[i],new_col[j]),backup)
                        for t in range(a+1,b+1):
                            if t<=after:  # ties pessimistically retained
                                recovered[t-a-1]+=Q(1,4)
                        # Use lambda=1. The second leg has zero raise.
                        short+=Q(1,4)*(1-Q(int(old<c)+int(backup<c),2))
                        if old<c:
                            load[j]+=Q(1,8)
                    assert all(x<=Q(1,4) for x in load.values())
                    cap=short+sum(load[j] for j in range(2) if col[j]<c and new_col[j]>a)
                    assert max(recovered)<=cap
                    tight+=int(max(recovered)==cap>0)
                    trials+=1
    assert tight>0
    print("PASS H60 blocker bins",trials,"positive tight",tight)


recovery()
