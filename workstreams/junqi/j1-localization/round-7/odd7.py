"""Read-only rational checks for H36. Python 3.10 or newer."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement

if not __debug__:
    raise RuntimeError("enable assertions")
b0 = Q(".04372729422144104836")
gamma = Q(".538")
assert 8*b0 / (1-8*b0) > gamma
t = gamma


def verify_triangle(vertices, fee, h, mass, lam, depth=0):
    """Bernstein positivity of the symmetrized cubic at every triple."""
    assert depth < 20
    k = t/(24*(1+t)) if fee else 0
    # Symmetric polarizations of terms of degree <=3 in a,b,E.
    base = 8*b0-lam*(2-mass)
    def polar(u, v, w):
        a, b, r = u
        x, y, s = v
        i, j, z = w
        h1 = base - (a+x+i+b+y+j)/6 - h*(r+s+z)/3
        h3 = (a*x*i+b*y*j)/3 + (a*x*j+a*y*i+b*x*i)/6
        h3 += k*(4*(a*x*z+a*s*i+r*x*i) - 4*t*(a*s*z+r*x*z+r*s*i)
                 +t*t*(t+4)*r*s*z)
        return h1 + h3
    worst = min(polar(*triple) for triple in combinations_with_replacement(vertices,3))
    if worst > 0:
        return 1, depth, worst
    u, v, w = vertices
    def mid(a,b):
        return tuple((x+y)/2 for x,y in zip(a,b))
    l, m, n = mid(v,w), mid(u,w), mid(u,v)
    result = [verify_triangle(child, fee, h, mass, lam, depth+1)
              for child in [(u,n,m),(l,v,n),(w,m,l),(n,l,m)]]
    return (sum(r[0] for r in result), max(r[1] for r in result),
            min(r[2] for r in result))


def odd(k, h, lam):
    mass = Q(k-1,k)
    zero = Q(0)
    c = t*(1+t/2)
    z = mass/(1+2*c)
    u,v,w = (zero,zero,mass),(zero,mass,zero),(mass/2,mass/2,zero)
    d = c*z,c*z,z
    assert h > lam+Q('.175')
    x,y = verify_triangle([u,v,d],False,h,mass,lam),verify_triangle([d,v,w],True,h,mass,lam)
    print("cycle",k,"h<=",h,"lambda<=",lam,"leaves",x[0]+y[0],
          "depth",max(x[1],y[1]),"min x1e15",int(min(x[2],y[2])*10**15))


for args in [(5,".25",".018"),(7,".25",".0075"),(9,".25",".001"),
             (11,".21",".0001")]:
    odd(args[0],Q(args[1]),Q(args[2]))

# Cubic contact penalty. Value of psi at u=.08 and its chord.
s = Q(".08")
assert (s/4+Q(".25")-s)**3 <= (Q(".125")-s/2)**2
assert 4*s <= Q(".6")**2
assert Q(".3")/5 <= (1-Q(".3"))**2/8
assert (1-Q(".3"))**2*Q(6,49) == Q(".3")/5
rho = Q(".3")**2/10+Q(6,49)*(1-Q(".3"))**3/3
assert rho == Q(".023")


def high(h, lam):
    # Solve lower bound on cap M by monotone substitution, rounding down.
    m = Q(0)
    assert lam + 3*rho*Q(".4")**2 < Q(".5")
    for _ in range(7):
        m = Q(((4*b0-lam+rho*m**3)/(Q(".5")-lam)*10**9)//1,10**9)
    assert Q(".25") < m < Q(".4")
    assert 4*b0 > lam+(Q(".5")-lam)*m-rho*m**3
    if m <= Q(1,3):
        q = 1-3*m+Q(17,4)*m**2
    else:
        q = 3*m-Q(19,4)*m**2
        assert 3*m/2 >= 1-3*m/2
    assert 2*h > q
    print("bipartite h>=",h,"lambda<=",lam,"M>",m,"pivot slack x1e12",int((2*h-q)*10**12))


for h,lam in [(".234",".001"),(".235",".006"),(".236",".012"),(".237",".019"),
              (".238",".024"),(".24",".032"),(".24007",".0328"),(".245",".045"),
              (".248",".051")]:
    high(Q(h),Q(lam))

# Check per-contact minimum on the paid branch at several rational test points.
assert t/(2*(1+t)) < Q(".175")
for i in range(1,21):
    E = Q(i,40)
    for j in range(21):
        c = t*(1+t/2)
        a = E*c + Q(j,20)*(1-E*c)
        r = t*E
        z = (a-r-r*r/(2*E))/(1+t)
        u = a-r-z
        assert z >= 0 and u >= 0 and -u+r*r/(2*E)+z*r/E == 0
        assert (t*z*z+u*u)/2 + (r**3+3*z*r*r)/(6*E) == (
            t*(12*a*a-12*t*a*E+t*t*(4+t)*E*E)/(24*(1+t)))
print("contact tests",20*21)

# Finite mask regression. Both orders use the same designated graph.
n = 500
blocks = [range(245),range(245,490)] + [range(490+2*j,492+2*j) for j in range(5)]
def mask(v):
    return sum(1 << x for x in v)


def original(i,j):
    return set((i,j)) in ({0,1},{0,2}) or (min(i,j) >= 2 and abs(i-j) in (1,4))


old = [0]*n
for i, labels in enumerate(blocks):
    row = mask(x for j,group in enumerate(blocks) if original(i,j) for x in group)
    for v in labels:
        old[v] = row
assert all((old[v] >> v) & 1 == 0 for v in range(n))


def live(groups):
    graph = old[:]
    for i in groups:
        labels = blocks[i]
        for v in labels:
            graph[v] |= mask(labels) ^ (1 << v)
    return {(x,y) for y in range(n) for x in range(y)
            if (old[x] >> y) & 1 and not (graph[x] & graph[y])}


all_edges = live([])
assert sum(mask_row.bit_count() for mask_row in old) == 2*len(all_edges)
assert Q(len(all_edges),n*n) == Q(".24214")
late_cycle = live([0,1])
assert late_cycle == {(x,y) for x,y in all_edges if x >= 490}
assert Q(len(late_cycle),n*n) == Q(".00008")
assert {tuple(sorted((490+2*j,490+2*((j+1)%5)))) for j in range(5)} <= late_cycle
late_biclique = live(range(2,7))
assert late_biclique == {(x,y) for x,y in all_edges if y < 490}
assert len(late_biclique) == 245**2
assert not live(range(7))
print("same designated prefix",len(all_edges),"late cycle",len(late_cycle),
      "late biclique",len(late_biclique),"n",n)

# Odd walks in the finite suffix-pair graph of a sampled odd cycle
# cannot be shorter than the original odd girth. A free spectator lets
# the pair graph attain exactly that girth.
for k in (5,7,9,11):
    slots = [frozenset((x,y)) for x in range(k+1) for y in range(x)
             if x == k or x-y not in (1,k-1)]
    def conflict(a,b):
        if len(a & b) != 1:
            return False
        i,j = sorted(a ^ b)
        return j < k and j-i in (1,k-1)
    graph = {a : {b for b in slots if conflict(a,b)} for a in slots}
    girth = k+2
    for a in slots:
        frontier = {a}
        for length in range(1,k+1):
            frontier = {c for b in frontier for c in graph[b]}
            if length % 2 == 1 and a in frontier:
                girth = min(girth,length)
    assert girth == k
    print("cycle",k,"suffix pairs",len(slots),"odd girth",girth)

for k,y in ((5, Q(3,8)),(7,Q(5,12)),(9,Q(7,16)),(11,Q(9,20))):
    assert 1-Q(k,2*(k-1)) == y
    print("terminal single-leg lower",k,y)
