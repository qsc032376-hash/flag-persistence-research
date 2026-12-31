"""H21. One continuous upper for every order, using the opposite tail and own tail.
Standalone integer certificate. See BILATERAL_CONCENTRATION.md and SEVEN_REGION_CLOCKS.md.
The elementary strip prices and pooling debit are from Round III, H19.
"""
from functools import lru_cache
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


def sret(i,d,n):
    # i = lower endpoint, d absolute relative internal cap n*d
    if i*i <= 2*n*d-d*d:
        return min(S*(i+1),S*(i+1)-S*max(0,i*i-n*d)//(n-d))
    return S*(i-d)-isqrt(S*S*(i*i-2*n*d+d*d))


@lru_cache(None)
def data(i,k,l,smallA,smallB,EA,EB,n):
    pts=sorted(set([min(l,t) for t in [smallB,EA,l]]))
    ret=[]
    last=0
    for d in pts:
        h=min(k,EB if last>=smallB else k,smallA if last>=EA else k)
        ret.append((d,h,sret(i,d,n)))
        last=d
    def cost(v):
        return sum(min(h,v)*(r-(ret[j-1][2] if j else 0)) for j,(d,h,r) in enumerate(ret))
    return ret,cost


def bill(ret,i,w,v,den):
    # w full allowed mass restricted strips, v/den price
    # layers: delta h min(gamma*t,t+r)
    price=0
    cost=0
    for j,(d,h,r) in enumerate(ret):
        delta=min(w,h)-(min(w,ret[j+1][1]) if j+1<len(ret) else 0)
        price+=delta*den
        cost+=delta*r
    if price>v:return INF
    extra=v-price
    for j,(d,h,r) in enumerate(ret):
        delta=min(w,h)-(min(w,ret[j+1][1]) if j+1<len(ret) else 0)
        if i>d and extra*(i-d)>=den*delta*2*d:
            cost-=delta*r
            extra-=ceil(den*delta*2*d,i-d)
    return cost



@lru_cache(None)
def extra(i,j,a,b,n):
    u=max(i,3*n//4)
    return 48*S*sum(max(0,b*b*z*(n-z)-a*a*u*(n-u)) for z in range(max(3*n//4,j+1)+1,n))
def cells(i,j,n,F,k,l,a,A,d,D,ka,lb,ea,eb):
    # all coordinates lower left. k,l in units of 1/n, aspect & mean in 1/G.
    b,B=G-A,G-a
    U,V=n-i-1,n-j-1
    x,y=trim(i,l,n),trim(j,k,n)
    r,s=min((i+1)*S,l*x),min((j+1)*S,k*y)
    rr,ra=data(i,k,l,ka,lb,ea,eb,n)
    ss,rb=data(j,l,k,lb,ka,eb,ea,n)
    f=min(x+y,y+strip(i,k,l,V),x+strip(j,l,k,U),
          strip(i,k,l,V,2)+strip(j,l,k,U,2))
    g,h=strip(j,l,k,U),strip(i,k,l,V)
    W=max(S*(n-2*k)*i,S*(n-2*l)*j,S*(n-k)*i-k*r,S*(n-l)*j-l*s)
    # A second incidence lower using selected endpoints and their layered live bound.
    W=max(W,S*n*i-ceil(S*n*n*D,G)-ra(n),S*n*j-ceil(S*n*n*D,G)-rb(n))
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


def envelope(n,F,k,l,a,A,d,D,ka,lb,ea,eb):
    assert 0<ka<=k and 0<lb<=l and 0<ea<n and 0<eb<n
    assert 4*n*n*S<INF and n%4==0 and F>0 and 0<k<n//2 and 0<l<n//2
    assert 0<a<=A<=G//2 and 0<d<=D and n*D<=G*min(k,l)
    # At a node on each transverse axis take both adjoining closed cells.
    prev=dist=None
    for i in range(n+1):
        cur=[cells(i,j,n,F,k,l,a,A,d,D,ka,lb,ea,eb) for j in range(n)] if i<n else prev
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


# Upper endpoints for F(a_minus) in units 1e-20, checked independently
# by light_checks/profile.py using the rational biclique series.
TABLE = {
    'N': ((200,48,65,73,4699,4701,361,362,5,5,10,9),4341556307612112142,4368969057237550360),
    'B': ((384,84,124,140,4687,4750,357,378,9,9,19,17),4343475018797318054,4369432627308862264),
    'T': ((384,84,124,140,4700,4700,361,362,9,9,19,17),4341393863532474599,4362466731252869314),
}


def verify(name):
    params,upper,limit=TABLE[name]
    a,A,d,D=(Q(q,G) for q in params[4:8])
    val=envelope(*params)
    z,Z=a*(1-a),A*(1-A)
    holes=z*d
    if name=='T':
        assert a==A==Q('.47') and holes<Q('.009')<z*D
        holes=Q('.009')
    bound=Q(upper,10**20)-holes**2/2+max(z*val,Z*val)
    assert -(-bound*10**20//1)==limit
    gap=Q('.04372729422144104836')-Q(limit,10**20)
    assert gap>Q('.000032')
    return (name,*params,'potential',val,'ceiling x 1e20',limit,
            'gap floor x 1e20',int(gap*10**20))


if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(3) as pool:
        for line in pool.map(verify,TABLE):
            print(*line,flush=True)
