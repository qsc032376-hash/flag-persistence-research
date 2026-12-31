"""Exact rooted recursions, shared prices, four-label bounds. Standard library."""
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product
from fractions import Fraction as F
from math import factorial, prod
from pathlib import Path
import csv
import io
import sys
if not __debug__:
    raise RuntimeError("enable assertions")


def edges(V):
    return tuple(combinations(sorted(V), 2))


def lives(G, H):
    A = {}
    for u, v in G:
        A.setdefault(u, set()).add(v)
        A.setdefault(v, set()).add(u)
    return {g for g in H & G if A[g[0]].isdisjoint(A[g[1]])}


def dp(m, co, H, S, w, price, transfer=None, return_path=False):
    """H is the full original set. co is an ordered list of core pairs.
    S contains one or two root labels. w[T] weights support T.
    price[(t,g)] prices a lost slot. transfer[(t,z,i)] is signed.
    Returns optimum in count units, measured relative to the core.
    """
    assert len(S) in (1,2) and m>0
    C = set(range(m))
    assert C.isdisjoint(S) and sorted(co)==list(edges(C))
    h = len(H.intersection(co))
    assert set(co[:h])==H.intersection(co)
    G = [set(co[:t]) for t in range(len(co)+1)]
    O = H.intersection(edges(C|S))
    assert lives(O, O)==O
    K = [lives(g,O) for g in G]
    root_edges = sorted(set(edges(C|S))-set(co))
    policy = {}

    @lru_cache(None)
    def best(t,mask):
        P = {d for j,d in enumerate(root_edges) if mask >> j & 1}
        choices = []
        if O <= G[t] | P and t < len(co):
            choices.append((co[t],t+1,mask))
        choices.extend((d,t,mask|(1<<j)) for j,d in enumerate(root_edges)
                       if d not in P and (d in O or O <= G[t] | P))
        ans = None
        for d,u,Q in choices:
            post = lives(G[u] | P | {d}, O)
            gain = sum(w[frozenset(T)] for g in post if (T := set(d+g)&S))
            if u>t:
                gain -= sum(price[(u,g)] for g in K[u]-post)
            elif transfer is not None and d[0] in C:
                gain += transfer.get((t,d[1],d[0]),0)
            value = gain + best(u,Q)
            if ans is None or value>ans:
                ans = value
                policy[t,mask] = d,u,Q
        return ans if ans is not None else 0

    value = best(h,0)
    if not return_path:
        return value
    state = h,0
    order = list(co[:h])
    while state in policy:
        d,u,Q = policy[state]
        order.append(d)
        state = u,Q
    return value,tuple(order)


def direct(order,H,disjoint=False):
    """Independent rank calculation of post-insertion score."""
    rank={g:j for j,g in enumerate(order)}
    assert tuple(sorted(order)) == edges({x for g in order for x in g})
    assert set(order[:len(H)])==H
    def time(i,j):
        return rank[tuple(sorted((i,j)))]
    V=set().union(*order)
    total=0
    for i,j in H:
        k=time(i,j)
        end=min([len(order)]+[max(time(i,v),time(j,v)) for v in V-{i,j}])
        assert end>k
        total+=sum(not disjoint or {i,j}.isdisjoint(order[t]) for t in range(k,end))
    return total


def weights(S,k):
    return {frozenset(T):F(1,k-1) if len(T)==1 else F(1)
            for i in (1,2) for T in combinations(S,i)}


def slots(co,H):
    return [(t,g) for t in range(1,len(co)+1)
            for g in sorted(lives(set(co[:t]),H))]


def check_capacity(co,H,fees):
    expected=set(slots(co,H))
    assert all(set(f)==expected and all(v>=0 for v in f.values()) for f in fees.values())
    assert all(sum(f[gt] for f in fees.values())<=1 for gt in expected)


def prices(m,co,H,R,q,maps=None):
    """q[S] assigns nonnegative integer weights to pairs. Supply one common denominator."""
    pairs = [frozenset(S) for S in edges(R)]
    assert set(pairs)==set(q) and min(q.values())>=0 and sum(q.values())>0
    if maps is not None:
        assert set(maps)==set(pairs)
        assert all(sum(maps[S].get((t,z,i),0) for S in pairs if z in S)==0
                   for z in R for i in range(m) for t in range(len(co)+1))
    fees={S:{gt:F(q[S],sum(q.values())) for gt in slots(co,H)} for S in pairs}
    check_capacity(co,H,fees)
    return [dp(m,co,H,S,weights(S,len(R)),fees[S],None if maps is None else maps[S])
            for S in pairs]


