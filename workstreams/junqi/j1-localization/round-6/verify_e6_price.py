"""H33 independent finite arithmetic for the outer surplus price. No search."""
from fractions import Fraction as Q
from math import isqrt, comb, lcm


if not __debug__:
    raise RuntimeError('requires assertions')

# h is original mass. H=sqrt(L) is a rank coordinate.
lam=Q(11,20)
eta=1-lam
S=10**13
GRID=S//200
INPUT=[(3956, 2550), (4817, 2450), (5384, 2324), (5806, 2227), (6142, 2147), (6421, 2079), (6657, 2019), (6863, 1965), (7043, 1916), (7201, 1872), (7346, 1830), (7473, 1792), (7589, 1756), (7698, 1721), (7794, 1689), (7884, 1658), (7965, 1629), (8040, 1601), (8109, 1574), (8170, 1549), (8230, 1524), (8284, 1500), (8334, 1477), (8383, 1454), (8426, 1432), (8465, 1411), (8499, 1391), (8533, 1371), (8566, 1351), (8595, 1332), (8622, 1313), (8645, 1295), (8667, 1277), (8686, 1260), (8703, 1243), (8720, 1226), (8732, 1210), (8744, 1194), (8755, 1178), (8897, 1127), (9058, 1071), (9211, 1018), (9361, 966), (9506, 916), (9645, 868), (9781, 821)]
# First virtual interval used only in endpoint checks. For H<.005 pay zero.
DATA=[(0,2550)]+INPUT[:45]

def mul(f,g):
    z={}
    for (i,j),x in f.items():
        for (u,v),y in g.items():
            k=i+u,j+v
            z[k]=z.get(k,0)+x*y
    return z

def add(*terms):
    d={}
    for f in terms:
        for k,w in f.items():d[k]=d.get(k,0)+w
    return d

def scale(p,r):
    return {k:r*v for k,v in p.items()}

def bernstein(f):
    assert max(i for i,j in f)<=4 and max(j for i,j in f)<=4
    g={(i,j):Q(w,comb(4,i)*comb(4,j)) for (i,j),w in f.items()}
    c=lcm(*(x.denominator for x in g.values()))
    return [[sum(int(v*c)*comb(r,i)*comb(s,j) for (i,j),v in g.items())
                 for s in range(5)] for r in range(5)]

def split(rows):
    def bisect(v):
        L,R=[],[]
        for i in range(4,-1,-1):
            L.append(v[0]<<i)
            R.append(v[-1]<<i)
            v=[u+w for u,w in zip(v,v[1:])]
        return L,R[::-1]
    return list(zip(*(bisect(row) for row in rows)))

def transpose(x):return list(zip(*x))

def prove(r,g,n=0):
    if max(map(max,r))<=0 or min(map(min,g))>=0:return 1
    assert n<32,n
    a,b=split(r)
    c,d=split(g)
    return prove(transpose(a),transpose(c),n+1)+prove(transpose(b),transpose(d),n+1)

def knot(h,b,p):
    assert 0<h<=Q(225,1000) and 0<b and p>0
    assert h*p<1 and 4*lam*(1-h*p)>=(b+2*h*lam)**2
    # j, u, in [0,1]^2
    m={(0,0):1,(1,0):-1}
    R=add(scale(m,b),{(1,0):-lam*h},scale(mul(m,m),2*h),
          mul(m,{(1,1):p,(1,2):-eta/h}))
    P=add(scale(mul(mul(m,m),mul(m,{(0,0):1,(1,1):-1})),4*(1-h*p)),scale(mul(R,R),-1))
    return prove(bernstein(R),bernstein(P))

