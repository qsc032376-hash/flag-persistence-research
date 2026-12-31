"""M41-M42 and H31. Exact tests. Polynomials are in increasing powers."""
from fractions import Fraction as Q
from itertools import product


if not __debug__:
    raise RuntimeError("assertions required")


def poly(*coefs):
    c = list(map(Q, coefs))
    while c and not c[-1]:
        c.pop()
    return tuple(c)


def add(*args):
    return poly(*(sum(p[i] for p in args if i < len(p))
                  for i in range(max(map(len, args)))))


def scale(p, x):
    return poly(*(x*t for t in p))


def mul(p, q):
    c = [Q(0)]*max(0,len(p)+len(q)-1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            c[i+j] += x*y
    return poly(*c)


def value(p, t):
    y = Q(0)
    for x in reversed(p):
        y = t*y+x
    return y


def quo(p, q):
    assert q
    c = [Q(0)]*max(0, len(p)-len(q)+1)
    while len(p) >= len(q):
        i = len(p)-len(q)
        c[i] = p[-1]/q[-1]
        p = add(p, scale((Q(0),)*i + q, -c[i]))
    return poly(*c), p


def derivative(p):
    return poly(*(i*x for i,x in enumerate(p) if i))


def normalize(p):
    return scale(p, 1/abs(p[-1])) if p else ()


def chain_for(p):
    """Sturm chain of the squarefree part with endpoint factors removed."""
    for x in (0,1):
        while value(p,x) == 0:
            p,r = quo(p,poly(-x,1))
            assert not r
    g,h = p,derivative(p)
    while h:
        g,h = h,normalize(quo(g,h)[1])
    f,r = quo(p,g)
    assert not r
    chain = [normalize(f)]
    if len(f) > 1:
        chain.append(normalize(derivative(f)))
        while len(chain[-1]) > 1:
            rem = quo(chain[-2],chain[-1])[1]
            assert rem
            chain.append(normalize(scale(rem,-1)))
    return chain


def variations(chain, t):
    signs = [v > 0 for p in chain if (v := value(p,t)) != 0]
    return sum(a != b for a,b in zip(signs,signs[1:]))


def strict(*polynomials):
    """A rational point of simultaneous strict positivity or None."""
    p = poly(1)
    for f in polynomials:
        if not f:
            return None
        p = mul(p,f)
    chain = chain_for(p)
    todo = [(Q(0),Q(1))]
    while todo:
        l,r = todo.pop()
        n = variations(chain,l)-variations(chain,r)
        assert n >= 0
        if n == 0:
            tests = [(l+r)/2]
        elif n == 1 and l > 0 and r < 1:
            tests = [l,r]
        else:
            # Finitely many roots. A nonroot strictly inside always exists.
            j = 2
            while True:
                m = l+(r-l)/j
                if value(chain[0],m):
                    break
                j += 1
            todo.extend([(l,m),(m,r)])
            tests = [m]
        for x in tests:
            if all(value(f,x)>0 for f in polynomials):
                return x
    return None


def edge(B,J,F):
    """Rational positive-change (z,t) or None on a full edge sector."""
    z = strict(scale(B,-1))
    if z is not None:
        t = Q(1)
        while value(B,z) >= t*value(J,z)+t*t*value(F,z):
            t /= 2
        return z,t
    z = strict(add(scale(B,-1),J,F))
    if z is not None:
        return z,Q(1)
    z = strict(scale(F,-1),J,scale(add(J,scale(F,2)),-1),
               add(mul(J,J),scale(mul(B,F),4)))
    if z is not None:
        return z,-value(J,z)/(2*value(F,z))
    return None


def triple(P, K):
    """Test K*11' - P. Return (pass, lower on K), with None if impossible."""
    P = tuple(tuple(Q(x) for x in row) for row in P)
    K = Q(K)
    a = 2*P[0][2]-P[0][0]-P[2][2]
    b = 2*P[1][2]-P[1][1]-P[2][2]
    c = (a+b-2*P[0][1]+P[0][0]+P[1][1])/2
    d = a*b-c*c
    x,y = (P[2][2]-P[i][2] for i in (0,1))
    if min(a,b,d) < 0:
        return False,None
    if d > 0:
        m = (b*x*x-2*c*x*y+a*y*y)/d
    elif a > 0 and a*y == c*x:
        m = x*x/a
    elif b > 0 and b*x == c*y:
        m = y*y/b
    elif not x and not y:
        m = Q(0)
    else:
        return False,None
    lower = P[2][2]+m
    return K >= lower,lower


def check_psd(M):
    def det(i,j):
        return M[i][i]*M[j][j]-M[i][j]**2
    if any(M[i][i]<0 or det(i,(i+1)%3)<0 for i in range(3)):
        return False
    (a,b,c),(_,d,e),(_,_,f) = M
    return a*d*f+2*b*c*e-a*e*e-d*c*c-f*b*b >= 0


def regression():
    n = 0
    for a,b,c,u,v,w in product(range(-2,3),repeat=6):
        M = ((a,u,v),(u,b,w),(v,w,c))
        P = tuple(tuple(Q(3)-x for x in row) for row in M)
        assert triple(P,Q(3))[0] == check_psd(M)
        n += 1
    print("M41 exact Schur vs all principal minors",n)
    for p in (Q(4,5),Q(6,5)):
        H,K,M = Q(3,4),Q(1),Q(6,5)
        P = ((H,M,p),(M,H,p),(p,p,H))
        assert all((K-H)**2 > (K-P[i][(i+1)%3])**2 for i in range(3))
        ok,lower = triple(P,K)
        assert not ok
        assert lower == (None if p < 1 else Q(21,20))
        print("all pairs pass, triple fails, lower on K",lower)
    # Boundary, singular and narrow-interval stress cases.
    x,y = poly(0,1),poly(1,-1)
    assert strict(x,y) is not None
    assert strict(x,scale(x,-1)) is None
    t = poly(-1,2)
    assert strict(scale(mul(t,t),-1)) is None
    assert strict(mul(mul(t,t),x),y) is not None
    gap = Q(1,10**22)
    z = strict(t,add(scale(t,-1),poly(gap)))
    assert 0 < value(t,z) < gap
    assert edge((),(),()) is None
    assert edge((),(),poly(-1)) is None
    assert edge(poly(1),poly(2),poly(-1)) is None
    assert edge(poly(1),poly(2),()) is not None
    assert edge(poly(-1),(),poly(-100)) is not None
    print("M42 strict Sturm controls, including width",gap/2)
    # q0 + e[-x^2/5+x^3-x^4-y^2], x=(3p1-1)/2, y=p2-p3.
    # Every tensor entry is nonnegative by the explicit bound below.
    q0,eps = Q(1,30), Q(1,1000)
    assert q0-(Q(1,5)+3)*eps > 0 and q0+(Q(1,5)+3)*eps < Q(1,4)
    count = 0
    for i,j,k in [(0,1,2),(1,2,0),(2,0,1)]:
        a = [(),(),()]
        a[j], a[k] = x,y
        X = scale(add(scale(a[0],3),poly(-1)),Q(1,2))
        Y = add(a[1],scale(a[2],-1))
        X2 = mul(X,X)
        B = add(scale(X2,Q(1,5)),mul(Y,Y))
        J = mul(X2,X)
        F = scale(mul(X2,X2),-1)
        assert strict(scale(B,-1)) is None
        assert strict(add(scale(B,-1),J,F)) is None
        witness = edge(B,J,F)
        if witness is not None:
            s,r = witness
            assert 0 < r < 1 and 0 <= s <= 1
            assert -value(B,s)+r*value(J,s)+r*r*value(F,s)>0
            count += 1
    assert count == 2
    print("M42 synthetic tensor passes Hessian and boundary, fails inside",count,"sectors")


def transport():
    """Two spoke rows, two contacts and two intervals with exact weights."""
    n=m=0
    for F in product((1,2),repeat=2):
        for l in product((0,1),repeat=2):
            for edges in product(range(3),repeat=4):
                left = [(i,s) for i in (0,1) for s in range(1,F[i]+1)]
                right = [(j,t) for j in (0,1) for t in range(l[j]+1,3)]
                L = (1 << len(left))-1
                R = (1 << len(right))-1
                def bitmask(flags):
                    return sum(1<<i for i,b in enumerate(flags) if b)
                def incidence(i,s,j,t):
                    return s >= t and s>edges[2*i+j]
                def cost(bits,weights):
                    return sum(x for k,x in enumerate(weights) if bits & (1<<k))
                lc = [cost(z,[1+i for i,s in left]) for z in range(L+1)]
                rc = [cost(z,[(1+j)*(3-t) for j,t in right]) for z in range(R+1)]
                ln = [bitmask(any(z & (1<<k) and incidence(i,s,j,t)
                                  for k,(i,s) in enumerate(left)) for j,t in right)
                      for z in range(L+1)]
                rn = [bitmask(any(z & (1<<k) and incidence(i,s,j,t)
                                  for k,(j,t) in enumerate(right)) for i,s in left)
                      for z in range(R+1)]
                # Exact minimum cover. For each uncovered left subset, buy
                # every one of its neighbors on the other side.
                mc = min(lc[L^z]+rc[ln[z]] for z in range(L+1))
                opt=None
                for a,b,u,v in product(range(F[0]+1),range(F[1]+1),
                                        range(l[0],3),range(l[1],3)):
                    p,c = (a,b),(u,v)
                    if any(p[i]>max(c[j],edges[2*i+j])
                           for i,j in product(range(2),repeat=2)):
                        continue
                    Y = bitmask(s>p[i] for i,s in left)
                    Z = bitmask(t<=c[j] for j,t in right)
                    assert not (ln[L^Y] & (R^Z))
                    price = lc[Y]+rc[Z]
                    opt = price if opt is None else min(opt,price)
                    delay = all(lc[z]<=rc[ln[z] & (R^Z)] for z in range(L+1)
                                if z & Y == z)
                    advance = all(rc[z]<=lc[rn[z] & (L^Y)] for z in range(R+1)
                                  if z & Z == z)
                    assert (delay and advance) == (price == mc)
                    m+=1
                assert opt == mc
                n+=1
    print("H31 discrete time-slot cover and both Hall tests",n,"models",m,"feasible policies")


def terminal_controls():
    bm = Q(".04372729422144104836")
    for b,z in [(Q(".611"),Q(".000049")),(Q(".62"),Q(".00516"))]:
        assert (1-b)/2-(1-b)**3/3+b*z < 4*bm
    h,a,b,e,p,C=map(Q,[".2401",".43",".52",".05",".025",".0437273"])
    def X(x,y,k):
        return (4*C-x*(1-y*y)/2+x**3/3-(h-Q(".15")*x*x)*k)/(x*y*y/2)
    assert a+b+e == 1 and p == e-p
    assert 0<X(a,b,p)<Q(".675")<Q(".83")**2
    assert 0<X(b,a,e-p)<Q(".102")<1-Q(".83")
    print("H31 residual scalar control",X(a,b,p),X(b,a,e-p))


if __name__ == "__main__":
    regression()
    transport()
    terminal_controls()
