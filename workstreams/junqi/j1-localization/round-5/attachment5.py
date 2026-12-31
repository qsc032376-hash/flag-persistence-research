"""H27 / M25. Rational coverage of continuous stop states. No order enumeration."""
from fractions import Fraction as Q
from math import isqrt

if not __debug__:
    raise RuntimeError('assertions must be enabled')

S = 10**15
BLO = Q('.04372729422144104836')
BHI = Q('.04372729422144104837')
alpha = Q('.432585')
A0, A1, b = Q('.455'), Q('.459'), Q('.53')
K = Q('.025')
d0 = Q('.25')
Y, X, p = Q('.13'), Q('.07'), Q('.35')
j, q0 = Q('.615'), Q('.87')*b
G = Q('.225')
assert G**2 >= 2*K


def up(t):
    v = -(-t*S//1)
    return '%d.%015d' % divmod(v, S)


def root(t):
    t = max(Q(0), t)
    return Q(isqrt(t.numerator*S*S//t.denominator), S)


def retreat(x, u, k):
    if x*x <= 2*k-k*k:
        return min(u, root(2*k)+Q(1, S))
    return x-k-root(x*x-2*k+k*k)


def live(x, u, y, v, k):
    return (1-x)*(1-y)+k*(retreat(x,u,k)+retreat(y,v,k))


def prove_cells(test, target):
    stack = [(Q(0),Q(1),Q(0),Q(1),0)]
    count = depth = 0
    while stack:
        x,u,y,v,h = stack.pop()
        value = test(x,u,y,v)
        if value <= target:
            count += 1
            depth = max(depth,h)
            continue
        assert h < 23, (test.__name__, x,y, value, target)
        for i,w in ((x,(x+u)/2), ((x+u)/2,u)):
            for l,z in ((y,(y+v)/2), ((y+v)/2,v)):
                stack.append((i,w,l,z,h+1))
    assert count % 3 == 1
    print(test.__name__, 'leaves', count, 'depth', depth, 'ceiling', target)


def bridge():
    assert Y <= 1-A1/b
    assert (1-j*j)*b*b >= 2*d0*q0-d0*d0
    assert K < Q('.03') < X < Y < Q('.75')
    assert K < p < 1
    assert (1-K)*b > A1
    # Unused inversion or negative internal excess for early rank p.
    inv = A0*b*(X-Q('.03'))*(Q('.75')-Y)*3*(b*b-A1*A1)/16
    step = Q(1,10000)
    paid = 3*step
    assert paid > (A1*A1+b*b)*K*K/2
    loss = Q(0)
    for n in range(4,70):
        radius = (A1*A1*X*X+b*b*Y*Y+2*n*step)*(1/(A0*A0)+1/(b*b))
        loss += step*A0*b*max(0, (1-K)*p-root(radius)-Q(1,S))
    assert min(inv, loss) >= Q('.00004')
    print('common debit >= 0.000040, inversion', inv, 'negative excess', loss)
    # Regime with a shared debit vs regime in which every root is late.
    for late, target in [(False,Q('.00135')), (True,Q('-.00128'))]:
        def h24(x,u,y,v):
            L = live(x,u,y,v,K)
            g = max(0, 1-K-L/(1-K))
            cap = (1-K)*g*g
            if late:
                z = Y-K
                tail = z*max(0, 1-p-K*G/z)**2
                cap = max(cap, (1-K)*min(g,p-K)**2+tail)
            ca = (d0*u*u-b*cap)/2
            ci = max(A0*A0*ca,A1*A1*ca)
            old = root(d0*d0-b*b*(1-v*v))**3/3
            if y >= j:
                m = q0-d0
                w = root(q0*q0-b*b*(1-v*v))
                new = max(0,w-m)**2*(2*w+m)/6
                lost = (b-q0-K*A1)*A0*b*(j-K-K*G)
                old = max(old,min(new,old+lost))
            return ci+d0*b*b*v*v/2-old
        h24.__name__ = 'late' if late else 'early'
        prove_cells(h24,target)
    assert Q('.015')*(Q('.00135')+Q('.00128')) <= Q('.00004')


def scalar(t,T,d,D,r):
    # Original H24 parameters t <= e <= T, d <= degree <= D, full mass <= r.
    a, A = Q('.47')-T, Q('.47')-t
    c, C = 1-T, 1-t
    low, high = Q('.009')-T*(b-d), Q('.009')-t*(b-D)
    assert (b-D)*(Q(".47")-r) > Q(".009")
    k = high/((A-r)*b)
    assert A0<=a<=A<=A1 and 0<low<=high and k<=K
    split = Q('.2116')
    if A/C <= Q('.432584')+Q(1,32):
        split = Q('.2259')
    assert a/c > alpha
    core = C**4*(BHI-split*(a/c-alpha)**2)-low**2/2-low**3/(6*A**2)
    # Combine -e^2 c d from H c and +e^2 c d from the two-root bound.
    ext = Q('.2401')*C-(1-k)*a*a*b/2+D*high-Q('.00128')
    rest = T*T/2*(Q('.2401')-t*d-(1+2*a*(1-K)/b)*d*d)
    assert ext>0 and rest>0
    return core+T*ext+rest+T**3/6*(3*D-2*d**3/b**2)


def family():
    u = Q('.0127')
    d = Q('.225')
    fixed = scalar(u,u,d,d,Q('.01'))
    print('fixed H24 upper',up(fixed))
    assert fixed < BLO-Q('.000064')
    # Adaptive bisection in exceptional mass and degree, with closed faces.
    claim = BLO-Q('.000004')
    todo = [(Q('.011'), Q('.015'), Q('.20'), Q('.25'), 0)]
    count = depth = 0
    while todo:
        t,T,d,D,h = todo.pop()
        if scalar(t,T,d,D,Q('.01')) <= claim:
            count += 1
            depth = max(depth,h)
            continue
        assert h < 27, (t,d,scalar(t,t,d,d,Q('.01')))
        if 500*(T-t) > D-d:
            m = (t+T)/2
            todo.extend([(t,m,d,D,h+1),(m,T,d,D,h+1)])
        else:
            m = (d+D)/2
            todo.extend([(t,T,d,m,h+1),(t,T,m,D,h+1)])
    print('entire H24 box',count,'cells depth',depth,'upper',up(claim))


def broad():
    # Core normalized to mass one. Exterior neighborhoods can meet both sides.
    a, A, B = Q('.49'), Q('.5'), Q('.51')
    k = Q('.07')
    D = a*B*Q('.055')
    H = Q('.25')-D
    core = BHI-Q('.2116')*(a-alpha)**2-D**2/2-D**3/(6*A*A)
    base = Q('.25')*Q('.755')-A*D-D**2/(2*B)
    full = k/4+(A*A+B*B)/2

    def mixed(x,u,y,v):
        p = max(0,1-k-live(x,u,y,v,k))
        return (k/4+(A*A*u*u+B*B*v*v)/2)/5-a*a*A*p*p/2

    prove_cells(mixed,Q('.0039'))
    for rate,deg in [(5,510),(10,400),(20,275),(30,230),(47,200)]:
        e, d = Q(rate,1000), Q(deg,1000)
        c = 1-e
        assert (1+2*a*(1-k))*d <= 1 and 2*d*d < 1
        W = base+Q('.0039')+full*(d-Q('.20'))
        P = (H+2*d-d*d*(1+2*a*(1-k)))/2+(Q('.5')-H)/4
        R = (3*d-2*d**3)/6+Q('.25')
        assert W >= 4*core
        slope = (W-4*core)*c**3+min(0,2*P-3*W)*e
        slope += min(0,3*R-2*P)*e**2+min(0,Q(1,3)-R)*e**3
        assert slope>0
        bound = core*c**4+W*e*c**3+P*e**2*c**2+R*e**3*c+e**4/12
        assert bound < BLO-Q('.000035')
        print('e <=',e,'d/c <=',d,'upper',up(bound),
              'margin >', (BLO-bound)*10**9//1, '/ 1e9')


def full_rows():
    for i in (5,10,15,20,25):
        r = Q(i,1000)
        assert r*r*b < Q('.20')*b*b/2
        print('full mass',r,'raw per-root debit', r*r*b)
    assert Q('.0127')*Q('.01')**2*b == Q('.0000006731')


def focus():
    L,H = Q('.24007'), Q('.24013')
    var = L-4*L**2-Q('.007576368')
    assert var==Q('.0019592124')
    a = Q('.453')
    b = 1-a
    k,d = Q('.10'), Q('.16')
    assert Q('.25')-L < Q('.01')
    assert d+Q('.047')/4 < (2-Q('.047'))*L

    def focus_mixed(x,u,y,v):
        p = max(0,1-k-live(x,u,y,v,k))
        return d*(Q('.01')+(Q('.25')*u*u+b*b*v*v)/2)-a*a*p*p/4

    prove_cells(focus_mixed,Q('.005'))
    bounds = []
    for i in range(470):
        e,E = Q(i,10000), Q(i+1,10000)
        c = 1-e
        g = (1-E)*d+E/2
        assert 2*L>g
        rem = var-e/c*(2*L-g)**2
        if rem < 0:
            continue
        A = (L-E*g-(root(rem)+Q(1,S))/2)/(2*L-E*g)
        assert a<=A<=Q('.50')
        D = max(Q(0), A*(1-A)-H/(1-E)**2)
        U = BHI-Q('.2116')*(A-alpha)**2-D**2/2
        W = Q('.25')*(1-A/2)-D/2+Q('.005')
        assert min(U,W)>0
        P,R = Q('.1875')+d, Q('.25')+d/2
        bounds.append((c**4*U+E*c**3*W+E**2*c**2*P+E**3*c*R+E**4/12,i))
    worst, where = max(bounds)
    assert worst < BLO-Q('.000013')
    print('Focus caps .099, mixed .16: cells',len(bounds),'variance empty',
          470-len(bounds),'max at',where,'upper',up(worst))
    # Nonbipartite realizable example with both positive internal and external mass.
    e = Q('.01')
    c = 1-e
    a,b = c*Q('.47'), c*Q('.53')
    h = Q('.2401')
    d = c*Q('.14')
    I = e*e/4
    core = h-e*d-I
    p,n = core/a,core/b
    assert 0 < 1-core/(a*b) < Q('.099')
    assert 2*d<b and p>max(n+e/2,d+e/2)
    sigma = h-a*p*p-b*n*n-2*d*((n+e/2)**2-n**2)-e*(d+e/2)**2
    assert L<h<H and Q('.007576368')<sigma<Q('.007636368')
    assert Q('.5')<p<Q(17,32) and 2*d>b-p
    Dmax = p*(1-p)-p*n-(2*d-(b-p))*e/2
    assert 0 < Dmax < Q(1,64)
    print('nonbipartite Focus 2 example', 'sigma',sigma,'p',p,'pivot D <=',Dmax)


if __name__ == '__main__':
    bridge()
    family()
    broad()
    full_rows()
    focus()