def unit(m,n,co,H):
    S=set(range(m,n))
    w={frozenset(T):1 for j in (1,2) for T in combinations(S,j)}
    val,order=dp(m,co,H,S,w,{gt:1 for gt in slots(co,H)},return_path=True)
    assert tuple(g for g in order if g[1]<m)==co
    assert direct(order,H)-direct(co,H.intersection(co))==val
    return val


def local4(H):
    return (sum(bool(H.intersection((u,v))) for u,v in
                [((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))])
            -2*any(all(tuple(sorted((u,v))) in H for v in range(4) if v!=u)
                   for u in range(4)))


def tests4(compare):
    if compare:
        import runpy
        paths=runpy.run_path(str(Path(__file__).resolve().parents[2]/
                                "round-3"/"attachment_verify.py"))["paths"]
    groups,pattern={},{}
    tested=0
    for order in permutations(edges(range(4))):
        for j in range(5):
            H=frozenset(order[:j])
            if lives(H,H)!=H:
                break
            tested+=1
            v=direct(order,H)
            pattern[H]=max(pattern.get(H,0),direct(order,H,True))
            for m in (2,3):
                co=tuple(g for g in order if g[1]<m)
                key=m,co,H
                ans=v-direct(co,H.intersection(co))
                groups[key]=max(ans,groups.get(key,ans))
    assert all(local4(H)==best for H,best in pattern.items())
    print("L31 K4 triangle-free patterns",len(pattern),"admissible orders with prefix sizes",tested)
    assert len(pattern)==41
    for m in (3,2):
        total=0
        for (k,co,H),maximum in groups.items():
            if m!=k:
                continue
            total+=1
            assert unit(m,4,co,H)==maximum
            if m==3 and compare:
                N=frozenset(i for i,j in H if j==m)
                assert paths(m,co,len(H.intersection(co)),N,1)==maximum
        print("L27" if m==3 else "L28",4-m,"roots, exact DP versus direct maxima",total)


def tests5():
    H={(0,1)}
    order=((0,1),(0,3),(1,3),(0,4),(1,4),(0,2),(1,2),(2,3),(2,4),(3,4))
    co=tuple(g for g in order if g[1]<3)
    counts=[]
    for roots in ({3},{4},{3,4}):
        diff=0
        for t,d in enumerate(order):
            if d in co:
                current=set(order[:t+1])
                core=current.intersection(co)
                diff+=len(lives(core,H)-lives(current.intersection(edges(roots|set(range(3)))),H))
        counts.append(diff)
    assert counts==[1,1,1]
    print("L29 singleton losses versus true union",counts)
    for original in (0,1):
        prefix=((0,2),(1,2),(0,3),(1,4))+((3,4),)*original
        H=frozenset(prefix)
        co=((0,2),(1,2),(0,1))
        best={}
        for suffix in permutations(sorted(set(edges(range(5)))-H)):
            rank=0 if original else suffix.index((3,4))+1
            ans=direct(prefix+suffix,H)-direct(co,H.intersection(co))
            best[rank]=max(ans,best.get(rank,ans))
        assert unit(3,5,co,H)==max(best.values())
        print("L30 root edge","original" if original else "by suffix rank",best)


def must_reject(action):
    try:
        action()
    except AssertionError:
        return
    raise AssertionError("accepted invalid certificate")


def tests_prices():
    co=((0,3),(0,1),(1,2),(1,3),(2,3),(0,2))
    H={(0,3),(0,4),(1,4),(2,4)}
    def singleton(q):
        return [dp(4,co,H,{i},{frozenset([i]):1},{gt:p for gt in slots(co,H)})
                for i,p in enumerate(q,4)]
    uniform=singleton((F(1,2),F(1,2)))
    biased=singleton((1,0))
    print("L32 singletons",sum(uniform),sum(biased),uniform,biased)
    assert sum(uniform)>=sum(biased)+1
    co=((0,1),(0,3),(1,2),(0,2),(2,3),(1,3))
    H={(0,1),(2,4),(3,4),(0,3),(1,4)}
    R={4,5,6}
    p=[frozenset(S) for S in edges(R)]
    def priced(w,maps=None):
        return prices(4,co,H,R,dict(zip(p,w)),maps)
    uniform=priced((1,1,1))
    biased=priced((1,1,0))
    order=((0,1),(0,3),(1,4),(2,4),(3,4),(1,5),(1,6),(2,5),(2,6),(3,5),(3,6),
           (5,6),(1,2),(4,5),(4,6),(0,2),(2,3),(1,3),(0,4),(0,5),(0,6))
    assert tuple(g for g in order if g[1]<4)==co
    assert direct(order,H)-direct(co,H.intersection(co))==52
    assert uniform==[21,21,8] and biased==[F(41,2),F(41,2),8]
    print("L32 pairs",sum(uniform)+3,sum(biased)+3,"attained 52")
    maps={S:{} for S in p}
    maps[p[0]][(2,4,0)]=F(1,2)
    must_reject(lambda:priced((1,1,0),maps))
    maps[p[1]][(2,4,0)]=F(-1,2)
    assert sum(priced((1,1,0),maps))+3>=52
    must_reject(lambda:priced((-1,1,1)))
    must_reject(lambda:check_capacity(co,H,{S:{gt:F(1,2) for gt in slots(co,H)} for S in p}))
    print("L32 invalid signs, excess capacity and inconsistent transfers detected")
    co3=((0,1),(1,2),(0,2))
    H3={(0,4),(0,5),(1,5),(3,5)}
    R3={3,4,5}
    P3=[frozenset(S) for S in edges(R3)]
    assert not slots(co3,H3)
    arc={S:{} for S in P3}
    arc[P3[1]][(3,5,2)]=-1
    arc[P3[2]][(3,5,2)]=+1
    prior=prices(3,co3,H3,R3,dict.fromkeys(P3,1))
    after=prices(3,co3,H3,R3,dict.fromkeys(P3,1),arc)
    assert prior==[5,F(21,2),11] and after==[5,F(19,2),11]
    print("L32 pure schedule consistency",sum(prior),sum(after))


