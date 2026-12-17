"""Exact scalar side conditions for the two-pass local estimate."""
from fractions import Fraction as F

def ten(k):
    return F(10)**k

tau=ten(-6)
eps=2*tau
a,b=F('.432'),F('.568')
T=(F('.433')**2+b*b)/2

def trim():
    assert eps*500000<=1 and eps*500000*T<F('.5')
    assert F('.005')*F('.001')*F('.0021618125')>ten(-8)
    assert F('.01')*F('.008')*F('.00632')>ten(-8)
    assert F('.001')*F('.0021618125')>2*ten(-6)
    assert eps<F('.01')*F('.077') and F('1.5')/8<F('.88')*F('.427')
    assert 2/(1-1/(8*F('.8')*F('.427')))<F('3.3')
    for y,q,c in [(F('.49'),F('.4899'),F('.161')),(F('.52'),F('.5199'),F('.093'))]:
        assert q*q+2*eps*b<y*y and 2*(b-q)/(y+q)<c
    assert 2*eps/(F('.047')-eps)<F('.001')
    assert F('.161')+max(2*F('.501')/F('1.5'),F('1.001')/F('.999'))<F('1.18')
    assert (F('.31')**2-F('.433')/8)/(F('.433')-F(1,8))>F('.136')
    assert 2*(F('.433')-F('.136'))/F('.446')+F('.093')<F('1.44')
    assert F('1.65')*(F('.005')+6*eps)+F('.008')<a-F('.25')
    early=F('1.65')*(F('.005')**2+(6*eps)**2)
    mid=early+F('.59')*(F('.433')**2+F('.52')**2-F('.49')**2)
    late=early+F('.59')*(F('.31')**2+F('.52')**2-F('.49')**2)+F('.72')*(2*T-F('.31')**2-F('.52')**2)
    assert max(mid,late)+F('.004')<(a-4*tau)*F('.49')
    print('PASS symmetric caps, trims, fill fees')

def project(r,H):
    assert ten(-62)<=r<=ten(-31) and H<=r and 2**210*r>=1
    assert 40**4>32*2*(6*200+1327)
    assert 2*12*22*210<340**2
    assert b*(10+F(44,8))+F('.433')<11
    assert 2*44+1<=90 and 180/4+8+6+1+89+1+6+88+340+2<1000
    e=1100*r
    delta=ten(8)*r
    p=10000*delta
    assert 1001*r+2*H<=e<=ten(-9)*tau**3
    assert max(100*e,2020*e+4*r,1640*e/F('.05'))+90*r<delta
    assert 7020*e/tau<F('.01')**2 and 94*r<F('.01')
    assert 2*delta/p<F('.0005') and p<1
    assert ten(6)*H<tau/2 and ten(7)*H/tau<F('.25')
    assert 5*p+10*delta<1 and 2+ten(12)*delta<3
    return delta,p,e

def certify(k,j,vexp,target):
    s=ten(-k)
    H=10*s/tau
    assert s<=tau**2/32 and 4*s/tau<=tau/8
    t=32*s/(15*tau)
    D=8*s
    R=t/2+3*t*t/4+t**3/3+3*t**4/32+8*(D+t)**2
    assert max(D+t,D+R)<H<=ten(-186)
    assert H+6*ten(-62)<ten(-8)
    project(ten(-31),H)
    assert 4*(8+1+3+1+1)*H**2<=100*H**2
    r=ten(-j)
    assert 100*H**2<=r**8 and D<=r**2
    delta,p,e=project(r,H)
    v=2*ten(-vexp)
    assert 7020*e/tau<(v/4)**2 and 2020*e+90*r<v/4
    assert 1640*e/v+90*r<v and v<F('.1')
    assert 2*H/v+v*v/4<v and 4*H<r/2
    error=(5*p+10*delta)/tau+(4*v+5*ten(11)*delta+ten(7)*H/tau+H/3+3*H**2/32)/tau**2
    A=F('.4697960858862')/2-H
    B=F(1,2)-error
    C=1+(delta+H/2)/tau
    assert B>0 and 25*B/(4*C*C)<8
    c=A*B/(B+A*C*C)
    print('s <= 1e-%d, fine r=1e-%d, v=2e-%d, floor(c*10^14)=%d'%(k,j,vexp,c*ten(14)//1))
    assert c>F(target)

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    trim()
    certify(193,46,16,'.1597')
    certify(257,62,24,'.1598167563')
