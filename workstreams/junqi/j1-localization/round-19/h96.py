"""Exact H96 arithmetic via degree-two formal jets; no dependencies."""
from fractions import Fraction as F
from itertools import product

ZERO=(0,)*4

def add(p,q):
    r=p.copy()
    for k,v in q.items():
        r[k]=r.get(k,F(0))+v
    return r

def scale(p,c):return {k:v*c for k,v in p.items()}

def mul(p,q):
    r={}
    for i,x in p.items():
        for j,y in q.items():
            k=tuple(a+b for a,b in zip(i,j))
            if sum(k)<=2:
                r[k]=r.get(k,F(0))+x*y
    return r

def inv(p):
    c=p[ZERO]
    z=add(p,{ZERO:-c})
    z=scale(z,1/c)
    return scale(add(add({ZERO:F(1)},scale(z,-1)),mul(z,z)),1/c)

def expvar(i):
    a=[0]*4;a[i]=1
    b=[0]*4;b[i]=2
    return {ZERO:F(1),tuple(a):F(1),tuple(b):F(1,2)}

def hessian():
    a,b,x,y=[expvar(i) for i in range(4)]
    M=add(add(a,b),add(x,y))
    phi=mul(mul(mul(x,y),inv(M)),
             add(inv(add(M,scale(x,-1))),inv(add(M,scale(y,-1)))))
    H=[]
    assert phi[ZERO]==F(1,6)
    for i in range(4):
        row=[]
        for j in range(4):
            k=[0]*4;k[i]+=1;k[j]+=1
            row.append(phi[tuple(k)]*(2 if i==j else 1))
        H.append(row)
        k=[0]*4;k[i]=1
        assert phi[tuple(k)]==(F(-7,72) if i<2 else F(7,72))
    expected=[
      [F(-5,432),F(37,432),F(-1,27),F(-1,27)],
      [F(37,432),F(-5,432),F(-1,27),F(-1,27)],
      [F(-1,27),F(-1,27),F(5,432),F(1,16)],
      [F(-1,27),F(-1,27),F(1,16),F(5,432)]]
    assert H==expected
    assert all(sum(row)==0 for row in H)
    print("PASS exact formal log-rate Hessian",H)


def circ():
    bound=F(37,216)*F(2,3)-F(1,8)*F(1,7)
    assert bound>0
    n=0
    for den in range(24,401):
        for num in range(1,den//24+1):
            a=F(num,den)
            q=1-8*a
            f=(-a+4*a*a)/(F(1,4)+a)
            assert q>=F(2,3) and f>=-F(1,7)
            assert F(37,216)*q+F(1,8)*f>=bound
            # independent exact piecewise triangular integral
            iq=(2*a)-4*(2*a)**2
            iff= -a+4*a*a
            assert iq/(2*a)==q
            assert iff/(F(1,4)+a)==f
            n+=1
    print("PASS",n,"exact circle covariance arithmetic; positive lower",bound)


def phi(a,b,x,y):
    a,b,x,y=map(F,(a,b,x,y))
    M=a+b+x+y
    return x*y/M*(1/(M-x)+1/(M-y))


def bipartite():
    k=F(1,16)
    hr=-F(5,108)*k
    mixed=F(7,36)*k*2
    hw=-F(1,8)
    assert (hr,mixed,hw)==(F(-5,1728),F(7,288),F(-1,8))
    assert hr*hw-mixed*mixed<0
    r=F(7,36)
    assert hr+2*r*mixed+r*r*hw==F(19,10368)
    s=F(1,16)
    q=F(1,32)*(1-s*s)**2+F(1,32)*(1-s*s)*(
        (1+s)**2*phi(2,1,2,2)+(1-s)**2*phi(2,1,1,1))
    assert q==F(1226499,29360128)
    assert q-F(1,24)==F(9481,88080384)>0
    # independent sum over both original orientations and both event sides.
    mass={'A':F(1,2),'B':F(1,2)}
    w={'A':1+s,'B':1-s}; rate={'A':2,'B':1}
    original=[(a,b,mass[a]*mass[b]/2) for a,b in product(mass,repeat=2) if a!=b]
    event=[(a,b,mass[a]*mass[b]/2) for a,b in product(mass,repeat=2) if a==b]
    hp=sum(m*w[a]*w[b] for a,b,m in original)
    q2=hp*hp/2
    for a,b,m in original:
        for x,y,n in event:
            q2+=m*n*w[a]*w[b]*w[x]*w[y]*phi(rate[a],rate[b],rate[x],rate[y])
    assert q2==q
    print("PASS exact complete-bipartite joint order",q,"gain",q-F(1,24))


if __name__=='__main__':
    hessian()
    circ()
    bipartite()
