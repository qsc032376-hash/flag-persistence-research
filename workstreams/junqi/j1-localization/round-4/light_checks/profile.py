"""Rational audit of the entire class of biregular realizations. Run from round-4."""
from fractions import Fraction as Q
from pathlib import Path
import json
import runpy

if not __debug__:
    raise RuntimeError("enable assertions")

curvature = Path(__file__).resolve().parents[3]/'effective-local-radius'
cert = json.loads((curvature/'curvature_certificate.json').read_text())
amin,amax = map(Q,cert['alpha_star'])
bl,bh = map(Q,cert['B_star'])
jets = runpy.run_path(str(curvature/'verify_curvature.py'))['split_jets']


def bracket(name,lo,hi=None):
    hi=lo if hi is None else hi
    assert lo<=hi
    base=10**16
    print(name,"in units of 1e-16",lo*base//1,-(-hi*base//1))


def price(u,v,a,b,H,D):
    c=a+b
    Z=a*b*(b+a/2)+(u+v)*(c*c/2-H)
    W=a*b*c+(b*b-a*a)*(v-u)/2-(u**3+v**3)/3+c*D
    return min(W,Z)


def main():
    r,X,U,Y,V=map(Q,('.01','.022','.438','.022','.508'))
    a,b=r+X+U,Y+V
    assert (a,b)==(Q('.47'),Q('.53'))
    m,j,t=map(Q,('.00374','.00374','.00152'))
    D=m+j+t
    assert D==Q('.009')
    for mass,cap in [(m,X*V),(j,U*Y),(t,U*V)]:
        assert 0<mass<cap
        print("L22 band density",mass/cap)
    d=[b,b-m/X,b-(j+t)/U,a-j/Y,a-(m+t)/V]
    assert d[1]==Q('.36') and d[3]==Q('.30')
    assert d[0]>d[2]>d[4]>d[1]>d[3]
    groups=list(zip([r,X,U,Y,V],d))
    h=a*b-D
    sigma=h-sum(p*f*f for p,f in groups)
    assert sum(p*f for p,f in groups)==2*h and h==Q('.2401')
    assert sigma==Q(423356591,55626000000)
    print("L21 h sigma degrees",h,sigma,*d)
    assert r<amin<=amax<r+U
    cross=lambda p:r*b+(p-r)*d[2]
    g0,g1=amin*(1-amin),amax*(1-amax)
    s0,s1=g0+h-2*cross(amax),g1+h-2*cross(amin)
    bracket("L23 s",s0,s1)
    var=h-4*h*h-sigma
    delta=2*b*h-h+sigma
    af=sum(p*f*abs(f-(h-sigma)/(2*h)) for p,f in groups)/2
    assert var>0 and delta>Q('.000048') and af>Q('.000112')
    lo=var-max(0,(1-4*amin)*h+g1-s0)**2/(4*g0)
    hi=var-max(0,(1-4*amax)*h+g0-s1)**2/(4*g1)
    assert lo>Q('.00000002')
    for name,value in [('V',var),('Delta',delta),('Af',af)]:
        bracket('L24 '+name,value)
    bracket("L24 R",lo,hi)
    u,v=r+U,V
    c,e=u+v,X+Y
    H=u*v-t
    assert (u,v,c,e,H)==tuple(map(Q,('.448','.508','.956','.044','.226064')))
    assert Q('.42')<u/c<Q('.5') and max(t/(U*v),t/(V*u))<Q('.1')
    print("L25 core",u,v,H,t,c**4,"max relative omissions",t/(U*v),t/(V*u))
    fc=jets(u/c)[0]
    penalty=t**2/2+t**3/(6*u*u)
    assert c**4*((t/c**2)**2/2+(t/c**2)**3/(6*(u/c)**2))==penalty
    upper=c**4*fc.hi-penalty
    lower=c**4*fc.lo-penalty
    bracket('L25 U_C',lower/c**4,upper/c**4)
    bracket('L25 c^4 U_C',lower,upper)
    bracket('L25 external allowance',bl-upper,bh-lower)
    simple=X*price(0,d[1]-Y,u,v,H,t)+Y*price(d[3]-X,0,u,v,H,t)+(1-c**4)/12-e*c**3/3
    assert simple>bh-lower
    bracket('H16 external upper',simple)
    caps=(m/(X*b),j/(Y*a),(t+j)/(U*b),(t+m)/(V*a),X/a,Y/b)
    assert (m+j)/D==Q(187,225)
    assert all(x<Q(y,200) for x,y in zip(caps,(65,73,5,5,10,9)))
    assert Q('.0361')<D/(a*b)<Q('.0362')
    rows=runpy.run_path(str(Path(__file__).resolve().parents[1]/'five_class_certificate.py'))['TABLE']
    for name,(params,upper,limit) in rows.items():
        n,F,k,l,a0,a1,d0,d1,*tail=params
        assert a0<=10000*a<=a1 and d0<=10000*D/(a*b)<=d1
        assert all(n*x<=y for x,y in zip(caps,(k,l,*tail)))
        fx=jets(Q(a0,10000))[0]
        assert upper==-(-fx.hi*10**20//1)
        print("L25",name,"F left ceiling x 1e20",upper)
    print("L26 concentration and six profile bounds",(m+j)/D,*caps)


if __name__=='__main__':
    main()
