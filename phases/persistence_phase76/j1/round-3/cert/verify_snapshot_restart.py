"""Exact finite comparator checks; no external data or dependencies."""
from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb

def audit(n):
    pairs = list(combinations(range(n), 2))
    idx = {e:i for i,e in enumerate(pairs)}
    def edge(x,y):
        return idx[tuple(sorted((x,y)))]
    N = len(pairs)
    full = (1<<N)-1
    seq = [tuple(i for i in range(N) if mask>>i&1) for mask in range(full+1)]
    tr = [sum(1<<edge(x,y) for x,y in combinations(t,2)) for t in combinations(range(n),3)]
    tri = []
    for mask in range(full+1):
        z = 0
        for f in tr:
            if f&mask == f: z |= f
        tri.append(z)
    def score(order,norig):
        mask = orig = q = 0
        for j,i in enumerate(order):
            assert not mask>>i&1
            mask |= 1<<i
            if j<norig:
                orig = mask
                assert tri[mask]==0
            q += (orig & ~tri[mask]).bit_count()
        return q
    h0 = tuple(i for i,(x,y) in enumerate(pairs) if x<2<=y)
    template = h0+tuple(i for i in range(N) if i not in h0)
    wins = []
    mask = 0
    for j,i in enumerate(template):
        mask |= 1<<i
        for k in h0:
            if mask>>k&1 and not tri[mask]>>k&1 and set(pairs[k]).isdisjoint(pairs[i]):
                wins.append((k,i))
    assert wins
    reps = []
    for p in permutations(range(n)):
        mp = [edge(p[x],p[y]) for x,y in pairs]
        reps.append((tuple(mp[i] for i in template),sum(1<<mp[i] for i in h0),
                     [(1<<mp[i])|(1<<mp[k]) for i,k in wins]))
    # Per snapshot, check the exact expected template count over all injections.
    for j in range(full+1):
        U = j.bit_count()
        ds = [sum(v in pairs[i] for i in seq[j]) for v in range(n)]
        d4 = U*(U+1)-sum(d*d for d in ds)
        a = sum((z&j)==z for _,_,ww in reps for z in ww)
        assert a*6*comb(n,4)==len(reps)*len(wins)*d4
    cuts = attempts = 0
    for h in range(full+1):
        if tri[h]: continue
        rem = full ^ h
        if n==4:
            schedules = ((s,t) for s in permutations(seq[rem]) for t in range(len(s)+1))
        else:
            def masks(m):
                t = m
                while True:
                    yield seq[t]+seq[m^t], t.bit_count()
                    if not t: break
                    t = (t-1)&m
            schedules = masks(rem)
        for suffix,T in schedules:
            cuts += 1
            old = score(seq[h]+suffix,h.bit_count())
            g = h
            sw = 0
            for i in suffix[:T]:
                g |= 1<<i
                sw += (h&tri[g]).bit_count()
            j = tri[g]
            L = h&~j
            r = g&~j&~h
            W,R,U = (h&j).bit_count(),r.bit_count(),j.bit_count()
            assert R+U==W+T
            A = comb(W+1,2)+T*W-sw
            assert score(seq[h]+suffix[:T],h.bit_count()) == A+comb(L.bit_count()+1,2)+L.bit_count()*(T+W)
            for order,FH,ww in (reps if n==4 else [reps[cuts%len(reps)]]):
                attempts += 1
                middle = tuple(i for i in order if (j>>i)&1)
                ndes = (j&FH).bit_count()
                value = score(middle,ndes)
                assert value>=sum((z&j)==z for z in ww)
                new = score(seq[L]+seq[r]+middle+suffix[T:],L.bit_count()+R+ndes)
                assert new-old>=comb(R+1,2)+R*U+value-A
    print('n',n,'cuts',cuts,'comparators',attempts,'template disjoint successes',len(wins))
c = F('.0437272942214410')
a = 1-8*c
assert 0<a<1
slope = (1-a)/a
assert slope>F('.53803172667') and F('2.392')**2*4*c>1
print('slope',slope)
audit(4)
audit(5)

u = F('1.308')
T = (u**4-u*u+2*u)/(2*(1+u*u)**2)
R = (3*u**7+11*u**5-43*u**3+48*u**2-3*u)/(96*(1+u*u)**4)
atan_upper = sum((-1)**k/u**(2*k+1)/(2*k+1) for k in range(41))
for row in [('1e-9','.2069','.538','.000076','.043726877'),
            ('1e-12','.20693','.53803172','.0000024','.043727184')]:
    eps,H,s,d,cap = map(F,row)
    assert s<=slope and 4*c*d*d>=eps and H+d<T and u>1
    upper = H*T-H*H/2-s*(T-H-d)**2/2+atan_upper/32-R
    assert upper<cap<c-eps
    print('if gap at most',eps,'and h at most',H,'then q <',cap)
