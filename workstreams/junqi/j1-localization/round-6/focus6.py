"""R6 H32, M43--47. One exact replay, no optimizer or numerical library."""
from pathlib import Path
from math import ceil
from fractions import Fraction as Q
import sys

if not __debug__:
    raise RuntimeError('enable assertions')
sys.path.insert(0, str(Path(__file__).resolve().parent.parent/'round-5'))
from extreme5 import envelope, jets, bl, G
from attachment5 import prove_cells, live, root, BLO, BHI, up

assert G == 10**4 and bl >= BLO
L,H = Q('.24007'), Q('.24013')
s0,s1 = Q('.007576368'), Q('.007636368')
vmin,vmax = H-4*H*H-s1,L-4*L*L-s0
T = Q('.44')


def scaled(q, places=10**15):
    return ceil(q*places)


def signed(args):
    a,A,d,D = (Q(i,G) for i in args[4:8])
    z,Z = a*(1-a), A*(1-A)
    assert Q('.432585') < a <= A <= Q('.50')
    val = envelope(*args)
    upper = jets(a)[0].hi-(z*d)**2/2+max(z*val,Z*val)
    print('signed',*args,'potential',val,'ceiling x 1e15',scaled(upper),flush=True)
    return upper


def stress():
    a,b,h,r,t,w,m,n = map(Q, ('.47','.53','.2401','.01','.013','.045','.244','.106'))
    D = a*b-h
    u,v = a-r-t,b-w
    assert 0 < t*m < t*v and 0 < w*n < w*u and 0 < D-t*m-w*n < u*v
    sig = D-t*m*m-w*n*n-(D-t*m)**2/u-(D-w*n)**2/v
    assert sig == Q(329855057,43359000000) and s0 < sig < s1
    assert Q('.4699')<a<Q('.4701') and Q('.0361')<D/(a*b)<Q('.0362')
    # Interval family, 0.47 and 0.53 fixed. Every parameter may move.
    eps = Q('.00005')
    k = (m+eps)/b
    l = (n+eps)/a
    k0 = (D-(t-eps)*(m-eps))/((u-2*eps)*b)
    l0 = (D-(w-eps)*(n-eps))/((v-eps)*a)
    assert D>(t+eps)*(m+eps)+(w+eps)*(n+eps)
    assert m+eps<v-eps and n+eps<u-2*eps and D<(u-2*eps)*(v-eps)
    vals = (k,l,k0,l0,(t+eps)/a,(w+eps)/b,(t+eps)*(m+eps)/((v-eps)*a))
    assert all(160*x<=y for x,y in zip(vals,(74,37,4,3,5,14,3)))
    print('bilateral sigma',sig,'interval caps',*vals)
    upper = signed((160,40,74,37,4699,4701,361,362,4,3,5,14,3))
    assert upper < Q('.043724') < BLO


def small_tail():
    E = Q('.007')
    c = 1-E
    assert (T-E)/c > Q('.4')
    # S1...S5 after the inherited density interval.
    bands = [(4520,4547,24150,160,48),
             (4547,4590,24210,144,44),
             (4590,4653,24270,148,48),
             (4653,4769,24340,140,48),
             (4769,5000,24360,120,36)]
    assert all(x[1]==y[0] for x,y in zip(bands,bands[1:]))
    lo = Q('.24093')
    U = BHI-Q('.000016')
    assert H/c**2 < Q(bands[-1][2],10**5)
    assert bands[-1][1]==5000 and H+Q('.0008')==lo
    for l,r,limit,N,F in bands:
        a,A,hi = Q(l,G),Q(r,G),Q(limit,10**5)
        excess = c*c*(lo-H)-E*E/4
        assert excess>0 and (1-a)*c*c*lo-a*H>0
        proof = excess**2/E+4*((1-a)*c*c*lo-a*H)**2
        assert proof>vmax
        k = ceil(N*(1-(T-E)/c/(1-a)))
        j = ceil(N*(1-(T-E)/c/A))
        d = int(G*(1-hi/(a*(1-a))))
        D = ceil(G*(1-Q('.24093')/(A*(1-A))))
        assert 0 < d <= D
        assert signed((N,F,k,j,l,r,d,D,k,j,1,1,j)) < U
        lo = hi
    u = Q('1.1')
    assert u>(1+(u-1)*E)**4
    gap = ((u-(1+(u-1)*E)**4)*BLO-(u-1)*c**4*U)/u
    print('all S global gap',gap)
    assert gap > Q('.00000013')


def multiroot():
    a = Q('.48')
    b = 1-a
    k = Q('.17')
    # d/c in successive closed intervals. Mixed roots use the first one.
    bins = list(map(Q,('0','.17','.28','.32','.36','.39','.42','.445')))
    rate = Q('.13')
    for l,r in zip(bins,bins[1:]):
        def slope(x,u,y,v):
            extra = root(l*l-b*b*(1-min(x,y)**2))**3/3
            g = max(0,1-k-live(x,u,y,v,k))
            return Q('.008')+(Q('.25')*u*u+b*b*v*v)/2-(a*a/4*g*g+extra)/r
        slope.__name__='mixed slope '+str(l)+' '+str(r)
        prove_cells(slope,rate)
    # Input band (MR) and Popoviciu application
    E = Q('.0073')
    c = 1-E
    p = Q('.501')
    delta = (vmin-(p-2*L)*(2*H-T))/p
    assert delta > Q('.002')
    assert (L-T*E+delta)/(p*c)>a and T>L+delta
    assert T < L*(2-E) and T/c < bins[-1]
    assert Q('.0235') < 1-H/(a*b*c*c)
    assert 1-4*(L+delta) < Q('.0318')
    assert Q('.0318')/4<Q('.008')
    assert (T-E)/c > max((1-Q(23,140))*b,(1-Q(19,140))/2)
    maxmean = Q('.167')
    assert (T*E-delta)/(E*c) < maxmean
    U = signed((140,42,23,19,4800,5000,235,318,23,19,1,1,19))
    T0 = Q('.25')*(1-a/2)-a*b*Q('.0235')/2
    W = T0+rate*maxmean
    P = Q('.1875')+maxmean
    R = Q('.25')+maxmean/2
    assert W>4*U
    slope_floor = (W-4*U)*c**3+min(0,2*P-3*W)*E
    slope_floor += min(0,3*R-2*P)*E**2+min(0,Q(1,3)-R)*E**3
    assert slope_floor>0
    upper = c**4*U+E*c**3*W+E**2*c**2*P+E**3*c*R+E**4/12
    assert upper < BLO-Q('.00007')
    print('mixed upper',up(upper),'variance deficit',delta)


if __name__ == '__main__':
    stress()
    small_tail()
    multiroot()
