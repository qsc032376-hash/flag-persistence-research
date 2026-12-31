"""M16–18, M20. Exact tail and centered variance strips on actual orders."""
import sys
from pathlib import Path
from fractions import Fraction as Q
from math import isqrt
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'round-3'))
from focus2_certificate import run, GROUPS, BANDS, L, H, V, B1, G

assert __debug__
# Density, width and variance in millionths, k,l,n,F,aspect, deletion cap,
# relative mean floor for the H17 potential. Mean ceiling = 1-4L.
DATA = [
    (210000,60,1,17,16,80,24,4960,2600,1594),
    (215000,60,3,16,15,80,24,4930,5550,1390),
    (220000,60,3,15,14,80,24,4930,4100,1190),
    (224500,60,10,23,22,120,40,4920,6900,1004),
    (230000,60,10,14,13,80,24,4930,6000,785),
    (235000,60,10,12,11,80,24,4930,6800,580),
    (240000,160,10,12,11,80,24,4930,4300,382),
    (245000,60,10,11,10,80,24,4930,3700,185),
    (246000,60,10,11,10,80,24,4930,3500,145),
]
D = 10**6
STRIPS = [(Q(h,D),Q(h+w,D),Q(v,D)) for h,w,v,*_ in DATA]
GOAL = Q('.043727')


def root(x):
    return Q(1+isqrt(int(10**24*x)),10**12)


def payment(A, low, m, E, loss):
    W = Q(1,2)-low + m*E + Q(2,3)*root(Q(1,2)-A)**3
    c = 1-E
    assert W > 4*B1 and 0 < loss < B1
    upper = c**4*(B1-loss)+E*W+E*E/2
    print('payment E', E, 'W ceiling', -(-W*10**9//1),
          'q ceiling', -(-upper*10**12//1))
    assert upper < GOAL
    return upper


def peel(row):
    t,w,v,k,l,n,F,x,e,d = row
    low, high, v, E, A = Q(t,D), Q(t+w,D), Q(v,D), Q(e,D), Q(x,G)
    m = max((1-A)*(1-Q(k,n)),(1-Q(l,n))/2)+Q('.00001')
    print('peel',low,high,v,'m',m,'E',E)
    assert Q('.4') < m < 2*low
    c = 1-E
    g = 2*low-m-(Q(1,4)-m/2)*E
    assert g>0 and E*g*g>c*v
    assert 4*low*c*(Q(1,2)-A)>root(v)+m*E
    assert m < low*(2-E)
    assert 1-(high+(root(v*E)+E*E/4)/c**2)/(A*(1-A)) > Q(d,G)
    assert (1-4*low)*G == (1-4*low)*G//1
    loss = run(n,F,k,l,x,5000,d,int((1-4*low)*G))
    return payment(A,low,m,E,loss)


def focus():
    for idx,E in enumerate([Q('.00060'),Q('.000175')]):
        r = Q(GROUPS[idx][0])
        A = Q('.4535')
        c = 1-E
        assert r-E>Q('.4')
        assert L*(1-2*A)-E*(r-2*L*A)>root(V)/2 and r<L*(2-E)
        ds = ([298,315,334,361] if idx==0 else [b[2] for b in BANDS])
        vals = []
        for (x,y,_,hi),(n,F,k,l),d in zip(BANDS,GROUPS[idx][-1],ds):
            a,b = Q(x,G), Q(y,G)
            assert r-E > c*max((1-a)*(1-Q(k,n)),b*(1-Q(l,n)))
            assert 1-H/(c*c*a*(1-a))>Q(d,G)
            assert 1-L/(b*(1-b))<=Q(hi,G)
            if idx == 0:
                vals.append(run(n,F,k,l,x,y,d,hi))
        # The second case uses the unchanged Round III clock table.
        payment(A,L,r,E,min(vals) if idx==0 else Q('.0000174'))


def witnesses():
    b,e,s,h,d=map(Q,['.5446','.0005','.001','.2401','.20'])
    a=1-b
    for p in [Q('.535'),Q('.529')]:
        r=a-e-s
        t=(h-e*d-s*p)/r
        vals=[(b,h/b),(e,d),(s,p),(r,t)]
        Q2=sum(m*f*f for m,f in vals)
        sig=h-Q2
        assert Q('.007576368') < sig < Q('.007636368')
        assert Q('.439')<h/b<t<p<b
        D=p*(1-p-h/b)
        I=h+D-p*(1-p)
        assert 0<I<min(D/2,(1-p)*D,(1-p)**2/4)
        assert ((Q(17,32)<p<Q(9,16) and D<Q(1,64)) or
                (Q(1,2)<p<Q(17,32) and Q(1,64)<D<Q(1,32)))
        RN=Q2-4*h*h-((1-2*p)*h-I)**2/(p*(1-p))
        a0,a1=Q('.432584'),Q('.432585')
        T=s*p+(a1-s)*t
        R=Q2-4*h*h-(T-2*h*a0)**2/(a0*(1-a0))
        assert RN>Q('2e-7') and R>Q('1.95e-5')
        assert D+I-sig-D**2/(p*(1-p))>Q('9e-6')
        assert sum(m*f*abs(f-Q2/(2*h)) for m,f in vals)>Q('.000224')
        print('focus example p',p,'sigma',sig,'D',D,'RN',RN,'R lower',R)


def projected_tail():
    # M17. Strict closed-interval checks on the residual subcase.
    a,b = Q('.432584'),Q('.432585')
    r = Q('.00005')
    p,P = Q('.528'),Q(17,32)
    k,dis = Q('.085'),Q('.0164')
    assert Q('.0018439644')-r > b*(1-b)*k*k
    assert 2*L+(1-b)*k>p and 2*L-b*root(V/(a*(1-a)))>Q('.441')
    assert P-P**2/(1-b)>Q('.033')
    assert p-b-(P-a)**2/(1-b)>Q('.033')
    assert Q('.039')**2*Q('.033')>r
    bound=p*(1-p-Q('.441'))
    assert bound<dis and bound+root(r)/2-dis<k*Q('.042')
    assert 1-(p-Q('.042'))/(1-a)<Q('.144')
    assert Q('.441')-Q('.039')*Q('.144')>Q('.435')
    assert Q('.000175')*Q('.0035')**2>Q('2e-9')
    # M18. A realized nonuniform strip inside global 66.
    h,e,d=Q('.245'),Q('.0001'),Q('.2')
    m=Q('.5')-e
    p=(h-e*d)/m
    v=m*(p-2*h)**2+e*(d-2*h)**2
    D=p*(1-p-2*h)
    I=h+D-p*(1-p)
    assert Q(7,16)<p<Q(1,2) and 0<D<Q(1,32)
    assert 0<I<min(D/2,(1-p)*D,(1-p)**2/4)
    assert Q('.0000058')<v<Q('.00001')
    assert Q('1e-3704') < h-4*h*h-v <Q(1,128)


def verify():
    projected_tail()
    focus()
    witnesses()
    for row in DATA:
        peel(row)


if __name__ == '__main__':
    verify()
