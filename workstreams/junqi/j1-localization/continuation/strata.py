"""H6 fixed rational subdivision. Reuse the certified clock and root primitives."""
from fractions import Fraction as F
from pathlib import Path
from importlib.util import spec_from_file_location, module_from_spec

if not __debug__:
    raise RuntimeError('enable assertions')
spec=spec_from_file_location('prices',Path(__file__).resolve().parents[1]/'residual/heavy/verify.py')
old=module_from_spec(spec)
spec.loader.exec_module(old)
g=old.g
AL,AU=old.LO,old.HI
lam=F(11,50)
h0=F('.1997')
assert 3*lam/16 < F(1,16)
assert F('.043725083654649687')+F('.000035')/16 < F('.04372729422144104836')
assert 4*(F(1,12)-F('.04372729')) < F('.15843')
assert F('.23489')-F('.345')*(F('.5')-AU) <= F('.21166')

def slab(i,K,emax):
    lo,hi=F(i,500),F(i+1,500)
    d=lam*hi*hi
    assert 64*d<1
    E=(1-old.sqrt_down(1-64*d))/16
    p=F('.5')-old.sqrt_up(F('.25')-h0+E)
    for _ in range(8):
        assert 0<p<F('.5')
        p=F('.5')-old.sqrt_up(F('.25')-h0+max(0,(E-d)/(2*p)-E))
    if i>=72:
        assert 0<p<F('.5') and g(max(F('.5')-AL,AU-p))+E<lo
        return
    assert p>F('.262')
    A=1-K-2*E/K
    assert A>F('.5')
    for _ in range(6):
        A=1-K-2*d/(A*K)
        assert A>F('.5')
    Z=d/A
    e=Z/K
    assert e<emax and Z/(1-e)**2 < old.DM
    return lo,hi,A,e,Z

def test(j,price,lo,hi,A,e,Z):
    l,u=F(j,200),F(j+1,200)
    t=min_t=max(0,AL-u,l-AU)
    T=max(AU-l,u-AL)
    if lo>g(T)+(1-l)*e or hi+(1-l)*e<g(t):
        return
    slope=F('.23367') if u<=AL else F('.23489')-F('.345')*T
    r=max(F('.23489'),slope/(1-min_t)**2)
    prices=[((price+2*hi*r)/A,'core')]
    for w in range(int(200*old.KO),100):
        m,n=F(w,200),F(w+1,200)
        charge=min(x*(1-x-2*e) for x in (m,n))
        assert charge>0
        for beta in (0,1):
            if t<e:
                L=1-l
            elif u<=AL:
                L=n+((1-2*t)*u if beta==0 else -(1-2*T)*(1-u))
            else:
                assert l>=AU
                L=n+((1-2*t)*(1-l) if beta==1 else -(1-2*T)*l)
            fee=old.grade(l,u,e,Z,n,beta)+2*r*max(hi*L,lo*(1-e)**4*L)+4*hi**2*r
            prices.append((fee/charge,f'root:{beta}:{w}'))
    top,tag=max(prices)
    return r-lam*top,tag

def run(start,end,K,k,M,E,N):
    old.KO,old.KC,old.DM,old.N=K,k,M,N
    assert K*200==int(K*200) and K/(1-E)<k<=F('.107')
    assert F('.262')-E>2*K and (F('.262')-E)/(1-E)>F('.21')
    prices=old.chronological_prices()
    cells=[]
    for i in range(start,end):
        box=slab(i,K,E)
        if box:
            for j,cost in prices.items():
                result=test(j,cost,*box)
                if result:
                    v,tag=result
                    cells.append((v,i,j,tag))
    v,i,j,tag=min(cells)
    print('range indices',start,end,'cells',len(cells),'minimum floor 1e-8',old.floor(v*10**8),'at',i,j,tag)
    assert v>F('.0027')
run(0,40,F('.09'),F('.093'),F('.002'),F('.023'),400)
run(40,125,F('.1'),F('.107'),F('.007'),F('.06'),200)

x,e=F('.39'),F('.00143')
y=1-x-e
h=x*y+e*e/5
sigma=x*y*e+e*e/5-4*e**3/25
def s0(a):
    return x*y+a*(1-a)-2*(1-a)*x
assert x+e<AL
l,u=s0(AL)-e*e/5,s0(AU)+e*e/5
print('pentagon example h sigma s lower upper',h,sigma,l,u)
assert h>h0 and 0<l<u and u*u/5<sigma<lam*l*l
