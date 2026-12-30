"""H19 / M08 / L19. Exact three-clock potential with two nested tail volumes.

Grid comparison and pooled deficits adapted from ../refinement/three_clock.py.
The certification here is standalone. See MOMENT_POTENTIAL.md for the proof.
"""
from fractions import Fraction as Q
from math import isqrt

if not __debug__:
    raise RuntimeError("enable assertions")

G=10000
S=10**7
INF=10**17


def ceil(n,d):
    assert d>0
    return -(-n//d)


def trim(i,m,N):
    if not i:
        return INF
    d=i*i-2*m*N+m*m
    if d<=0:
        return ceil(S*(2*N-i),i)
    return ceil((i-m)*S-isqrt(S*S*d),m)


def strip(i,k,l,v,r=1):
    if i>l and r*k*(i+l)<=v*(i-l):
        return 0
    if 2*r*k<=v:
        return ceil(S*max(0,v*l-i*(v-2*r*k)),v*l)
    return ceil(S*((v-r*k)**2+(r*k)**2),2*(v-r*k)*r*k) if v>r*k else INF


def debit(i,j,a,b,N):
    # lower split and plateau inversion costs on the first clock
    p=max(0,3*N//4-j-1)
    u=max(3*N//4,i)
    return S*(16*b*b*j*p*p+3*p*max(0,3*b*b*N*N-16*a*a*u*(N-u)))


def cells(i,j,n,F,k,l,a,A,d,D,T,H):
    # all coordinates lower left. k,l in units of 1/n, aspect & mean in 1/G.
    b,B=G-A,G-a
    U,V=n-i-1,n-j-1
    x,y=trim(i,l,n),trim(j,k,n)
    r,s=min((i+1)*S,l*x),min((j+1)*S,k*y)
    # T/n split in both orientations. Remaining mass in each high tail
    # can only decrease. The two stocks bound alternative rates on one path.
    x0,y0=trim(i,T,n),trim(j,T,n)
    r0,s0=min((i+1)*S,T*x0),min((j+1)*S,T*y0)
    assert x>=x0 and y>=y0
    def rates(i,k,l,v,w):
        full=strip(i,k,l,v,w)
        return min(full,ceil(S*max(0,v*T-i*(v-2*w*k)),v*T)) if v>=2*w*k else full,full
    g,h=rates(j,l,k,U,1),rates(i,k,l,V,1)
    g2,h2=rates(j,l,k,U,2),rates(i,k,l,V,2)
    # W lower, low = lower 1-kappa-P, base = upper 1-kappa-P.
    W=max(S*(n-2*k)*i,S*(n-2*l)*j,S*(n-k)*i-k*r,S*(n-l)*j-l*s)
    low=S*((G-D)*n*n-G*(n-i)*(n-j))//G
    base=ceil(S*(G-d)*n*n,G)-S*U*V
    # Jointly maximize 1-kappa-P-W over the radius coordinate used for W.
    high=base-max(S*((n-2*k)*i+min(V,n-2*k)),S*((n-2*l)*j+min(U,n-2*l)),
                  S*((n-k)*i+min(V,n-k))-k*r,S*((n-l)*j+min(U,n-l))-l*s,
                  S*(n*i+V)-k*r-ceil(D*n*n*S,G),S*(n*j+U)-l*s-ceil(D*n*n*S,G))
    P,Q0=min(k,V+1)*r,min(l,U+1)*s
    fixed=min(high,(U+1)*s+(V+1)*r+ceil(r*s,S))
    ha=min(k*(i+1),T*(i+1)+ceil(n*n*H,G))
    hb=min(l*(j+1),T*(j+1)+ceil(n*n*H,G))
    hole=max(0,n*n*d//G-ha-hb)*S
    dx,dy=debit(i,j,A,b,n),debit(j,i,B,a,n)
    X,Y,Z=[],[],[]
    xp,xm=48*A*A*(i+1),48*a*a*i
    yp,ym=48*B*B*(j+1),48*b*b*j
    span=G*F
    mul=48*n*n*a*B*d
    for t in range(F):
        M=(F-t)*D*n*n
        K=min(M,H*n*n*F)
        L=M-K
        def cost(p):
            return ceil(p[0]*L+p[1]*K,span) if p[1]<INF else INF
        ta=ceil(x*K,span) if x<INF else INF
        tb=ceil(y*K,span) if y<INF else INF
        ax,by=cost((x0,x)),cost((y0,y))
        # aa/bb bound selected labels against the opposite complement.
        # af/bf bound the same selected labels against the whole side.
        aa=min(P,ax,min(k,V+1)*r0+ta)
        bb=min(Q0,by,min(l,U+1)*s0+tb)
        af=min(k*r,ax,k*r0+ta)
        bf=min(l*s,by,l*s0+tb)
        E=min(fixed,aa+cost(g),bb+cost(h),cost(g2)+cost(h2),
              min(aa+bf,bb+af)-hole)
        assert -INF<E<INF
        X.append(((xp if E>=0 else xm)*E-dx)*span)
        Y.append(((yp if E>=0 else ym)*E-dy)*span)
        Z.append(-mul*max(W,low-E))
    return X,Y,Z


def envelope(n,F,k,l,a,A,d,D,T,H):
    assert 0<T<=min(k,l) and 0<=H<=D
    assert 4*n*n*S<INF and n%4==0 and F>0 and 0<k<n//2 and 0<l<n//2
    assert 0<a<=A<=G//2 and 0<d<=D and n*D<=G*min(k,l)
    # At a node on each transverse axis take both adjoining closed cells.
    prev=dist=None
    for i in range(n+1):
        cur=[cells(i,j,n,F,k,l,a,A,d,D,T,H) for j in range(n)] if i<n else prev
        if i==0:
            prev=cur
        new=[]
        for j in range(n+1):
            u,v=max(0,j-1),min(j,n-1)
            if i:
                x0,x1=prev[u][0],prev[v][0]
            if j:
                y0,y1=prev[u][1],cur[u][1]
            z0,z1,z2,z3=prev[u][2],prev[v][2],cur[u][2],cur[v][2]
            row=[]
            for t in range(F+1):
                lo,hi=max(0,t-1),min(t,F-1)
                inc=[]
                if i:
                    inc.append(dist[j][t]+max(x0[lo],x0[hi],x1[lo],x1[hi]))
                if j:
                    inc.append(new[j-1][t]+max(y0[lo],y0[hi],y1[lo],y1[hi]))
                if t:
                    inc.append(row[-1]+max(z0[lo],z1[lo],z2[lo],z3[lo]))
                row.append(max(inc) if inc else 0)
            new.append(row)
        dist,prev=new,cur
    return Q(dist[-1][-1],48*n**4*G**3*S*F)


def run(n,F,k,l,a,A,d,D,T,H):
    val=envelope(n,F,k,l,a,A,d,D,T,H)
    z=Q(a*(G-a),G**2)
    shift=(z if val<=0 else Q(A*(G-A),G**2))*val
    loss=Q(".2116")*max(0,Q(a,G)-Q(".432585"))**2+(z*d/G)**2/2-shift
    print("n F k l a A d D T H",n,F,k,l,a,A,d,D,T,H,"potential",val,
          "loss floor in trillionths",loss*10**12//1,flush=True)
    return loss


def product(q):
    return q*(1-q)


def focus():
    lower,upper=Q(".24007"),Q(".24013")
    defect=Q(".007636368")
    X=Q(15,32)
    assert Q(".4687")<=X<Q(".474")<Q(".482")<Q(1,2)
    assert product(Q(".482")) > upper+defect/Q(".8")
    assert 1-upper/product(X) >= Q(".0357")
    assert 1-lower/product(Q(".474")) <= Q(".0372")
    assert 1-upper/product(Q(".474")) >= Q(".0368")
    assert defect/(Q(".8")*product(Q(".474"))) <= Q(".0384")
    worst=min(run(120,42,24,24,4687,4740,357,372,8,372),
              run(120,32,24,24,4740,4820,368,384,8,384))
    assert worst>Q(".000017")
    # Real witness using a fraction r of each side.
    a,h,m=Q(".469"),Q(".2401"),Q(".149")
    b,z=1-a,product(a)
    D=z-h
    kappa=D/z
    r=kappa/m
    sig=D*(1-m)
    assert X<a<Q(".5") and Q(".10")<m<Q(".20")
    assert 0<m<r<1 and 0<D<Q(1,64) and lower<h<upper
    assert Q(".007576368")<sig<defect and 2*b*h-h+sig>Q(".000048")
    assert b*(1-m)<a and a*(1-r)<Q(".432584")
    # Upper on integral of f over any prescribed small side.
    top=b*a*(1-r)+a*(Q(".432585")-a*(1-r))
    assert h-sig-4*h*h-max(0,top-2*Q(".432584")*h)**2/product(Q(".432584"))>Q(".0001")
    print("PASS Focus2 20% and witness a kappa sigma",a,kappa,sig)


def row66():
    win=run(100,28,22,22,4670,4750,300,324,7,30)
    relaxed=run(100,28,22,22,4670,4750,300,324,7,324)
    assert win>Q(".000020") and relaxed<Q("-.0004")
    eps=Q(".003")*Q(".467")*(Q(".07")-Q(".0324"))**2/(Q(".07")-Q(".003"))
    assert eps>Q(".0000295")
    # Actual witness with a high-omission block on the smaller side.
    a,kappa=Q(".469"),Q(".031")
    b,z=1-a,product(a)
    p,i,r,m=Q(".01"),Q(".011"),Q(".22"),Q(".22")
    c=1-p-i
    low=(kappa-i*m)/c
    assert 0<low<Q(".07") and 0<i*m<Q(".003") and c*low+i<Q(".07")
    assert m==r and c>0
    A2,B2=i*m*m+c*low**2,r*(c*low+i)**2+(1-r)*(c*low)**2
    h,D=z*(1-kappa),z*kappa
    sig=D-z*(b*A2+a*B2)
    assert Q(7,16)<a<Q(1,2)<b<Q(9,16)
    assert Q(7,32)<h<Q(1,4) and Q(1,10**3704)<sig<Q(1,128) and 0<D<Q(1,32)
    print("PASS row66 and witness a h D sigma",a,h,D,sig)
    # A different realizable configuration outside the two new gates.
    a,kappa,m=Q(".45"),Q(".027"),Q(".14")
    z=product(a)
    assert Q(7,16)<a<Q(".467") and m*m<kappa<m
    assert Q(7,32)<z*(1-kappa)<Q(1,4) and 0<z*kappa<Q(1,32)
    assert Q(1,10**3704)<z*kappa*(1-m)<Q(1,128)
    print("OPEN outside both new tests a h sigma",a,z*(1-kappa),z*kappa*(1-m))


def controls():
    # The two archive switches in e6-final/labelled/README.md and two
    # cross-hole failures invisible to aggregated activity clocks.
    def transition(first,second):
        a,b,A,B,R=first
        c,d,C,D,T=second
        return (a<=c and b<=d and A<=C and B<=D and
                (a!=c or A==C) and (b!=d or B==D) and T<=R)

    p,x,y=Q(".5125"),Q(".1435"),Q(".492")
    assert p*p==x*x+y*y
    empty=frozenset()
    assert not transition((0,p*p,empty,empty,empty),(x*x,y*y,empty,empty,empty))
    U,V,Z=map(frozenset,[range(4),range(43,47),range(47,51)])
    assert not transition((0,6,empty,V,empty),(6,6,U,Z,empty))
    assert transition((0,6,empty,V,empty),(6,6,U,V,empty))
    print("REJECT decreasing B clock and idle B support switch")
    # Strictly falling moments on both sides, yet a new hole.
    H={(i,i) for i in range(4)}
    R={(0,0),(4,4)}
    assert len(H)>len(R) and not transition((0,0,U,V,H),(0,0,U,V,R))
    # Idle fill clock and identical row and column degrees.
    R={(i,(i+1)%4) for i in range(4)}
    assert len(H)==len(R) and not transition((6,6,U,V,H),(6,6,U,V,R))
    print("REJECT hole creation with falling moments and idle degree-preserving swap")
    # Test actual outward rounding in both signs and a negative edge slope.
    for n in (1,-1):
        assert (ceil(n,3)-1)*3<n<=ceil(n,3)*3
    slopes=(-2,-5,-7,-3)
    assert all(max(slopes)>=v for v in slopes)
    assert any(max(slopes)-1<v for v in slopes)
    assert trim(7,12,100)*7>=193*S>(trim(7,12,100)-1)*7
    assert 193*S%7
    print("REJECT inward trim rounding and downward unit mutation of negative edge")
    # Signed control near the leading tail, and exact cap at zero radii.
    X,Y,Z=cells(99,0,100,28,22,22,4670,4750,300,324,7,30)
    assert min(X)<0 and max(Z)<0 and trim(0,22,100)==INF
    print("PASS signed cell and unavailable zero trim")


if __name__=="__main__":
    controls()
    focus()
    row66()