def aggregate(labels,mass,density):
    c=sum(mass[i] for i in labels)
    f={i:sum(density(i,j)*mass[j] for j in labels) for i in labels}
    h=sum(mass[i]*f[i] for i in labels)/2
    return (c*c*h-h*h)/2-sum(mass[i]*f[i]**3 for i in labels)/3


def label_table(write=False):
    all_types=("A0","X","U","Y","V")
    core=("A0","U","V")
    A=set(all_types[:3])
    mass=dict(zip(all_types,map(F,(".01",".022",".438",".022",".508"))))
    omitted={("X","V"):F(".00374"),("U","Y"):F(".00374"),("U","V"):F(".00152")}
    def density(i,j):
        if (i in A)==(j in A):
            return F(0)
        D=omitted.get((i,j) if i in A else (j,i),0)
        return 1-F(D,mass[i]*mass[j])

    buf=io.StringIO()
    out=csv.writer(buf,lineterminator="\n")
    out.writerow(["t1","t2","t3","t4","roots","mass","expected_G4","cap"])
    agg=[F(0)]*5
    centered=F(0)
    for T in combinations_with_replacement(all_types,4):
        a=[i for i in T if i in A]
        b=[i for i in T if i not in A]
        if len(a)>len(b):
            a,b=b,a
        measure=prod(mass[i] for i in T)/prod(factorial(T.count(i)) for i in set(T))
        if not a:
            value=F(0)
        elif len(a)==1:
            p=[density(a[0],i) for i in b]
            value=sum(p)-2*prod(p)
            if a[0] not in core and all(i in core for i in b):
                centered+=measure*value
        else:
            value=sum(1-(1-density(a[0],b[j]))*(1-density(a[1],b[1-j])) for j in range(2))
        k=sum(i not in core for i in T)
        agg[k]+=measure*value
        out.writerow([*T,k,measure,value,value*measure])
    assert sum(agg)==aggregate(all_types,mass,density)
    assert agg[0]==aggregate(core,mass,density)
    assert len(buf.getvalue().splitlines())==71
    path=Path(__file__).with_name("four_labels.csv")
    if write:
        path.write_bytes(buf.getvalue().encode("ascii"))
    assert path.read_bytes()==buf.getvalue().encode("ascii")
    print("L31 aggregate by external count 0 through 4",*agg)
    print("L31 total",sum(agg),"J cap",sum(agg[1:]))
    u=mass["A0"]+mass["U"]
    v=mass["V"]
    ds=omitted["U","V"]/mass["U"]
    do=omitted["U","V"]/v
    saving=F(0)
    for root in ("X","Y"):
        m=F(".17")
        t=v-m
        price=(u-3*do)**2
        star=t*v*v/2-t**3/3
        assert u>3*do and m>2*ds and t>0
        first=price*(m-2*ds)-star
        second=price-t*t-t*m/2
        assert min(first,second)>0
        print("joint",root,"star",star,"slacks",first,second)
        saving+=mass[root]*star
        u,v,ds,do=v,u,do,ds
    assert centered==saving
    print("joint saving",saving,"J cap",sum(agg[1:])-saving,"q cap",sum(agg)-saving)


if __name__=="__main__":
    assert set(sys.argv[1:])<={"--r3","--write"}
    tests4("--r3" in sys.argv)
    tests5()
    tests_prices()
    label_table("--write" in sys.argv)
