"""R5 M26-M29. Independent-set variation, two charged moments, and clock strips."""
import csv
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from io import StringIO
from functools import lru_cache
from math import isqrt
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/'round-3'))
from focus2_certificate import run

if not __debug__:
    raise RuntimeError('enable assertions')

B = Q('.04372729422144104836')
BHI = Q('.04372729422144104837')
C = Q('.044978')
SQ = Q('.235703')
R4 = HERE.parent/'round-4'
GU = Q(5, 8)
AU = Q(2, 3)
D = 10**6
Z = 10**12
READ = ['s_lo', 's_hi', 'h_lo', 'h_hi', 'sigma_strict_lo', 'sigma_weak_hi']


def upper(x):
    return Q(-(-Z*x//1), Z)


def lower(x):
    return Q(Z*x//1, Z)


def rt(x):
    return Q(isqrt(int(x*Z*Z))+1, Z)


def j3(p, h):
    return h*p*p/2-h**3/(3*(1-p)**2)


def ind_bound(p, h, r):
    return C*(1-p+p*r)**4/r**2 + (1-r)*j3(p,h)


def independent():
    assert 18*SQ**2 > 1
    p = GU
    gx = (4*p-2)*B-p**3*(1-p)*SQ
    assert 4*B>SQ/4 and gx>Q('.00028')
    # Derivative of p^3(1-p) is p^2(3-4p) <= 1/4 at p>=1/2.
    h, r, P = Q('.2'), Q('.71'), Q('.725')
    assert P*(1-P)<h and h/r>P**2/2
    assert 2*h*h>Q(1,16)
    assert 4*C*(1-P+P*r)**3>h*P*r**2
    s = upper(ind_bound(AU,h,r))
    assert s < B
    print('independent extrema', 'global contradiction at 5/8', lower(gx),
          'all-order upper at 2/3',s)
    ledger = HERE.parents[1]/'e6-chain'/'ledger.csv'
    assert sha256(ledger.read_bytes()).hexdigest() == '2e0a52b2388bf9827ad392f7fca858302a464dd98284362aefa9813d22d6269f'
    levels = list(csv.DictReader(ledger.read_text().splitlines()))
    rows = {int(x['id']):x for x in levels if x['chart']=='global' and x['status']=='OPEN'}
    assert len(rows)==52
    def pair(i,k):
        return tuple(map(Q,rows[i][k][1:-1].split(',')))
    cap = sorted(i for i in rows if pair(i,'y')[0]>=GU)
    assert cap==[4,5,7,8,10,11,13,14,16,17]
    assert all(pair(i,'x')[1]<=1-GU<2*h for i in cap)
    for i in [18,19]:
        assert pair(i,'h')==(Q(3,16),Q(7,32)) and pair(i,'sigma')==(Q('1e-3704'),Q(1,128))
    assert pair(66,'h')==(Q(7,32),Q(1,4)) and pair(66,'x')==(Q(7,16),Q(1,2))
    assert pair(66,'y')==(Q(1,2),Q(9,16)) and pair(66,'D')==(0,Q(1,32))
    assert pair(66,'sigma')==(Q('1e-3704'),Q(1,128))
    p = Q(9,16)
    assert p*p>Q(1,4) and 2*Q(7,32)>p*(1-p)
    assert Q('.226')*(1-p-Q('.226')/p)>Q(1,128)
    assert rows[23]['indices']=='6 9 6 1 2 0 0'
    assert pair(23,'x')==(Q(3,8),Q(7,16)) and pair(23,'y')==(Q(9,16),Q(5,8))
    assert pair(23,'h')==(Q(3,16),Q(7,32)) and pair(23,'D')==(Q(1,16),Q(3,32))
    assert pair(23,'sigma')==(Q(1,128),Q(1,64))
    row23()
    print('E6 global exclusions',cap+[18,19,23],'remainder',len(rows)-len(cap)-3)
    print('E6 66 necessary h > .226')


def weighted(p,h):
    return h*(1-p-h/p)


@lru_cache(None)
def global_floor(h):
    # p=max(1/2,maximum degree). Use weighted Mantel alone up to 1/2.
    def cell(u):
        v = u+Q(1,1000)
        c = max(0,(4*u-2)*B-v*v*h/6)
        return weighted(v,h)+3*(2*u-1)*c/(2*v*v)
    return max(0,lower(min(cell(Q(i,1000)) for i in range(500,625))))


@lru_cache(None)
def all_floor(h):
    t=Q(1,4)
    def cell(u):
        v=u+Q(1,1000)
        c=max(0,(B-C*(1-t*u)**4/(1-t)**2)/t-v*v*h/6)
        return weighted(v,h)+3*(2*u-1)*c/(2*v*v)
    return max(0, lower(min(cell(Q(i,1000)) for i in range(500,667))))


def defect_tests():
    # h in [1/5, 1/4], p between 1/2 and 5/8
    assert GU**2/2<Q('.2')
    assert Q(".667")**2/2 < Q(".2")*4/3
    floor=all_floor(Q(".208"))
    assert floor>Q(1,128)
    print("all sigma floor through .208",floor)
    lo=global_floor(Q(7,32))
    assert lo>Q('.010')>Q(1,128)
    print('global sigma floor through 7/32',lo)
    print('global sigma floors',[(u, str(global_floor(Q(u,D)))) for u in range(205000,245001,5000)])


def focus():
    # Same four normalized core bands as R4, with a larger full-space tail
    L, H, V = map(Q, ('.24007','.24013','.0019592124'))
    A,E,r = map(Q,('.4535','.0013','.43925'))
    assert L*(1-2*A)-E*(r-2*L*A)>rt(V*A*(1-A)) and r<L*(2-E)
    b = [(4535,4585,32,7,160,298,332),
         (4585,4650,23,7,120,315,351),
         (4650,4770,22,10,120,334,378),
         (4770,5000,17,13,100,361,400)]
    Hc = H/(1-Q('.00060'))**2
    assert (H-Q('.27')*E)/(1-E)**2<Hc
    for l,u,k,j,n,d,m in b:
        x,y=Q(l,10000),Q(u,10000)
        assert (r-E)/(1-E)>max(Q('.4'),(1-x)*(1-Q(k,n)),y*(1-Q(j,n)))
        assert 1-Hc/(x*(1-x))>=Q(d,10000) and 1-L/(y*(1-y))<=Q(m,10000)
    t=50
    q=upper((C*(1+t*E)**4+t*(1-E)**4*(BHI-Q('.00005824')))/(1+t))
    assert q<B-Q('.000002')
    print('Focus .43925 tail',E,'upper',q)
    a,b=Q('.432584'),Q('.432585')
    assert 2*L-b*rt(V/(a*(1-a)))>Q('.441')
    e,R = Q('.00115'),Q('.00005')
    assert Q('.24013')-4*H**2-Q('.007636368')>R
    assert 2*Hc>Q('.441') and H-Q('.441')*e+rt(R*e)+e*e/4<(1-e)**2*Hc
    print('residual alternative', R,e)
    # M26 second profile, reusing LOW_TAILS.md ALL normalized core inputs.
    A,r,H1=Q('.4534'),Q('.441'),H+Q('.00044')
    for e,pmin,pmax,ceil in (
            (Q('.00205'),Q('.27'),Q('.38'),Q('.043723000159')),
            (Q('.0015'),Q('.19'),r,Q('.043700551866'))):
        assert pmax>2*L*A and 2*H>pmin*(1+e) and r<L*(2-e)
        assert L*(1-2*A)-e*(pmax-2*L*A)>rt(V*A*(1-A))+Q('.000001')
        assert (H-pmin*e)/(1-e)**2<H1
        assert (r-e)/(1-e)>(Q('.44')-Q('.0009'))/Q('.9991')
        q=upper((C*(1+35*e)**4+35*(1-e)**4*(BHI-Q('.000093902678')))/36)
        assert q==ceil<B
    assert 2*H1>r and H-r*e+rt(R*e)+e*e/4<(1-e)**2*H1
    for p in map(Q,('.529','.531','.535')):
        y,h,l,w,d=map(Q,('.544','.2401','.002','.001','.30'))
        x=1-y
        u,v=(h-w*p-l*d)/(x-w-l),h/y
        assert d<r<v<u<p<y
        sig=h-(y*v*v+w*p*p+l*d*d+(x-w-l)*u*u)
        assert Q('.007576368')<sig<Q('.007636368')
        holes=p*(1-p-v)
        i=h+holes-p*(1-p)
        assert 0<i<min(holes/2,(1-p)*holes,(1-p)**2/4)
        if p==Q('.529'):
            assert Q(1,64)<holes<Q(1,32) and Q(1,2)<p<Q(17,32)
        else:
            assert holes<Q(1,64) and Q(1,2)<p<Q(9,16)
            assert (p<Q(17,32))==(p==Q('.531'))
    # Real interior witnesses, via three families of regular bands.
    h,y,l,w,d = map(Q,('.2401','.5442','.0012','.001','.3'))
    for p in [Q('.535'), Q('.529')]:
        x=1-y
        u,v=(h-p*w-d*l)/(x-w-l),h/y
        assert d<Q('.43925')<Q('.44')<v<u<p<y
        f2=y*v*v+w*p*p+l*d*d+(x-w-l)*u*u
        sig=h-f2
        assert Q('.007576368')<sig<Q('.007636368')
        holes=p*(1-p-v)
        i=h+holes-p*(1-p)
        assert 0<i<min(holes/2,(1-p)*holes,(1-p)**2/4)
        assert (Q(17,32)<p<Q(9,16) and holes<Q(1,64)) or (
                Q(1,2)<p<Q(17,32) and Q(1,64)<holes<Q(1,32))
        assert 0<w<a<b<x-l
        residual=f2-4*h*h-(w*p+(b-w)*u-2*h*a)**2/(a*(1-a))
        assert residual>Q('.00018')
        print('realized',p,'sigma',sig,'D',holes,'R floor',lower(residual))


# Closed strip L,H,Vcap; threshold, deletion cap, aspect lower;
# H17 k,j,mean lower, mean upper, n,F; t=0 uses global variation only.
# Last field floor of the replayed retained loss in units of 10^-12.
STRIPS = [
 (205000,205002,1,4000,11091,4942,21,20,1793,1800,100,32,7,853250140),
 (205000,205005,3,3980,25551,4869,36,33,1775,1800,160,60,0,251658400),
 (210000,210005,3,4000,7741,4958,21,20,1592,1600,100,32,11,715176062),
 (215000,215017,10,4000,11421,4938,21,20,1382,1400,100,46,6,512044824),
 (220000,220017,10,4050,8291,4951,20,19,1186,1200,100,32,10,805128784),
 (220000,220050,30,4000,19311,4897,39,36,1158,1200,180,58,0,173887765),
 (224500,224550,30,4090,19231,4898,20,19,978,1020,100,32,0,444542451),
 (230000,230050,30,4150,15021,4916,23,21,765,800,120,40,5,656824317),
 (235000,235050,30,4200,12091,4927,18,17,569,600,100,32,6,687253020),
 (240000,240165,30,4255,10610,4899,10,9,363,400,60,16,8,491223140),
 (240000,240165,100,4190,27121,4854,27,23,307,400,140,43,0,160477821),
 (245000,245038,30,4335,9870,4904,9,8,170,200,60,16,8,599690070),
 (245000,245165,100,4200,20471,4879,18,17,123,200,100,32,0,150638681),
 (246000,246038,30,4335,9210,4907,9,8,131,160,60,16,9,597053696),
 (246000,246165,100,4200,19341,4883,18,17,86,160,100,32,0,148849577),
]


def peel(row):
    lo,hi,v,nm,e,x,k,j,d,mx,n,F,t,loss=row
    L,H,v,E = [Q(z,D) for z in (lo,hi,v,e)]
    m,A = Q(nm,10000),Q(x,10000)
    c = 1-E
    # Current-order peeling and common Gram bound
    assert Q('.398')<=m<2*L and c>Q('.95')
    assert m>=Q(".4") or L>Q(".2")+5*Q(".012")**2+(Q(".602")-Q(".4"))*Q(".01")+Q(".2")*Q(".01")**2
    delta = 2*L-m-(Q(1,4)-m/2)*E
    assert delta>0 and E*delta**2>c*v
    y0 = L*(1-2*A)
    y1 = -2*L*(1-A)+(1-A)*delta
    assert y1<0<y0+E*y1
    z = max(0,min(E,-(8*y0*y1+v+delta**2)/(8*y1**2)))
    assert 4*(y0+y1*z)**2>v-z*(v+delta**2)
    assert m>=max((1-A)*(1-Q(k,n)),(1-Q(j,n))/2)
    assert 1-(H+(rt(v*E)+E**2/4)/c**2)/(A*(1-A))>=Q(d,10000)
    assert 1-4*L==Q(mx,10000)
    U = BHI-Q(loss,Z)
    lam = Q('.4')
    # P^2/2 majorized in the adverse direction by a common tangent
    K = lam*(2*L-E/4-lam/2)
    R = lam*rt(v*E)
    if t:
        assert C>U>0 and t>=1 and 6*(C*t+U)>(1+t)*K
        cap = upper((C*(1+t*E)**4 + t*c**4*U)/(1+t)-t*(K*E**2-R*E))
        gap = B-cap
    else:
        cap = ''
        assert 6*B>K
        gap = lower(c**4*(B-U)-(6*B-K)*E**2-R*E)
    assert gap>0,(lo,v,gap)
    return L,H,v,cap,gap


def verify_strips():
    for row in STRIPS:
        lo,hi,v,nm,e,x,k,j,d,mx,n,F,t,loss=row
        out = peel(row)
        assert int(run(n,F,k,j,x,5000,d,mx)*Z)==loss
        print('P',lo,v,'upper',out[3] or 'GLOBAL','gap floor',lower(out[-1]),flush=True)


def ledger():
    src = R4/'remaining_boxes_v3.csv'
    assert sha256(src.read_bytes()).hexdigest()=='a7b91fdeedbc9cf26027a1c497fa38df151575f460ee3086be78ae3a7fda3109'
    rows = list(csv.DictReader(src.read_text().splitlines()))
    rows = [x for x in rows if x['status'] in ('SPLIT','OPEN')]
    assert len(set(x['id'] for x in rows))==len(rows)==431
    assert Counter(x['status'] for x in rows)==Counter(SPLIT=288,OPEN=143)
    old = {238,246,253,260,267,274,325,335,343,350,357,413,490}
    assert old<={int(x['id']) for x in rows} and len(rows)-len(old)==418
    out = StringIO()
    writer = csv.writer(out,lineterminator='\n')
    extra = READ+['status','rules','score_ub','gap_floor']
    writer.writerow(['id','status_v3','global_status_v3'] + [k+'_v3' for k in READ]+
                    [k+'_'+scope for scope in ('all','global') for k in extra])
    certs = [('P'+str(r[0])+'v'+str(r[2]), *peel(r)) for r in STRIPS]
    tally = Counter()
    gaps = {'all': [],'global': []}
    for x in rows:
        original = [x[k+'_v3'] for k in READ]
        l,u,L,H,d,M = map(Q, original)
        i = int(x['id'])
        assert Q('.2001')<=L<=H<=Q('.25') and 0<d<M
        row = [i,x['status'],'R4_GLOBAL' if i in old else 'OPEN',*original]
        for scope in ('all','global'):
            loss = []
            code = []
            D1 = M
            # Uppers against the same V. The first whole exclusion ends this scope.
            for rule,lo,hi,v,cap,gap in certs:
                if lo<=L and H<=hi and (scope=='global' or cap):
                    dmax = L-4*L**2-v
                    if d>=dmax:
                        loss=[rule,cap,lower(gap)]
                        break
                    if dmax<D1:
                        D1=dmax
                        code.append(rule+':tail')
            if loss:
                status = 'CLOSED-ALL' if loss[1] else 'CLOSED-GLOBAL'
                ans=['']*6+[status,*loss]
                gaps[scope].append(loss[2])
                assert loss[2]>0
                tally[scope,loss[0]]+=1
            else:
                fl = all_floor(H)
                d1=max(d, fl-Q(1,Z))
                if d1>d:
                    code.append('I4')
                if scope=='global':
                    alt = global_floor(H)-Q(1,Z)
                    if alt>d1:
                        d1=alt
                        code.append('I0')
                assert d1<D1 and i not in old
                status='SPLIT' if code else 'OPEN'
                ans=[*original[:4],d1 if d1>d else original[4],D1,status,'+'.join(code) or 'PASS','','']
            tally[scope,status]+=1
            row.extend(ans)
        writer.writerow(row)
    for scope in ('all','global'):
        a,b,c,d=[tally[scope,x] for x in ('CLOSED-ALL','CLOSED-GLOBAL','SPLIT','OPEN')]
        print(scope,'CLOSED-ALL',a,'CLOSED-GLOBAL only',b,'SPLIT',c,'OPEN',d,'remaining',c+d)
        print('min gap',min(gaps[scope]),'by rule',sorted((r,n) for (s,r),n in tally.items() if s==scope and r.startswith('P')))
    return out.getvalue().encode()


def row23():
    # At fixed h,p use the smallest I permitted by D >= 1/16.
    d, sigma = Q(1,16), Q(1,64)
    l0, u0, a0, b0 = Q(9,16), Q(5,8), Q(1,5), Q(7,32)
    assert a0*(1-2*Q(7,16))>sigma
    assert a0+d>l0*(1-l0) and u0**2/2<a0
    assert (1-l0)**2/8 < a0-(1-l0)**2/4
    count = Counter()
    def cell(l,u,a,b,k):
        assert k<=35
        H0 = u*(1-u)-d
        H1 = l*(1-l)-d
        i = a-H1
        I = b-H0
        assert H0>0 and i>0
        c=1-l
        if c*c<4*i or i>c*d or weighted(u,b)>sigma:
            count['infeasible']+=1
            return 1
        r=(c+rt(c*c-4*i))/2
        assert r<l
        slack=b*(b-u*(1-u))+u*sigma
        assert slack>=0
        z=min(slack/(l-r),sigma-(1-u-r)*(H0 if 1-u-r>=0 else H1))
        if z<0:
            count['infeasible']+=1
            return 1
        X=max(0,l*(H0-I)-z)
        gap=(4*l-2)*B+a*i-u*u*H1/2+X*X/(3*H1)
        if gap>Q('.0001'):
            count['stationary']+=1
            count['depth']=max(count['depth'],k)
            return gap
        if u-l>b-a:
            p=(l+u)/2
            return min(cell(l,p,a,b,k+1),cell(p,u,a,b,k+1))
        h=(a+b)/2
        return min(cell(l,u,a,h,k+1),cell(l,u,h,b,k+1))
    floor=cell(l0,u0,a0,b0,0)
    print('E6 global 23',dict(count),'stationarity gap floor',lower(floor))


if __name__ == '__main__':
    assert sys.argv[1:] in ([],['--write'])
    independent()
    defect_tests()
    focus()
    verify_strips()
    actual=ledger()
    dst=HERE/'remaining_boxes_v4.csv'
    if sys.argv[1:]:
        dst.write_bytes(actual)
    assert dst.read_bytes()==actual
    print('v4 sha256',sha256(actual).hexdigest())
