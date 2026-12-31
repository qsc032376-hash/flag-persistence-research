"""Finite terminal-window oracle, including exact price comparison after adjacent moves."""
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from functools import lru_cache

if not __debug__:
    raise RuntimeError("enable assertions")

W = ((0,1),(0,2),(0,3),(1,4))
E = sorted(set(combinations(range(5),2))-set(W))
color = (0,1,1,1,0)
assert all(color[i]!=color[j] for i,j in W)
legs = [[[E.index(tuple(sorted((j,k)))) for j in g if tuple(sorted((j,k))) in E]
         for k in range(5) if k not in g] for g in W]


def covers(Y, past, seq, price):
    """Lists, direct dual and minimum compatible coverage."""
    need = []
    for i in Y:
        for pair in legs[seq[i]]:
            valid = [e for e in pair if price[e] >= 4-i]
            assert valid
            if not any(e in past for e in valid):
                need.append(valid)
    forced = {p[0] for p in need if len(p)==1}
    edges = {tuple(sorted(p)) for p in need if not forced.intersection(p)}
    for s,t in edges:
        assert sum(color[v] for j in (s,t) for v in E[j])%2==1

    @lru_cache(None)
    def match(A):
        return max((1+match(A-{s,t}) for s,t in edges if s in A and t in A), default=0)

    target = len(forced)+match(frozenset(range(len(E))))
    direct = min(len(set(pat)) for pat in product(*need))
    assert direct == target
    return target


def controls(seq, price):
    count = 0
    for i in range(4):
        past = {e for e,p in enumerate(price) if p>4-i}
        for j in range(i+1,5):
            rows = range(i,j)
            b = [sum(4-x<p<=4-i for p in price) for x in range(i,j+1)]
            slopes = []
            x = 0
            while x<j-i:
                slope,y = min((Q(b[z]-b[x],z-x),z) for z in range(x+1,j-i+1))
                slopes += [slope]*(y-x)
                x=y
            for n in range(j-i+1):
                for Y in combinations(rows,n):
                    cost = covers(Y,past,seq,price)
                    if Y==tuple(range(i,i+n)):
                        assert cost==b[n]
                    assert cost>=sum(slopes[z-i] for z in Y)
                    count+=1
    return count


# Prices can always be lowered to the largest assigned integer rank.
# Enumerate all integer prices directly to avoid using the oracle to certify itself.
prices = list(product(range(5), repeat=6))
def valid(seq,p):
    return all(max(p[j] for j in pair)>=4-i for i,g in enumerate(seq) for pair in legs[g])


trial = (0,1,2,3)
old = (4,4,4,3,0,0)
assert valid(trial,old) and sum(old)==15
assert covers([3],{0,1,2},trial,old)==0
best = {}
for seq in permutations(trial):
    best[seq]=min(sum(p) for p in prices if valid(seq,p))
adj=[best[trial[:i]+(trial[i+1],trial[i])+trial[i+2:]] for i in range(3)]
assert best[trial]==15<=min(adj)
assert best[(0,3,1,2)]==min(best.values())==14
print("trial",best[trial],"adjacent",*adj,"block move",min(best.values()))
optima = [(s,p) for s,c in best.items() if c==14 for p in prices if sum(p)==c and valid(s,p)]
print("optima",len(optima),"window subsets",sum(controls(*entry) for entry in optima))