def check():
    # half-case derivative, v >= v0, H <=.225
    assert 1-2*Q('.225')*Q('.671')-eta/(2*lam)>0
    assert Q('.67082039')**2<eta<Q('.67082040')**2
    h0=b0=0
    p0=Q(DATA[0][1],1000)
    n=0
    for k,(bi,pi) in enumerate(DATA[1:],1):
        h,b,p=Q(k,200),Q(bi,10000),Q(pi,1000)
        assert p<=p0 and b>=b0
        n+=knot(h,b,p)
        # On [h0,h], P=A+C/H is convex and below its chord.
        for j in range(8):
            floors=[]
            for t in [Q(j,8),Q(j+1,8)]:
                x=(1-t)*h0+t*h
                P=((1-t)*h0*p0+t*h*p)/x if x else p0
                v=(1-t)*b0+t*b
                y=2*lam*(1-2*x*Q('.67082040'))
                floor=Q(isqrt((y*S*S)//1),S)+Q('.67082039')-lam*x-v-P/2
                floors.append(floor)
            assert min(floors)>=0,(k,j,floors)
            if k>1:assert 2-2*h>=b+p0/2
        h0,b0,p0=h,b,p
    print('Bernstein leaves',n,'knots',len(DATA)-1,'half strips',8*(len(DATA)-1))


D=10**6
B=Q('.04372729422144104836')

def early(n,lo,hi):
    m=(225**2*n*D)//(10**6*hi)
    points=[x*GRID for x in range(len(DATA))]
    slopes=[DATA[i][1]*x//1000 for i,x in enumerate(points)]
    assert all(slopes[i]*1000==DATA[i][1]*x for i,x in enumerate(points))
    h0,h1=[0]*(m+1),[0]*(m+1)
    for i in range(1,m+1):
        a=isqrt(i*lo*S*S//(n*D))
        b=isqrt(i*hi*S*S//(n*D))+1
        if a<GRID:continue
        left,r=divmod(a,GRID)
        right=min(b//GRID,len(DATA)-2)
        b=min(b,points[-1]) # exact top allowed
        v=b-points[right]
        h0[i]=a*((GRID-r)*DATA[left][0]+r*DATA[left+1][0])//(GRID*10000)
        h1[i]=((GRID-v)*slopes[right]+v*slopes[right+1])*S*S//(GRID*b*b)
    return m,h0,h1

def bounds(n,lo,hi,sigma=0):
    # R4 Levels supports on remaining rows. References are rounded inwards only
    # in their selection. Enclose the exact zero-column ratios below.
    assert 200100<=lo<hi<=250000
    m,offset,price=early(n,lo,hi)
    floors=[0]*n
    if sigma:
        variance=lo*D-4*lo**2-sigma*D
        assert variance>=0
        delta=isqrt(variance*S*S)+1
        floors=[max(0,S*i//(2*n)+(-delta)//(4*lo)) for i in range(n)]
    a=[0]+[S*42//100]*(n-1)
    nu=n*D
    for _ in range(8):
        A=Bsum=0
        z=[0]*(m+1)
        for i in range(1,n):
            A+=a[i]
            Bsum+=S*S//a[i]
            if i>m:
                x=(lo+hi)//2
                y=nu*S-x*Bsum
                z.append(max(floors[i],min(S//2,isqrt(A*x*S*S//y))) if y>0 else S//2)
        assert z==sorted(z) and z[m+1]>0
        K=R=0
        for j in range(n-1,0,-1):
            if j<=m:
                R+=price[j]
            else:
                K+=S-z[j]
                R+=S*S//z[j]
            a[j]=isqrt(K*S*S//(R+n-j))
            assert (a[j]+2)**2*R>=K*S*S
    assert 7*min(a[1:])>=2*S
    sums=[0,0]
    A=Bsum=0
    for i in range(1,n):
        A+=a[i]
        Bsum+=S*S//(a[i]+2)
        if i<=m:
            for k,h in enumerate((lo,hi)):
                sums[k]+=nu*offset[i]+h*price[i]*A//S
            continue
        Z=z[i]
        intercept=2*A*S//Z+Bsum-2*i*S
        neg=(A+2*i)*S*S//(Z*Z)+1+Bsum
        for k,h in enumerate((lo,hi)):
            grad=S*nu-h*neg
            lower=max(min(grad*floors[i]//S,grad//2),grad*Z//S-(4*grad**2*Z//(S*S*i*h)+1))
            sums[k]+=h*intercept+lower
    x,y=[Q(v,n*S*nu) for v in sums]
    l,r=Q(lo,D),Q(hi,D)
    slope=(y-x)/(r-l);coef=1-x+l*slope
    def val(t):return t*(coef-(1+slope)*t)/2
    candidates=[l,r]
    if slope> -1:candidates.append(max(l,min(r,coef/(2+2*slope))))
    top=-(-max(val(t) for t in candidates)*10**18//1)
    print('density' if not sigma else 'defect'+str(sigma),lo,hi,n,m,min(a[1:]),*sums,top,flush=True)
    return Q(top,10**18)

CAP=Q('.043724629')
def main():
    check()
    # Negative control, proposed intercept far beyond the half price.
    try:
        knot(Q('.2'),Q(2),Q(1))
    except AssertionError:
        print('bad terminal intercept rejected')
    else:
        raise AssertionError('negative control')
    edges=(200100,201500,202400,202900,203125)
    top=max(bounds(30000,a,b) for a,b in zip(edges,edges[1:]))
    assert edges[-1]*64==13*D and top<=CAP<B
    print('closed density range',edges[0],edges[-1], 'ceiling',top,'floor gap', B-top)



def ceiling():
    edges=[203125]+list(range(205000,250001,2500))
    vals=[bounds(12000,a,b) for a,b in zip(edges,edges[1:])]
    print('cover through .25',max(vals))
    return vals
if __name__=='__main__':
    main()
    assert max(ceiling())==Q('.044831038869781378')

def defect_test():
    edges=[203125,203600,204000,204400,204800,205000]
    end=Q(edges[-1],D)
    assert end-4*end**2<Q('.037')
    top=max(bounds(10000,a,b,37000) for a,b in zip(edges,edges[1:]))
    assert top<Q('.043716')
    print('defect at least .037 after h=13/64, ceiling',top)

if __name__=='__main__':defect_test()
