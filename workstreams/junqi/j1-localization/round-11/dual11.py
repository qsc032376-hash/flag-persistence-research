"""H54. Slot identities are finite regression tests. The odd example uses exact fractions."""
from fractions import Fraction as F
from itertools import product, accumulate

if not __debug__:
    raise RuntimeError("enable assertions")


def projection():
    u,x,b,z,y=map(F,[".405",".025",".57",".0001",".375"])
    v,a,c=u-y,u+x,b-z
    I=x*y
    p=(v+x)*z
    H=u*c+p
    h=H+I
    S=F(".5")-h
    d=3*c/4
    f=p+u*d
    # Integrate by regions. Maximum of two uniform coordinates via larger coordinate.
    LA=u*u*f/2+(c-d)*u**3/3
    LB=p*d*d/2+u*d**3/3+H*(c*c-d*d)/2
    LF=x*(p*d+u*d*d/2+H*(c-d))
    rho=y/b
    eps=F(".0002")
    assert h==F(".24019") and 0<rho<1 and x+u+b==1
    assert x*c+y*z==a*b-H and H==f+(c-d)*u
    assert u*u/2+x*v+x*x/2==a*a/2-I
    assert 0<z<v<y<u and S>0
    print("pentagon h H I rho",h,H,I,rho)
    print("three floor integrals",LA,LB,LF)
    for t in (F(0),F("-0.4")):
        # Prefix and suffix by number of A labels
        coef=[F(0)]*5
        coef[2]=H*H/2
        coef[3]=H*I
        coef[4]=I*I/2
        for k,size in enumerate((b*b/2,a*b-H,a*a/2-I)):
            coef[1+k]+=size*H
        T=sum((1+t*(k-2))*m for k,m in enumerate(coef))+I*(S-H)
        lower=(1+t)*LA+(1-t)*LB+(1-rho)*LF
        extra=(1-t)*H*(c*z+z*z/2)+(1-rho)*H*y*z+(1+t)*p*(v*x+x*x/2)
        err=(1+abs(t))*S*eps
        if t:
            U=(T-lower+err)/(1+t*(4*a-2))
            assert U<F(".04215")<F(".04372729422144104836")
            print("stationary upper incl rank error",U,"error in numerator",err)
        else:
            assert T==H*(1-H)/2+I*(F(".5")-2*H)-I*I/2
            B=T-lower-extra-err
            assert B>F(".04412")>F(".04372729422144104837")
            print("H51 (6) RHS lower incl rank error",B,"error",err)


def clones(arcs,weights):
    # Unit matching on integer capacity clones. No price enumeration here.
    nbr={}
    for i,r,j,s in arcs:
        for k in range(weights[i][r]):
            nbr.setdefault((i,r,k),[]).extend((j,s,l) for l in range(weights[j][s]))
    taken={}

    def aug(x,seen):
        for y in nbr[x]:
            if y in seen:
                continue
            seen.add(y)
            if y not in taken or aug(taken[y],seen):
                taken[y]=x
                return True
        return False

    return sum(aug(x,set()) for x in nbr)


def test():
    # Four event fibers, ranks in units (s-1,s), two fibers of each parity.
    runs=old=slack=guards=incompatible=0
    for index,R in enumerate(product(range(3),repeat=4)):
        floors=(index%2,0,(index//2)%2,(index//7)%3)
        req=[(i,j,R[2*i+j-2]) for i in (0,1) for j in (2,3)]
        arcs=[(i,r,j,s) for i,j,b in req for r in range(floors[i]+1,b+1)
              for s in range(floors[j]+1,b+1)]
        choices=list(product(*(range(l,3) for l in floors)))
        prices=[p for p in choices if all(max(p[i],p[j])>=b for i,j,b in req)]
        guards+=len(choices)-len(prices)
        for seed in range(7):
            runs+=1
            P=[list(accumulate([0]+[((seed+i*3+index+v*(i+1))%7)-3
                                       for v in range(2)])) for i in range(4)]
            L=[[min(row[j:]) for j in range(3)] for row in P]
            w=[[0,col[1]-col[0],col[2]-col[1]] for col in L]
            def cost(T,p):
                return sum(T[i][p[i]] for i in range(4))
            opt=min(cost(P,p) for p in prices)
            assert opt==cost(L,floors)+clones(arcs,w)
            for p in prices:
                old+=1
                slack+=cost(P,p)>cost(L,p)
                best=0
                for x in product(*(range(l,q+1) for l,q in zip(floors,p))):
                    # Unpaid requests measured directly on the conflict cells.
                    y=list(p)
                    clash=False
                    for i,r,j,s in arcs:
                        if x[i]<r<=p[i]:
                            if x[j]<s<=p[j]:
                                clash=True
                            if s>p[j]:
                                y[j]=max(y[j],s)
                        if x[j]<s<=p[j] and r>p[i]:
                            y[i]=max(y[i],r)
                    if clash:
                        incompatible+=1
                        continue
                    assert all(m==q or n==q for m,n,q in zip(x,y,p))
                    new=tuple(m+n-q for m,n,q in zip(x,y,p))
                    assert new in prices
                    gain=cost(L,p)*2-cost(L,x)-cost(L,y)
                    best=max(best,gain)
                assert cost(P,p)-opt==cost(P,p)-cost(L,p)+best
    assert min(runs,guards,old,slack,incompatible)>0
    print("signed instances",runs,"noncovers",guards,"old trials",old,
          "positive envelope slack",slack,"clashes",incompatible)
    # Both old slots paid. A separate-direction sum overstates the actual saving.
    assert 2-min(i+j for i,j in product(range(2),repeat=2) if max(i,j)==1)==1<2
    print("PASS signed dual, joint switch and incompatible-direction control")


if __name__=="__main__":
    projection()
    test()
