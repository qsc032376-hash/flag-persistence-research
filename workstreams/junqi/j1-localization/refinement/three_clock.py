"""Exact trilinear comparison for two internal radii and cumulative fills."""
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
        return S
    return ceil(S*(v+r*k),v-r*k) if v>r*k else INF


def debit(i,j,a,b,N):
    # lower split and plateau inversion costs on the first clock
    p=max(0,3*N//4-j-1)
    u=max(3*N//4,i)
    return S*(16*b*b*j*p*p+3*p*max(0,3*b*b*N*N-16*a*a*u*(N-u)))


def cells(i,j,n,F,k,l,a,A,d,D):
    # all coordinates lower left. k,l in units of 1/n, aspect & mean in 1/G.
    b,B=G-A,G-a
    U,V=n-i-1,n-j-1
    x,y=trim(i,l,n),trim(j,k,n)
    r,s=min((i+1)*S,l*x),min((j+1)*S,k*y)
    f=min(x+y,y+strip(i,k,l,V),x+strip(j,l,k,U),
          strip(i,k,l,V,2)+strip(j,l,k,U,2))
    g,h=strip(j,l,k,U),strip(i,k,l,V)
    W=max(S*(n-2*k)*i,S*(n-2*l)*j,S*(n-k)*i-k*r,S*(n-l)*j-l*s)
    low=S*((G-D)*n*n-G*(n-i)*(n-j))//G
    base=ceil(S*(G-d)*n*n,G)-S*U*V
    # Jointly maximize 1-kappa-P-W over the radius coordinate used for W.
    high=base-max(S*((n-2*k)*i+min(V,n-2*k)),S*((n-2*l)*j+min(U,n-2*l)),
                  S*((n-k)*i+min(V,n-k))-k*r,S*((n-l)*j+min(U,n-l))-l*s,
                  S*(n*i+V)-k*r-ceil(D*n*n*S,G),S*(n*j+U)-l*s-ceil(D*n*n*S,G))
    P,Q0=min(k,V+1)*r,min(l,U+1)*s
    fixed=min(high, P+l*s+S*max(0,l-U)*(V+1),Q0+k*r+S*max(0,k-V)*(U+1),
              (U+1)*s+(V+1)*r+ceil(r*s,S))
    dx,dy=debit(i,j,A,b,n),debit(j,i,B,a,n)
    X,Y,Z=[],[],[]
    xp,xm=48*A*A*(i+1),48*a*a*i
    yp,ym=48*B*B*(j+1),48*b*b*j
    span=G*F
    mul=48*n*n*a*B*d
    for t in range(F):
        M=(F-t)*D*n*n
        E=fixed
        if f<INF:
            E=min(E,(f*M+span-1)//span)
        if g<INF:
            E=min(E,P+(g*M+span-1)//span)
        if h<INF:
            E=min(E,Q0+(h*M+span-1)//span)
        X.append(((xp if E>=0 else xm)*E-dx)*span)
        Y.append(((yp if E>=0 else ym)*E-dy)*span)
        Z.append(-mul*max(W,low-E))
    return X,Y,Z


def envelope(n,F,k,l,a,A,d,D):
    assert n*S<INF and n%4==0 and F>0 and 0<k<n//2 and 0<l<n//2
    assert 0<a<=A<=G//2 and 0<d<=D and n*D<=G*min(k,l)
    # At a node on each transverse axis take both adjoining closed cells.
    prev=dist=None
    for i in range(n+1):
        cur=[cells(i,j,n,F,k,l,a,A,d,D) for j in range(n)] if i<n else prev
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


def run(n,F,k,l,a,A,d,D):
    val=envelope(n,F,k,l,a,A,d,D)
    z=Q(a*(G-a),G**2)
    shift=(z if val<=0 else Q(A*(G-A),G**2))*val
    loss=Q(".2116")*max(0,Q(a,G)-Q(".432585"))**2+(z*d/G)**2/2-shift
    print("n F k l a A d D",n,F,k,l,a,A,d,D,"potential",val,
          "loss floor in trillionths",loss*10**12//1,flush=True)
    return loss


if __name__=="__main__":
    worst=min(run(200,88,41,11,4559,4582,d,d+11) for d in (314,325))
    assert worst>Q(".000057")
    assert Q(".04372729422144104837")-worst<Q(".04368")
    print("PASS retained upper .04368, 7040000 continuous cells")
