"""Exact arithmetic controls for H91."""
from fractions import Fraction as F
from itertools import product, permutations


def phi(A,B,X,Y):
    A,B,X,Y=map(F,(A,B,X,Y))
    M=A+B+X+Y
    return X*Y/M*(1/(M-X)+1/(M-Y))


def race():
    cases=0
    for rates in product((1,2,3,5), repeat=4):
        total=protected=F(0)
        for p in permutations(range(4)):
            left=F(sum(rates))
            prob=F(1)
            for i in p:
                prob*=F(rates[i])/left
                left-=rates[i]
            total+=prob
            if set(p[:2])=={2,3}:
                protected+=prob
        assert total==1 and protected==phi(*rates)
        cases+=24
    assert phi(1,1,1,1)==F(1,6)
    d_event=F(1,12)*(1-F(1,4))+F(1,12)*(1-F(1,4)-F(1,3))
    d_orig=-F(1,6)*(F(1,4)+F(1,3))
    assert d_event==F(7,72) and d_orig==-d_event
    print("PASS",cases,"exact exponential race permutations and derivative")


def tie():
    a=F(1,4);p=F(1,2)
    mass=[a*p,a*(1-p),a,a*p,a*(1-p),a]
    group=['K','K','I','J','J','L']
    selected=[True,False,False,True,False,False]
    W=lambda i,j: set((group[i],group[j])) in ({'I','J'},{'K','L'})
    aff=lambda i,j: W(i,j) and (selected[i] or selected[j])
    def high(i,j):
        g=set((group[i],group[j]))
        return not W(i,j) and g not in ({'K','I'},{'J','L'}) and (
            g != {'K','J'} or selected[i] or selected[j])
    def pairs(mask):
        return [(i,j,mass[i]*mass[j]/2) for i in range(6) for j in range(6)
                if mask(i,j)]
    Q,Fh=pairs(aff),pairs(high)
    q,fh=sum(x for _,_,x in Q),sum(x for _,_,x in Fh)
    assert (q,fh)==(F(1,16),F(15,64))
    dq=[sum(mass[j] for j in range(6) if aff(i,j)) for i in range(6)]
    df=[sum(mass[j] for j in range(6) if high(i,j)) for i in range(6)]
    Z=[q*y-fh*x for x,y in zip(dq,df)]
    assert sum(x*y for x,y in zip(mass,Z))==0
    assert Z[1]==Z[4]>0
    def run(lam):
        orig=[F(0)]*6;event=[F(0)]*6;subtotal=F(0)
        for i,j,x in Q:
            for k,l,y in Fh:
                score=x*y*phi(lam[i],lam[j],lam[k],lam[l])
                subtotal+=score
                orig[i]+=score;orig[j]+=score
                event[k]+=score;event[l]+=score
        assert sum(orig)==sum(event)==2*subtotal
        assert sum(orig)+sum(event)==4*subtotal
        return subtotal,[ (x+y)/m for x,y,m in zip(orig,event,mass)]
    uniform,_=run([1]*6)
    better,root=run([1,2,1,1,2,1])
    stronger,_=run([1,4,1,1,4,1])
    assert (uniform,better,stronger)==(F(5,2048),F(11,3840),F(117,35840))
    assert better-uniform==F(13,30720)
    assert sum(x*y for x,y in zip(mass,root))==4*better
    L,d,u=F(1,512),F(1,512),F(1,256)
    assert L+d-u-better==-better
    print("PASS continuous tie lower",uniform,better,stronger)
    print("exact projected root density",root)


def circle():
    cases=0
    for n in range(3,151):
        for m in range(1,n):
            c=F(m,n)
            if not F(1,3)<=c<F(1,2):
                continue
            h=F(1,2)-c; alpha=h/4; beta=F(1,4)
            q=2*alpha; v=alpha+beta
            old=alpha**2
            new=q*v/6
            assert alpha<h/2 and beta>2*alpha
            assert new-old==alpha*(beta-2*alpha)/3>0
            if c==F(1,3):
                assert new-old==F(1,432)
            cases+=1
    print("PASS",cases,"exact rank-changing circle arithmetic controls")


if __name__=='__main__':
    race()
    tie()
    circle()
