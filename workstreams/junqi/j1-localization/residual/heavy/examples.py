"""Weighted binary regressions for (1), (2), the edit and the omission tail."""
from fractions import Fraction as Q
from itertools import combinations, permutations

if not __debug__:
    raise SystemExit("enable assertions")

ALPHA = Q(".432584")
RAD = Q(".000001")

def check(name, masses, edges, residual=True):
    values = list(map(Q, masses))
    assert sum(values) == 1 and min(values) > 0
    n = len(values)
    labels = range(n)
    links = {tuple(sorted(e)) for e in edges}
    pairs = list(combinations(labels, 2))
    assert links <= set(pairs)
    M = [[int(tuple(sorted((i, j))) in links) for i in labels] for j in labels]
    h = sum(values[i]*values[j] for i, j in links)
    f = [sum(M[i][j]*values[j] for j in labels) for i in labels]
    moment = sum(values[i]*f[i]**2 for i in labels)
    sigma = h-moment
    var = sum(values[i]*(f[i]-2*h)**2 for i in labels)
    assert var+sigma == h-4*h*h
    triples = list(combinations(labels, 3))
    counts = {t: sum(M[i][j] for i, j in combinations(t, 2)) for t in triples}
    assert max(counts.values()) < 3
    assert sigma == sum(values[i]*values[j]*values[k]
                        for (i,j,k),w in counts.items() if w == 1)

    free = 1
    best = -1
    for mask in range(2**n):
        cols = [(mask >> i)&1 for i in labels]
        def size(i):
            return values[i]*cols[i]
        p = sum(map(size, labels))
        g = p*(1-p)
        H = sum(values[i]*values[j] for i,j in pairs
                if cols[i] != cols[j] and not M[i][j])
        ia = sum(values[i]*values[j] for i,j in links if cols[i] and cols[j])
        ib = sum(values[i]*values[j] for i,j in links if not cols[i]+cols[j])
        E = H+ia+ib
        free = min(free,E)
        hole = [sum(values[j] for j in labels if cols[i] != cols[j] and not M[i][j])
                for i in labels]
        inside = [sum(values[j] for j in labels if cols[i] == cols[j] and M[i][j])
                   for i in labels]
        T = sum(values[i]*values[j]*values[k] for i,j,k in triples
                if all(M[a][b] != (cols[a] != cols[b])
                       for a,b in combinations([i,j,k],2)))
        C = (1-p)*ia+p*ib
        assert h == g-E+2*(ia+ib)
        assert T == sum(values[i]*hole[i]*inside[i] for i in labels)-C
        assert sigma == E-4*C-sum(values[i]*(hole[i]-inside[i])**2 for i in labels)
        for j in labels:
            if cols[j] or not (p <= ALPHA <= p+values[j]):
                continue
            x = [size(i) for i in labels]
            x[j] = ALPHA-p
            crossing = sum(x[u]*(values[v]-x[v])+x[v]*(values[u]-x[u])
                           for u,v in links)
            best = max(best, crossing)
    assert best >= 0
    edit = h + ALPHA*(1-ALPHA) - 2*best
    assert h > Q(".1945") and var > Q("4e-11")
    assert Q(".040900") > sigma > (edit+RAD)**2/9
    if residual:
        assert sigma < (edit-RAD)**2/5
    else:
        assert sigma > (edit+RAD)**2/5
    if residual and h < Q(".2375"):
        assert sigma > Q(".18")*(edit+RAD)**2
    print(f"{name}  h={h}  sigma={sigma}  V={var}  free={free}  edit(.432584)={edit}")
    return h, sigma, free, best


def root_caps(n):
    # A successful comparison is charged here only when the root
    # belongs to its labels and the comparison uses at least 3 labels.
    labels = tuple(range(n))
    pairs = tuple(combinations(labels,2))
    count = 0
    for order in permutations(pairs):
        for k in range(len(pairs)+1):
            adj = [set() for _ in labels]
            original = [[0]*n for _ in labels]
            score = [0]*n
            for i,(u,v) in enumerate(order):
                if i < k:
                    if adj[u] & adj[v]:
                        break
                    original[u][v] = original[v][u] = 1
                adj[u].add(v)
                adj[v].add(u)
                for x,y in order[:min(k,i)]:
                    if not adj[x] & adj[y]:
                        for root in {x,y,u,v}:
                            score[root] += 1
            else:
                for root in labels:
                    for mask in range(1, 1<<n):
                        A = [i for i in labels if mask>>i&1]
                        if root in A or len(A)==n-1:
                            continue
                        B = [i for i in labels if i!=root and i not in A]
                        if any(original[i][j] for X in [A,B]
                               for i,j in combinations(X,2)):
                            continue
                        a,b = len(A),len(B)
                        u = sum(original[root][i] for i in A)
                        v = sum(original[root][i] for i in B)
                        D = a*b-sum(original[i][j] for i in A for j in B)
                        assert u*v<=D
                        assert 6*score[root] <= (
                            6*(a*b+D)*(a+b)+3*(b*b-a*a)*(v-u)-2*(u**3+v**3))
                        count += 1
    print(f"PASS root cap, {n} labels, {count} valid order/break/root/split choices")

def main():
    for x,y,benchmark in [(".48",".50",True), (".39",".609",False), (".39",".6087",False)]:
        a,b = Q(x),Q(y)
        h, sigma, free, best = check("biclique + isolates",[a,b,1-a-b],
                                     [(0,1)],not benchmark)
        assert sigma == h*(1-a-b) and free == a*(1-a-b)
        assert best == (ALPHA*b if benchmark else a*(1-ALPHA))
    h,sigma,free,_ = check("binary rectangle",[".001",".389",".30",".31"],
                           [(0,3),(1,2),(1,3)])
    assert sigma == Q(".001")*Q(".30")*Q(".699")
    assert free == Q(".0003")
    check("biclique + C5",[".39",".609"]+[".0002"]*5,
          [(0,1),(2,3),(3,4),(4,5),(5,6),(6,2)])
    check("large rectangle",[".0015",".3885",".30",".31"],
          [(0,3),(1,2),(1,3)])
    check("biclique + larger C5",[".39",".6087"]+[".00026"]*5,
          [(0,1),(2,3),(3,4),(4,5),(5,6),(6,2)])
    print("PASS all step colorings and prescribed-size edit extrema")
    root_caps(3)
    root_caps(4)

if __name__ == "__main__":
    main()
