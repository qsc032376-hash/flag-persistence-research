"""M45: eight realizable Round V complements. Rational construction and signs."""
from fractions import Fraction as Q
from itertools import product
from math import lcm
import csv, sys
from io import StringIO
from pathlib import Path

if not __debug__:
    raise RuntimeError('assertions required')
here=Path(__file__).resolve().parent
out=StringIO()
table=csv.writer(out,lineterminator='\n')
table.writerow('id,p,b,e,d,meso_R,f_hi_column,f_lo_column,h,sigma,D,I,R_lower,subset_N,original_gate_realization,round6_sample_upper,round6_all_signature,round6_global_signature'.split(','))
for side,internal,tail in product(('L','H'),('0','1'),('S','L')):
    name=side+internal+tail
    p=Q('.4999') if side=='L' else Q('.5001')
    b=p+(Q('.0002') if internal=='1' else 0)
    e,d=map(Q,('.0066','.006') if tail=='S' else ('.0073','.028'))
    q,h,z,w=map(Q,('.4405','.2401','.042','.063'))
    a=1-b
    r=((a-e)*p+e*d-h)/(p-q)-z
    f=h/b+z*(1-q/b)
    j=f-z*(b-q)/w
    hi=a-e-r-z
    assert hi>0 and Q('.064')<r<Q('.070') and w>b-q>0 and b>=p
    assert 0<d<Q('.10')<Q('.44')<q<j<f<p
    assert d>Q('.0011')
    assert hi*p+(r+z)*q+e*d==w*j+(b-w)*f==h
    sigma=h-(hi*p*p+(r+z)*q*q+e*d*d+w*j*j+(b-w)*f*f)
    assert Q('.007576368')<sigma<Q('.007636368')
    D=p*(1-p-h/b)
    I=h-p*h/b
    assert (internal=='0')==(I==0) and (tail=='S')==(e<=Q('.007'))
    assert Q(15,32)<p<Q(17,32) and 0<D<Q(1,64)
    assert 0<=I<min(D/2,(1-p)*D,(1-p)**2/4)
    assert 2*p*h-h+sigma>Q('.000048')
    assert e*d*abs(d-(h-sigma)/(2*h))/2+hi*p*abs(p-(h-sigma)/(2*h))/2 > Q('.000112')
    # Degree-sum upper on a prescribed cut.
    R=h-4*h*h-sigma-(Q('.432585')*(p-2*h))**2/(Q('.432584')*(1-Q('.432584')))
    assert R>Q('.001')
    assert 1-d/p>Q('.90') and e>Q('.006')
    assert e*(2*h-d)>Q('.0008')
    assert e<Q('.011') and (Q('.011')-e)*(q-Q('.25'))>Q('.0006')
    assert a-j-Q('.026')>Q('.03')*a
    # Any complementary orientation at cap .03 is blocked by meso rows.
    N=10**6*lcm(*(x.denominator for x in (p/b,d/b,q/b,(b-q)/w)))
    assert all((N*x).denominator==1 for x in (p/b,d/b,q/b,(b-q)/w))
    E=Q('.055')
    assert 2*j-a>E and q>E
    assert (r-E)*(b-E)*(Q('.9')-q/b)>r*b/2000
    assert (b-Q('.0011'))>Q('.48') and (a-Q('.0011'))>Q('.48')
    assert (b-Q('.0011'))*Q('.4')>d
    rowall='CLOSED-ALL' if side=='L' and tail=='S' else 'OPEN'
    rowglobal='CLOSED-GLOBAL' if tail=='S' else 'OPEN'
    table.writerow((name,p,b,e,d,r,f,j,h,sigma,D,I,R,N,'YES','.043654550558804',rowall,rowglobal))
    print(name,'sigma',sigma,'I',I,'N',N)
ids=[x['id'] for x in csv.DictReader(StringIO(out.getvalue()))]
prior=list(csv.DictReader((here.parent/'round-5'/'focus2_remaining.csv').read_text().splitlines()))
assert ids==[x['id'] for x in prior] and len(set(ids))==8
assert sys.argv[1:] in ([],['--write'])
target=here/'FOCUS2_SIGNATURES.csv'
if sys.argv[1:]:
    target.write_bytes(out.getvalue().encode())
assert target.read_bytes()==out.getvalue().encode()
