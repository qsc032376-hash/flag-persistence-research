"""M04/M05 and H18 substitutions. Rational bounds only."""
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("enable assertions")


def anchor():
    m, H = Q(10,29), Q('.240069')
    k, R, lo, eta = 1-2*m, Q('.953'), Q('.933'), Q('.265')
    d = lambda r: m/2+k*r*r/4-H
    assert max(m/2,1-4*m+5*m*m)<H
    assert d(lo)<0<d(R)<Q('.00281')<(lo*k/2)**2
    assert d(R)<min(R/2-Q('.4234'),Q('.5296')-R/2)**2
    U=Q('.5296')-m*lo
    assert U>0 and U+Q('.00281')/U+R-lo<eta
    assert R-Q('.4234')<2*eta and R-lo<eta
    stop=R*R/4+eta*(1-R)+(1-R)**2/4
    assert lo>Q('.5')+eta and stop<H
    assert m*lo>eta>Q('.278')*(R+Q(1,10**6))
    print('M05 retained',R,'d endpoints',d(lo),d(R),'stopping upper',stop)
    # M04 exact equality in a finite peeling: first remove an isolated vertex.
    # K(2,3) with a missing pair, 6 vertices, cap .35.
    assert Q('.35')/6+Q(5,6)**2/4-Q(5,36)==Q(1,36)+Q(1,12)**2+Q('.35')/6
    print('M04 slack and dense extension PASS')


def tails():
    b, D, c = Q('.58'), Q('.02'), Q('.996')
    e=10*D**2
    assert 1-e==c and Q('.424')-e>=Q('.42')
    assert Q('.098')/(1-e/Q('.424'))<Q('.10')
    assert Q('.19246')**2>Q(1,27)
    s=1-10*b*D
    assert s==Q('.884') and s**3*Q(2,3)>Q('.46')
    fee=(Q('.19246')-Q('.0427')*sum(c**i for i in range(4))+b*27/1024
         +e*(D+b*b/2+Q(1,2)))
    spoke=Q('.5')-Q('.42')*b+D
    assert fee<Q('.041') and spoke<Q('.277')
    assert Q('.5')-Q('.041')*10-Q('.277')/5>Q('.03')
    assert Q('9.8')+Q('.14')<10
    assert b*(Q('.02')*Q('9.8')+Q('.14'))+Q('.004')<Q('.20')
    print('H18 mass and spoke fees',fee,spoke,'cubic lower',s**3*Q(2,3))
    a,x=Q('.45'),Q('.0002')
    z=a*(1-a)
    D=(x+(a-x)*Q('.02'))*(1-a)
    mu=D/z
    lower=x*((1-a)*(1-mu))**2
    assert Q('.005')<D<Q('.0051') and x<10*D**2
    assert lower>Q('2.5')*a*a*(Q('.0996')-mu)**2*D**2
    assert (x+(a-x)*Q('.02'))/a<Q('.098')
    print('H18 binary example D',D,'centered lower',lower,'PASS')


if __name__=='__main__':
    anchor()
    tails()
