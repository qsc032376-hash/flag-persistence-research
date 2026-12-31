"""H24 / M23. Integer supersolution with an active-column independence cap.
The signed cells and incident-face recurrence extend Round IV five_class_certificate.
"""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from fractions import Fraction as Q
import sys

if not __debug__:
    raise RuntimeError("enable assertions")

parent = Path(__file__).resolve().parent.parent / "round-4"
sys.path.insert(0, str(parent))
from five_class_certificate import G, S, INF, ceil, trim, strip, debit, data, bill, extra
from light_checks.profile import jets, bl


def cells(i,j,n,F,k,l,a,A,d,D,ka,lb,ea,eb,tau):
    # all coordinates lower left. k,l in units of 1/n, aspect & mean in 1/G.
    b,B=G-A,G-a
    U,V=n-i-1,n-j-1
    x,y=trim(i,l,n),trim(j,k,n)
    r,s=min((i+1)*S,l*x),min((j+1)*S,k*y)
    rr,ra=data(i,k,l,ka,lb,min(ea,tau),eb,n)
    ss,rb=data(j,l,k,lb,ka,eb,ea,n)
    f=min(x+y,y+strip(i,k,l,V),x+strip(j,l,k,U),
          strip(i,k,l,V,2)+strip(j,l,k,U,2))
    g,h=strip(j,l,k,U),strip(i,k,l,V)
    W=max(S*(n-2*k)*i,S*(n-2*l)*j,S*(n-k)*i-k*r,S*(n-l)*j-l*s)
    # A second incidence lower using selected endpoints and their layered live bound.
    W=max(0,W,S*n*i-ceil(S*n*n*D,G)-ra(n),S*n*j-ceil(S*n*n*D,G)-rb(n))
    low=S*((G-D)*n*n-G*(n-i)*(n-j))//G
    base=ceil(S*(G-d)*n*n,G)-S*U*V
    # Jointly maximize 1-kappa-P-W over the radius coordinate used for W.
    high=base-max(S*((n-2*k)*i+min(V,n-2*k)),S*((n-2*l)*j+min(U,n-2*l)),
                  S*((n-k)*i+min(V,n-k))-k*r,S*((n-l)*j+min(U,n-l))-l*s,
                  S*(n*i+V)-k*r-ceil(D*n*n*S,G),S*(n*j+U)-l*s-ceil(D*n*n*S,G))
    high=min(high,base+ceil(S*n*n*D,G)-max(S*(n*i+V)-ra(n),S*(n*j+U)-rb(n)))
    P,Q0=min(k,V+1)*r,min(l,U+1)*s
    fixed=min(high, P+l*s+S*max(0,l-U)*(V+1),Q0+k*r+S*max(0,k-V)*(U+1),
              (U+1)*s+(V+1)*r+ceil(r*s,S))
    fixed=min(fixed,ra(V+1)+rb(n),rb(U+1)+ra(n))
    P=min(P,ra(V+1))
    Q0=min(Q0,rb(U+1))
    fixed=min(fixed,P+bill(ss,j,n,U,1),Q0+bill(rr,i,n,V,1),bill(ss,j,n,U,2)+bill(rr,i,n,V,2))
    # A-selected on inactive B. Active B live into ordinary A or exceptional A
    if j>ka:
        rem=(U-ea)*(j-ka)-l*(j+ka)
        if rem>0:
            fixed=min(fixed,P+ceil(S*ea*ea*(j+1)*(j-ka),2*rem))
            if j>k and rem*(j-k)>=ea*2*k*(j-ka):
                fixed=min(fixed,P)
    dx,dy=debit(i,j,A,b,n),debit(j,i,B,a,n)
    # Lower right sums on the tail beyond the flat priority.
    dx+=extra(i,j,A,b,n)
    dy+=extra(j,i,B,a,n)
    X,Y,Z=[],[],[]
    xp,xm=48*A*A*(i+1),48*a*a*i
    yp,ym=48*B*B*(j+1),48*b*b*j
    span=G*F*F
    mul=48*n*n*a*B*d
    for t in range(F):
        M=(F-t)**2*D*n*n
        E=fixed
        if f<INF:
            E=min(E,(f*M+span-1)//span)
        if g<INF:
            E=min(E,P+(g*M+span-1)//span)
        if h<INF:
            E=min(E,Q0+(h*M+span-1)//span)
        X.append(((xp if E>=0 else xm)*E-dx)*span)
        Y.append(((yp if E>=0 else ym)*E-dy)*span)
        Z.append(-mul*(2*(F-t)-1)*max(W,low-E))
    return X,Y,Z


def envelope(n,F,k,l,a,A,d,D,ka,lb,ea,eb,tau):
    assert 0<ka<=k and 0<lb<=l and 0<ea<n and 0<eb<n
    assert 0<tau<=l and 4*n*n*S<INF and n%4==0 and F>0 and 0<k<n and 0<l<n//2
    assert 0<a<=A<=G//2 and 0<d<=D and n*D<=G*min(k,l)
    # At a node on each transverse axis take both adjoining closed cells.
    prev=dist=None
    for i in range(n+1):
        cur=[cells(i,j,n,F,k,l,a,A,d,D,ka,lb,ea,eb,tau) for j in range(n)] if i<n else prev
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
    extra.cache_clear()
    data.cache_clear()
    return Q(dist[-1][-1],48*n**4*G**3*S*F*F)

# Whole side units for a and kappa.  k,l,k0,l0,e_A,e_B,tau use 1/n.
INPUTS = {
    'X': (200,48,116,8,4700,4700,361,362,5,8,6,1,8),
    'Y': (300,72,189,12,4687,4750,357,378,8,12,10,1,6),
    'Z': (300,72,210,12,4687,4750,357,378,8,12,10,1,6),
}
CEILING = dict(X=Q('.043649245'),Y=Q('.043662600'),Z=Q('.043719357'))


def verify(name):
    params=INPUTS[name]
    a,A,d,D=(Q(q,G) for q in params[4:8])
    val=envelope(*params)
    z,Z=a*(1-a),A*(1-A)
    holes=z*d
    if name=='X':
        assert a==A==Q('.47') and holes<Q('.009')<z*D
        holes=Q('.009')
    fx=jets(a)[0].hi
    upper=Q(-(-fx*10**20//1),10**20)
    bound=upper-holes**2/2+max(z*val,Z*val)
    assert bound<CEILING[name]<bl
    return (name,*params,'F upper',upper,'potential',val,'score ceiling x 1e20',
            -(-bound*10**20//1),'gap floor x 1e20',int((bl-bound)*10**20))


def check_profile(name,amin,amax,bmin,bmax,Dmin,Dmax,low,ordinary,col,t,incidence):
    n,_,k,l,i,j,d,D,ka,lb,ea,eb,tau=INPUTS[name]
    assert Q(i,G)<=amin/(amin+bmax)<=amax/(amax+bmin)<=Q(j,G)
    assert Q(d,G)<=Dmin/(amax*bmax)<=Dmax/(amin*bmin)<=Q(D,G)
    assert n*low<=k*bmin and n*ordinary<=ka*bmin and n*t<=ea*amin
    assert n*col<=lb*amin and lb==l and n*incidence<=tau*amin


def inputs():
    a,b,h,r,t,d=map(Q,['.47','.53','.2401','.01','.0127','.225'])
    D=a*b-h
    u=(h-r*b-t*d)/(a-r-t)
    v=h/b
    assert h-r*b*b-t*d*d-(a-r-t)*u*u-b*v*v==Q(3606766607,474138000000)
    assert D==Q('.009') and 0<d<v<u<b
    check_profile('X',a,a,b,b,D,D,b-d,b-u,a-v,t,a-v)
    # The entire Y family and its cut ball, intersection with triangle-free laws.
    t0,t1,d0,d1,r1=map(Q,['.011','.015','.20','.25','.025'])
    D0,D1=a*b-Q('.24013'),a*b-Q('.24007')
    loss=D1-t0*(b-d1)
    assert D0>t1*(b-d0) and loss<(a-r1-t1)*b
    eps,zeta,w=Q('2.01e-9'),Q('.00002'),Q('.000101')
    assert eps<zeta*w and Q('2e-9')<eps
    check_profile('Y',a-w,a,b-2*w,b,D0-eps-w*(b-d0)-2*w*D1/b,D1+eps,
                  b-d0+zeta,loss/(a-r1-t1)+zeta,D1/b+zeta,t1,t1*(1-d0/b)+zeta)
    U=CEILING['Y']
    c=1-3*w
    ball=c**4*U+(1-c**4)/12+eps/2
    assert ball<Q('.043711')<bl
    print('X sigma and Y ball checked, ball ceiling x 1e12',-(-ball*10**12//1))
    # Attain the tested maximum omission with a nonzero exceptional class.
    for k in map(Q,['.55','.60','.65','.70']):
        x=Q('.0127')
        o=(D-x*b*k)/(a-r-x)
        assert 0<o<b*k
        check_profile('Z',a,a,b,b,D,D,b*k,o,D/b,x,x*k)
        print('Z realized relative omission',k,'ordinary',o/b)


if __name__=='__main__':
    inputs()
    with ProcessPoolExecutor(3) as pool:
        for line in pool.map(verify,INPUTS):
            print(*line,flush=True)
