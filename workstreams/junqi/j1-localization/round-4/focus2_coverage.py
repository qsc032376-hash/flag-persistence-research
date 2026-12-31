"""H22 closed profile boxes, any reattachment at small mass, and exact surviving data."""
import csv
from fractions import Fraction as Q
from pathlib import Path
from five_class_certificate import TABLE, envelope

if not __debug__:
    raise RuntimeError('enable assertions')

root=Path(__file__).resolve().parent
B=Q('.04372729422144104836')
a,b=Q('.47'),Q('.53')
h=Q('.2401')
L,H,lo,hi=map(Q,('.24007','.24013','.007576368','.007636368'))


def bound(name):
    return Q(TABLE[name][-1],10**20)


def ball():
    delta,margin,w=map(Q,('.000000021','.00025','.0001'))
    assert Q('.00000002')<delta and delta/margin<w
    n,_,k,l,u,v,d,D,t,s,e,f=TABLE['B'][0]
    A,Bb=a-w,b-w
    assert Q(u,10000)<A/(A+b) and a/(a+Bb)<Q(v,10000)
    assert Q(d,10000)<(Q('.009')-delta-w*(a+b))/(a*b)
    assert (Q('.009')+delta)/(A*Bb)<Q(D,10000)
    assert (Q('.17')+margin)/Bb<Q(k,n) and (Q('.17')+margin)/A<Q(l,n)
    assert (Q('.00526')/Q('.438')+margin)/Bb<Q(t,n)
    assert (Q('.00526')/Q('.508')+margin)/A<Q(s,n)
    assert Q('.022')/A<Q(e,n) and Q('.022')/Bb<Q(f,n)
    for e,ceiling in [('.0002','.04372603'),('.0001','.04371018')]:
        c=1-Q(e)
        assert bound('N')<bound('B')<Q(1,12)
        assert c**4*bound('B')+(1-c**4)/12<Q(ceiling)<B
    print('H21 cut radius 2e-8 retained profile B, upper 0.04372603')


def attached():
    W=Q('.2632')
    assert Q('.177')**2>Q('.0313')
    assert (1+Q('.0378'))/4+2*Q('.0313')*Q('.177')/3<W
    for p,e,goal in [('B','.00036','.04372616'),('T','.0011','.04372221')]:
        e=Q(e)
        c=1-e
        assert 4*bound(p)<W<Q(1,3)
        q=c**4*bound(p)+e*c**3*W+(1-c**4)/12-e*c**3/3
        assert q<Q(goal)<B
        print('H22',p,'arbitrary deletion',e,'upper',q)


def example(t,d):
    t,d=Q(t),Q(d)
    r=Q('.01')
    v=h/b
    u=(h-r*b-t*d)/(a-r-t)
    assert Q('.1')<d<Q('.4315')<Q('.439')<v<u<b
    law=[(r,b),(a-r-t,u),(t,d),(b,v)]
    sigma=h-sum(w*f*f for w,f in law)
    D=a*b-h
    assert sum(w*f for w,f in law)==2*h
    assert L<h<H and lo<sigma<hi
    assert Q(15,32)<a<Q(1,2)<b<Q(17,32) and 0<D<Q(1,64)
    A0,A1=Q('.432584'),Q('.432585')
    cap=r*b+(A1-r)*u
    R=h-4*h*h-sigma-(cap-2*h*A0)**2/(A0*(1-A0))
    Af=sum(w*f*abs(f-(h-sigma)/(2*h)) for w,f in law)/2
    assert 2*b*h-h+sigma>Q('.000048') and Af>Q('.000112') and R>Q('2e-8')
    assert t>Q('.00060') and (b-d)/b>Q('.36')
    # Even after small deletion all columns have common neighbors.
    assert 2*v-a>Q('.0011') and d>Q('.0011')
    print('example t d',t,d,'sigma',sigma,'Af',Af,'R lower',R)
    return t,d,u,v


def examples():
    t,d,u,v=example('.025','.3096')
    assert (b-d)/b<Q('.425') and (b-u)/b<Q('.02') and t/a<Q('.055')
    assert (a-v)/a<Q('.04') and (b-d)/b>Q('.365')
    assert Q('.0357')<1-h/(a*b)<Q('.0378')
    t,d,u,v=example('.0127','.225')
    assert t>Q('.0011') and 1-d/(b-Q('.0011'))>Q('.5')
    assert (a-Q('.0011'))<b-Q('.0011')
    print('OPEN second example outside retained profiles, no score attainment asserted')


def unilateral():
    # S has no small-tail assumption. Both low caps equal the high caps.
    val=envelope(300,68,149,12,4687,4750,357,378,149,12,299,1)
    z,Z=Q('.4687')*Q('.5313'),Q('.475')*Q('.525')
    upper=Q(TABLE['B'][1],10**20)-(z*Q('.0357'))**2/2+max(z*val,Z*val)
    limit=Q('.04370122329648385101')
    assert -(-upper*10**20//1)==limit*10**20
    e=Q('.00028')
    c=1-e
    assert c**4*limit+Q('.2632')*e*c**3+(1-c**4)/12-e*c**3/3<Q('.04372598')
    assert 1-H/(Q(15,32)*Q(17,32))>=Q('.0357')
    assert 1-L/Z<=Q('.0378')
    print('S terminal',val,'limit',limit,'reattached upper 0.04372598')


def ledger():
    read=lambda p:list(csv.DictReader((root/p).read_text().splitlines()))
    row=read('../../e6-chain/ledger.csv')[1]
    assert (row['chart'],row['id'],row['indices'])==('focused','2','15 16 0 0 0 0 0')
    for key,pair in dict(x=(Q(15,32),Q(1,2)),y=(Q(1,2),Q(17,32)),h=(L,H),
                         sigma=(lo,hi),D=(0,Q(1,64)),P=(0,0),kappa=(0,0)).items():
        assert tuple(map(Q,row[key][1:-1].split(',')))==pair
    old=read('../round-3/focus2_remaining.csv')
    data=read('focus2_domains.csv')
    for u,v in zip(old[:8],data):
        for key in u:
            if key!='source':
                assert u[key]==v[key]
    assert [Q(r['score_upper']) for r in data[8:-1]]==list(map(Q,[
        '.043724648624','.043725991443','.04372221','.04372616','.04372598']))
    import focused_history
    new=focused_history.verify()
    assert data[-1]['status']=='OPEN' and Q(data[-1]['score_upper'])==new<Q(row['total_upper'])
    assert B<new==Q('.044925594230780495')
    for idx,entry in enumerate(data,1):
        assert idx==int(entry['priority']) and (root/entry['source']).is_file()
        assert entry['window_extra']==entry['rounding_extra']=='0'
        if idx<len(data):
            assert entry['status']=='EXCLUDED' and Q(entry['score_upper'])<B
    print('L39 closed original intervals, both orientations, first matches',len(data)-1,'open complement 1')


if __name__=='__main__':
    ball()
    attached()
    examples()
    unilateral()
    ledger()
