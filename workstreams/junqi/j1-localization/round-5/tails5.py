"""H26 / M24. Two envelopes on full Focus tail data, no optimizer input."""
import sys
from fractions import Fraction as Q
from math import ceil
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor

if not __debug__:
    raise RuntimeError("need assertions")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent/'round-4'))
from five_class_certificate import envelope
from light_checks.profile import amin, amax, bl, bh, jets

L,H,V,m=map(Q,['.24007','.24013','.0019592124','.44'])
assert L-4*L*L-Q('.007576368')==V
bands = [
    (4500,4540,200,62),(4540,4585,160,55),(4585,4650,120,38),
    (4650,4770,120,36),(4770,5000,100,28),
    (4534,4585,200,62),(4585,4650,120,38)]
cases = [(Q('.007'),Q('.0008'),[0,1,2,3,4]),(Q('.00090'),Q('.00044'),[5,6,3,4])]
grid = list(map(Q,['0','.1','.15','.20','.225','.25','.3','.35','.4','.43','.44']))


def params(idx):
    E,u,_=cases[int(idx>=5)]
    l,r,n,F=bands[idx]
    a,b=Q(l,10000),Q(r,10000)
    c=1-E
    k,j=(ceil(n*(1-(m-E)/(c*p))) for p in (1-a,b))
    d=int(10000*(1-(H+u)/(a*(1-a))))
    D=ceil(10000*(1-L/(b*(1-b))))
    return (n,F,k,j,l,r,d,D,k,j,1,1)


def price(idx):
    data=params(idx)
    l,r,d,D=(Q(q,10000) for q in data[4:8])
    val=envelope(*data)
    z,Z=l*(1-l),r*(1-r)
    loss=bl-jets(l)[0].hi+(z*d)**2/2-max(z*val,Z*val)
    return (idx,*data,'potential',val,'loss floor x 1e12',loss*10**12//1)


def check(vals):
    for E,u,ids in cases:
        A=Q(bands[ids[0]][0],10000)
        c=1-E
        assert m-E>Q('.4') and 2*L*A<m<L*(2-E)
        t=L*(1-2*A)-E*(m-2*L*A)
        assert t>0 and 4*t*t>V
        x=A
        for i in ids:
            n,F,k,j,l,r,d,D,*_=params(i)
            a,b=Q(l,10000),Q(r,10000)
            assert a==x and a<b
            x=b
            assert (m-E)/c >= max((1-a)*(1-Q(k,n)),b*(1-Q(j,n)))
            assert 1-(H+u)/(a*(1-a))>=Q(d,10000)
            assert 1-L/(b*(1-b))<=Q(D,10000)
        assert x==Q(1,2)
        loss=Q(min(vals[i] for i in ids),10**12)
        if E==Q('.007'):
            u0=Q('1.4')
            assert (c+E*u0)**4<u0
            gap=((u0-(c+E*u0)**4)*bl-(u0-1)*c**4*(bh-loss))/u0
            assert gap>Q('.000004')
            print('global-only loss',loss,'C gap floor x 1e12',gap*10**12//1)
        else:
            assert (2*H*E+E**2/4)/c**2<=u
            assert Q('.216')**2>=Q('.5')-A
            W=Q('.5')-L+m*E+Q(2,3)*Q('.216')**3
            assert W>=4*bh
            q=c**4*(bh-loss)+E*W+E*E/2
            assert q<Q('.043725')<bl
            print('all-order loss',loss,'score ceiling x 1e12',ceil(q*10**12))


def witness(e,d,b):
    e,d,b=map(Q,(e,d,b))
    p,h,r=map(Q,['.531','.2401','.001'])
    a=1-b
    t=(h-e*d-r*p)/(a-e-r)
    v=h/b
    D=p*(1-p-v)
    I=h+D-p*(1-p)
    assert 0<I<min(D/2,(1-p)*D,(1-p)**2/4) and D<Q(1,64)
    assert Q('.1')<d<Q('.4315')<m<v<t<p<b
    masses=((e,d),(r,p),(a-e-r,t),(b,v))
    sigma=h-sum(u*f*f for u,f in masses)
    assert Q('.007576368')<sigma<Q('.007636368')
    assert e>Q('.00060') and r<amin<amax<a-e
    af=sum(u*f*abs(f-(h-sigma)/(2*h)) for u,f in masses)/2
    assert af>Q('.000112') and 2*p*h-h+sigma>Q('.000048')
    R=h-4*h*h-sigma-(r*p+(amax-r)*t-2*h*amin)**2/(amin*(1-amin))
    assert R>Q('2e-8')
    assert a/(1-Q('.0011'))<Q('.467')
    assert 2*v-a>Q('.0011') and d>Q('.0011')
    # All low rows belong to the specified half-open band.
    prev=next(x for x,y in zip(grid,grid[1:]) if x<d<=y)
    budget=(e*(2*H-prev)+e*e/4)/(1-e)**2
    if e<=Q('.007'):
        assert budget<=Q('.0008')
    print('focused witness e d b',e,d,b,'sigma',sigma,'D',D,'I',I,
          'R floor x 1e9',int(R*10**9),'tail budget ceiling x 1e9',ceil(budget*10**9))


if __name__=='__main__':
    assert (2*L-Q('.441'))**2*amin*(1-amin)>amax**2*V
    witness('.0008','.20','.54418')
    witness('.004','.35','.5437')
    witness('.02','.382','.54007')
    with ProcessPoolExecutor(2) as pool:
        vals=[]
        for line in pool.map(price,range(len(bands))):
            print(*line,flush=True)
            vals.append(line[-1])
    check(vals)
