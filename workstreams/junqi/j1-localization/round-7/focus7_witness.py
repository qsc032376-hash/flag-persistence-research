"""H37. A contact allowance by degree distribution and binary realizations."""
from fractions import Fraction as Q
from itertools import product
from math import lcm
from focus7 import BLO
from focus6 import live, root, prove_cells, signed, up

if not __debug__:
    raise RuntimeError("enable assertions")


def mixed():
    a,k,m,n=map(Q,(".488",".12",".013",".018"))
    b=1-a
    for ceilings,rate in [
        (".185 .195 .202 .206 .208 .210",".0059"),
        (".25 .29 .315 .34 .35 .36 .365 .37 .375",".036")]:
        lo=Q(0)
        for hi in map(Q,ceilings.split()):
            assert not lo or lo>k
            def charge(x,u,y,v):
                g=max(0,1-k-live(x,u,y,v,k))
                j=root(lo**2-b*b*(1-min(x,y)**2))**3/3
                return hi*(n/4+(u*u/4+b*b*v*v)/2)-a*a*g*g/4-j
            charge.__name__=f"stop {lo} to {hi}"
            prove_cells(charge,Q(rate))
            lo=hi
    d=(7*Q(".21")+Q(".375"))/8
    cost=(7*Q(".0059")+Q(".036"))/8
    U_exact=signed((100,30,12,5,4880,5000,130,180,12,5,1,1,5))
    U=Q(".043059982076200")
    assert U_exact<=U
    e=Q(".025")
    c=1-e
    W=(1-a/2)/4-a*b*m/2+cost
    Z=Q(".5")+a*(1-k)
    assert 1>2*Z*d
    P=Q(".1875")+d-Z*d*d
    R=Q(".25")+d/2
    assert W>4*U
    slope=(W-4*U)*c**3+min(0,2*P-3*W)*e
    slope+=min(0,3*R-2*P)*e**2+min(0,Q(1,3)-R)*e**3
    upper=c**4*U+e*c**3*W+e**2*c**2*P+e**3*c*R+e**4/12
    print('mixed',d,cost,W,P,R,'slope floor',slope,'upper',up(upper),flush=True)
    assert slope>0 and upper<BLO-Q(".00002")


def witness(side,internal,case):
    name=side+internal+'L'
    p=Q('.4999') if side=='L' else Q('.5001')
    b=p+(Q('.0002') if internal=='1' else 0)
    a=1-b
    q,h,w=map(Q,('.4405','.2401','.065'))
    x,d,y,u,z=map(Q,{
        'mixed':('.019','.192','.002','.320','.018'),
        'sparse':('.0052','.113','.0348','.311','.002'),
        'correlated':('.0115','.225','.0229','.280','.002'),
        'selective':('.0115','.192','.0255','.311','.002'),
    }[case])
    e=x+y
    X=x*d+y*u
    r=((a-e)*p+X-h)/(p-q)-z
    f=h/b+z*(1-q/b)
    j=f-z*(b-q)/w
    hi=a-e-r-z
    assert hi>0 and r>0 and w>b-q>0 and b>=p
    assert Q('.10')<d<u<Q('.416')<Q('.44')<q<j<f<p
    assert hi*p+(r+z)*q+X==w*j+(b-w)*f==h
    sigma=h-(hi*p*p+(r+z)*q*q+x*d*d+y*u*u+w*j*j+(b-w)*f*f)
    assert Q('.007576368')<sigma<Q('.007636368')
    D=p*(1-p-h/b)
    I=h-p*h/b
    assert (internal=='0')==(I==0) and Q(15,32)<p<Q(17,32) and 0<D<Q(1,64)
    assert 0<=I<min(D/2,(1-p)*D,(1-p)**2/4)
    assert 2*p*h-h+sigma>Q('.000048')
    mid=(h-sigma)/(2*h)
    assert (x*d*abs(d-mid)+hi*p*abs(p-mid))/2 > Q('.000112')
    R=h-4*h*h-sigma-(Q('.432585')*(p-2*h))**2/(Q('.432584')*(1-Q('.432584')))
    assert R>Q('.001') and 1-d/p>Q('.54')
    assert (e-Q('.015'))*(Q('.44')-u)>Q('.0006')
    assert 2*e*h-X>Q('.0008') and e>Q('.020')
    proportions=(p/b,d/b,u/b,q/b,(b-q)/w)
    N=10**6*lcm(*(x.denominator for x in proportions))
    assert all((N*x).denominator==1 and 0<x<=1 for x in proportions)
    E=Q('.055')
    assert 2*j-a>E and d>E
    assert u<Q('.88')*(b-E) and u-Q('.047')>Q('.23')
    assert u<(1-Q(23,140))*(b-Q('.0073'))
    assert r>E-e and r*(1-q/b)<Q('.90')*b-q
    assert (b-Q('.0011'))>Q('.48') and (a-Q('.0011'))>Q('.48')
    assert d<Q('.66')*(b-Q('.026'))
    if case=='mixed':
        assert x>Q('.015')
        assert a-j-x*(1-d/b)-(Q('.026')-x)>Q('.03')*a
    else:
        assert u<Q('.66')*(b-Q('.026'))
    A=(a-e)/(1-e)
    mean=1-(h-X)/((a-e)*b)
    cap=1-(j-X/b)/(a-e)
    if case=='correlated':
        assert e>Q('.030') and u<Q('.60')*(b-Q('.027'))
        assert b-u>Q('.15')+Q('.1')*b
        assert N%10 == 0
        assert e/10>Q('.0034')
    elif case!='mixed':
        assert e>Q('.030') and e>Q('.026')
        assert x+y>Q('.025')
        if case=='sparse':
            assert x<Q('.01') and d/(1-x)<Q('.14')
            A=(a-x)/(1-x)
            mean=1-(h-x*d)/((a-x)*b)
            cap=1-(j-x*d/b)/(a-x)
            assert Q('.495')<A<Q('.5') and Q('.030')<mean<Q('.035')
            assert 208*(1-u/b)<80 and 208*cap<9
        else:
            assert x>Q('.01') and d<(1-Q(80,208))*(b-Q('.01'))
    else:
        assert Q('.488')<A<Q('.5') and Q('.013')<mean<Q('.018')
        assert 1-q/b<Q('.12') and cap<Q('.05')
        assert d/(1-e)<Q('.21') and u/(1-e)<Q('.375')
        assert 8*y<e<Q('.025')
    if case!='correlated':
        # No product of omission sets with both sides above 1e-8.
        assert N>=10**11 and min(p/b,d/b,u/b,q/b,1-(b-q)/w)>Q('.07')
        assert Q('.93')**1000 < Q('1e-8')
        assert (a*b-h)**2/2-Q('1e-8')/2>Q('.0000489')
    print(name,case,'tail',e,'sigma',sigma,'I',I,'N',N,'aspect',A,'mean',mean,'column cap',cap)


if __name__=='__main__':
    mixed()
    for case,side,bit in product(('mixed','sparse','selective','correlated'),('L','H'),('0','1')):
        witness(side,bit,case)
