"""H11, integer outwards mesh and exact aspect chords for every cut size."""
from fractions import Fraction as F
from math import comb
if not __debug__:
    raise RuntimeError("enable assertions")
from math import isqrt
S=1000000
T=300
def ceil(u,v):
    return -(-u//v)
def points(i,k):
    # Each vertex stores active_lo, strong_lo, weak_hi, active_hi, strong_hi.
    x=isqrt(max(0,i-1)*S*S//T)
    ret=[(x,x,0,x,x),(S,S,0,S,S)]
    c=x*x-k*k
    if x<=k:
        ret.extend([(x,0,x,x,0),(S,0,S,S,0)])
    elif c<=2*k*(S-k):
        def extra(n,den,s):
            ret.append((k+n//den,s,k+ceil(n,den)-s,k+ceil(n,den),s))
        extra(c,2*k,k)
        if 3*c<=4*k*(S-k):
            extra(3*c,4*k,0)
            ret.append((S,0,S,S,0))
        else:
            s=3*k-ceil(4*k*k*(S-k),c)
            ret.append((S,s,S-s,S,s+1))
    else:
        s=k+isqrt(x*x-2*k*S+k*k)
        ret.append((S,s,S-s,S,s+1))
    return ret
def generate(k,d):
    V=[points(i,k) for i in range(T+1)]
    # Bilinear maxima are taken on the outer polygon vertices before minimizing.
    def live(A,B):
        val=S*(S-d)
        for r,t in ((0,0),(0,1),(1,0),(1,1)):
            lo=hi=0
            for u in A:
                for v in B:
                    w=(S-u[r])*(S-v[t])+k*((1-r)*u[2]+(1-t)*v[2])
                    lo=max(lo,w)
                    hi=max(hi,w+k*(u[r+3]+v[t+3])-d*S)
            val=min(val,lo,hi)
        return val
    return [[live(A,B) for B in V] for A in V]
def calc(table,a):
    b=100-a
    # Potential entry in units 1/(2*T*10000*S**2).
    v=[0]*(T+1)
    for i,row in enumerate(table):
        for j,l in enumerate(row):
            v[j]=max(v[j]+a*a*l if i else 0,v[j-1]+b*b*l if j else 0)
    return F(v[-1],2*T*10000*S*S)

def multiply(p,q):
    """Product in Bernstein form, for exact bounds over the entire interval."""
    n,m=len(p)-1,len(q)-1
    res=[F(0)]*(n+m+1)
    for i,x in enumerate(p):
        for j,y in enumerate(q):
            res[i+j]+=x*y*F(comb(n,i)*comb(m,j),comb(n+m,i+j))
    return res

def certify(k,d):
    table=generate(k,d)
    vals=[calc(table,i) for i in range(51)]
    c=(1-F(d,S)**2)/2
    worst=F(0)
    for j in range(50):
        a=[F(j,100),F(j+1,100)]
        z=multiply(a,[1-x for x in a])
        # Elevate the potential chord to degree two, then multiply both terms by z.
        chord=multiply(vals[j:j+2],[1,1])
        bounds=multiply(z,[c*u+v for u,v in zip(z,chord)])
        if max(bounds)>worst:
            worst=max(bounds)
            box=j
    print('cap and minimum hole fraction',F(k,S),F(d,S))
    print('maximum coefficient',worst,'interval',box,box+1,'over 100')
    print('ceiling /1e12',ceil(worst.numerator*10**12,worst.denominator))
    print('at .42',c*F('.2436')**2+F('.2436')*vals[42])
    assert worst<F('.04367')

for caps in [(180000,135000),(190000,155000)]:
    certify(*caps)
