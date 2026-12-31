"""Four further realizations with e=.021, tested against mixed-population B."""
from fractions import Fraction as Q
from itertools import product
from math import lcm

if not __debug__:
    raise RuntimeError('enable assertions')

for side,internal in product(('L','H'),('0','1')):
    name=side+internal+'L'
    p=Q('.4999') if side=='L' else Q('.5001')
    b=p+(Q('.0002') if internal=='1' else 0)
    e,d,q,h,z,w=map(Q,('.021','.202','.4405','.2401','.018','.065'))
    a=1-b
    c=1-e
    r=((a-e)*p+e*d-h)/(p-q)-z
    f=h/b+z*(1-q/b)
    j=f-z*(b-q)/w
    hi=a-e-r-z
    assert hi>0 and r>Q('.040') and w>b-q>0 and b>=p
    assert Q('.10')<d<Q('.44')<q<j<f<p
    assert hi*p+(r+z)*q+e*d==w*j+(b-w)*f==h
    sigma=h-(hi*p*p+(r+z)*q*q+e*d*d+w*j*j+(b-w)*f*f)
    assert Q('.007576368')<sigma<Q('.007636368')
    D=p*(1-p-h/b)
    I=h-p*h/b
    assert (internal=='0')==(I==0) and Q(15,32)<p<Q(17,32) and 0<D<Q(1,64)
    assert 0<=I<min(D/2,(1-p)*D,(1-p)**2/4)
    assert 2*p*h-h+sigma>Q('.000048')
    assert e*d*abs(d-(h-sigma)/(2*h))/2+hi*p*abs(p-(h-sigma)/(2*h))/2 > Q('.000112')
    R=h-4*h*h-sigma-(Q('.432585')*(p-2*h))**2/(Q('.432584')*(1-Q('.432584')))
    assert R>Q('.001')
    assert 1-d/p>Q('.59') and (e-Q('.015'))*(Q('.44')-d)>Q('.001')
    N=10**6*lcm(*(x.denominator for x in (p/b,d/b,q/b,(b-q)/w)))
    assert all((N*x).denominator==1 for x in (p/b,d/b,q/b,(b-q)/w))
    E=Q('.055')
    assert 2*j-a>E and d>E
    assert d < Q('.66')*(b-E)
    assert (r-(E-e))*(b-E)*(Q('.9')-q/b)>r*b/2000
    assert a-j-e*(1-d/b)-(Q('.026')-e)>Q('.03')*a
    assert (b-Q('.0011'))>Q('.48') and (a-Q('.0011'))>Q('.48')
    A=(a-e)/c
    mean=1-(h-e*d)/((a-e)*b)
    assert Q('.488')<A<Q('.5') and Q('.013')<mean<Q('.018')
    assert 1-q/b<Q('.12') and 1-(j-d*e/b)/(a-e)<Q('.05')
    assert d/c<Q('.23') and Q('.020')<e<Q('.025')
    print(name,'sigma',sigma,'I',I,'N',N,'aspect',A,'mean',mean)
