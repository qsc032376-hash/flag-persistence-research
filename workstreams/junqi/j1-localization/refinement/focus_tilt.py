"""Focus small edit-residual strip. Exact extraction independent of score lemma."""
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("assertions required")

AL=Q('.43258404247009')
AU=Q('.43258404247010')
H0=Q('.24007')
H1=Q('.24013')
S0=Q('.007576368')
S1=Q('.007636368')
BL=Q('.04372729422144104836')
LAMLO=Q('.08667')
LAMHI=Q('.08935')
# R limit, upper sqrt R, one-sided cutoff, aspect range, caps, hole range,
# hypothesized core upper, final upper.
CASE=('2e-8','.000142','.0085','.4559','.4582','.205','.055','.0314','.0336','.04368','.043724')


def exclude_row3():
    R=Q('1e-5')
    l=Q('.0864')
    v0=H1-4*H1**2-S1
    v1=H0-4*H0**2-S0
    assert 0<R<v0 and l*l*AU*(1-AU)<v0-R
    assert LAMHI**2*AL*(1-AL)>v1
    p=Q('.5291')
    c=Q('.036')
    assert (1-AL)/2<p<2*H0+l*(1-AU)
    assert 2*H1+LAMHI*(1-AL)<Q('.531') and Q(17,32)<1-AU
    assert p-p*p/(1-AL)<c
    T=Q('.0006')
    assert R*c<=T*T and R<l*l*c
    bound=Q('.531')*(1-4*H0-l*(1-2*AU))+R/(2*l)+T
    assert bound<Q(1,64)
    print('row 3 impossible at residual <=',R,'by pivot D <=',bound)


def extraction(R,T,tau,xmin,xmax,kmax,lmax,mmin,mmax,core,out):
    v0=H1-4*H1**2-S1
    v1=H0-4*H0**2-S0
    z0=AL*(1-AL)
    z1=AU*(1-AU)
    assert 0<R<v0 and R<=T*T
    assert LAMLO**2*z1<v0-R and LAMHI**2*z0>v1
    d0=2*H0-LAMHI*AU
    d1=2*H1-LAMLO*AL
    hi=2*H0+LAMLO*(1-AU)
    top=2*H1+LAMHI*(1-AL)
    assert d0>Q('.44148') and d1<Q('.44277') and hi>Q('.5293') and top<Q('.531')
    e=R/tau**2
    nu=e*top
    assert e<AL and d0-tau-e>Q('.4') and hi-tau-e>Q('.5')
    assert LAMLO*AL>2*nu+T
    y0=(H1-nu-T/2)/d1
    y1=(H0+T/2)/d0
    x0=1-y1/(1-e)
    x1=1-y0
    assert 0<xmin<x0<x1<xmax<Q('.5')
    k=1-(d0-tau-e)/y1
    assert d0>H0 and d1<2*(H0-nu-T/2)
    l=1-d1**2/(d1-H0+nu+T/2)+(tau+e)/x0
    assert k<kmax and l<lmax
    lower=1-H1/((1-e)**2*x0*(1-x0))
    upper=1-(H0-nu)/(x1*(1-x1))
    assert mmin<lower<upper<mmax
    assert core<Q(1,12) and (1-e)**4*core+(1-(1-e)**4)/12<out<BL
    up=lambda x:-(-x*10**9//1)
    down=lambda x:x*10**9//1
    print('R',R,'e',e,'interval bounds in billionths')
    print('aspect',down(x0),up(x1),'caps',up(k),up(l),'holes',down(lower),up(upper))
    print('conditional if core <=',core,'then upper',out)

def witnesses():
    H=Q('.2401')
    lam=Q('.088')
    d=2*H-lam*AU
    u=d+lam
    y=H/d
    g=Q('.0000000000001')
    x=1-AU-y-5*g
    for row,p,j in [(1,Q('.535'),Q('.00000001')),(2,u,Q(0))]:
        col=(j*p+(AU-j)*u+x*d)/y
        assert x>0 and 0<2*g<d<u<=p<y and 0<col<u
        law=[(j,p),(AU-j,u),(x,d),(y,col),(5*g,2*g)]
        h=sum(a*f for a,f in law)/2
        m2=sum(a*f*f for a,f in law)
        sigma=h-m2
        V=m2-4*h*h
        assert H0<h<H1 and S0<sigma<S1
        assert u>2*h and AL>j
        R=V-2*lam*((u-2*h)*AL+j*(p-u))+lam**2*AU*(1-AU)
        assert 0<R<Q('1e-12')
        D=p*(1-p)-p*col
        assert Q(18-row,32)<p<Q(19-row,32)
        assert 0<D<Q(1,64)
        print("row",row,"R upper",R,"D",D)


if __name__=='__main__':
    exclude_row3()
    extraction(*map(Q,CASE))
    witnesses()
