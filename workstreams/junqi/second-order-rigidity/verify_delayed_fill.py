"""Check the strict rational comparisons and finite state incidences used in (D1)."""
from fractions import Fraction as Q
from itertools import combinations


def constants():
    low, high = Q(432, 1000), Q(433, 1000)
    bmax, bmin = 1-low, 1-high
    smin, smax = Q(12, 100), Q(25, 100)
    k, end = Q(49, 100), Q(491, 1000)
    eta, e = Q(1, 200), Q(1, 10**16)
    gamma = Q(1, 500000)
    volume = (high**2+bmax**2)/2
    root_bound = Q(11, 10**9)
    assert root_bound**2 > 2*e*bmax
    assert (end-k)*(end*(bmin-end)-3*high**2/16)>gamma
    assert (Q(18,100)/high+1)**2>2
    assert volume*(Q(18,100)*e+smax*root_bound)<gamma*eta
    negative = (smin-eta)*k**2/2-smin*(high-smin)**2/2
    positive = Q(18,100)*(bmax**2-k**2)/2
    assert negative>positive
    assert (low-eta)*(1-Q(2,6))>smax
    assert (low-eta)*(1-Q(2,4))>Q(1,8)
    assert 6*smax*e*eta/2<gamma
    assert bmax-k+root_bound<Q(8,100)
    assert Q(16,100)/k<Q(33,100)
    assert volume*Q(33,100)<Q(85,1000)<Q(88,1000)<(low-smax)*(k-e)
    assert low**2*(k**2-2*bmax*e)>Q(20,100)**2
    assert (low-eta)*(1-Q(2,32))>Q(4,10)
    assert volume*(Q(18,100)*e+Q(4,10)*root_bound)<gamma*eta
    assert 32*Q(4,10)*e*eta/2<gamma
    assert 32**3*e<smin/2
    ratio = Q(1, 10**7)
    assert volume*(Q(18,100)*e+high*root_bound)<gamma*eta
    assert high*root_bound*eta<gamma
    assert 4*high*bmax*k*ratio<gamma/2
    assert 8*high**2*ratio < (Q(2,10)*low-Q(2,100))/2
    assert (low-eta)*Q(7,8)>Q(2,10)
    assert 2048*e<smin/4
    assert 108*e<smin/4
    print("Rational parameter enclosure checks passed")
    print("Early inactive-column budget margin >=", negative-positive)
    print("Late fill-debit minus per-hole charge >=", (low-smax)*(k-e)-volume*Q(33,100))


def check_shape(a, b, s, e):
    allv = range(a+b)
    x, c, y, u = (set(range(start, end)) for start,end in
                  ((0,s), (s,a), (a,a+e), (a+e,a+b)))
    first, second = x|c, y|u
    original = {(i,j) for i in first for j in second if i not in x or j not in y}
    suffix = set(combinations(allv,2))-original
    suffix = sorted(suffix)
    neighbors = [set() for _ in allv]
    for i,j in original:
        neighbors[i].add(j)
        neighbors[j].add(i)
    previous = 0
    for index in range(1 << len(suffix)):
        gray = index ^ (index >> 1)
        if index:
            change = gray ^ previous
            i,j = suffix[change.bit_length()-1]
            for p,q in [(i,j),(j,i)]:
                if gray & change:
                    neighbors[p].add(q)
                else:
                    neighbors[p].remove(q)
        previous = gray
        active_a = {i for i in first if neighbors[i] & first}
        active_b = {i for i in second if neighbors[i] & second}
        a0, b0 = first-active_a, second-active_b
        x0, y0 = x&a0, y&b0
        vset = {i for i in u&active_b if not neighbors[i]&u}
        zset = {i for i in c&active_a if not neighbors[i]&c}
        alive = {(i,j) for (i,j) in original if not neighbors[i]&neighbors[j]}
        saved_slow, saved_fast = 0, 0
        ia2 = sum(len(neighbors[i]&first) for i in first)
        ib2 = sum(len(neighbors[i]&second) for i in second)
        w = len(active_a-zset)+len(x0)
        assert w>=s and ia2<=w*w+2*s*(a-w)
        ell = len(active_b-vset)
        assert ib2<=ell*ell+2*e*len(vset)
        for i in x0:
            missing = y-neighbors[i]
            exposed = {j for j in vset if (neighbors[j]&second)<=missing}
            assert exposed == {j for j in active_b if (i,j) in alive}
            ell_i = len(active_b-exposed)
            assert ib2<=ell_i*ell_i+2*len(missing)*len(exposed)
            saved_fast += len(exposed)
        for j in y0:
            missing = x-neighbors[j]
            exposed = {i for i in zset if (neighbors[i]&first)<=missing}
            assert exposed == {i for i in active_a if (i,j) in alive}
            saved_slow += len(exposed)
        assert len(alive) == len(a0)*len(b0)-len(x0)*len(y0)+saved_fast+saved_slow
        assert len(original)-len(alive)>=(a-s)*len(active_b&u)
        u_one = {vertex for vertex in u if neighbors[vertex]&u}
        assert len(u_one)**2+2*e*b>=ib2
        assert len(original)-len(alive)>=a*len(u_one)
        for column in y:
            if neighbors[column]&x:
                fill_debit = len(neighbors[column]&u)*len(neighbors[column]&first)
                assert len(original)-len(alive)>=fill_debit
    return 1 << len(suffix)


if __name__ == "__main__":
    constants()
    shapes, states = 0, 0
    for total in range(4,8):
        for a in range(2,total-1):
            b = total-a
            for s in range(1,a):
                for e in range(1,b):
                    states += check_shape(a,b,s,e)
                    shapes += 1
    print(f"Finite incidence, capacity and fill-debit checks passed on {states} states in {shapes} rectangle shapes (n=4..7)")
