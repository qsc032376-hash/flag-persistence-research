"""H7. Exact consequences, including new initial split and branch tests."""
from pathlib import Path
import runpy
from fractions import Fraction as F
if not __debug__:
    raise RuntimeError('enable assertions')
old=runpy.run_path(str(Path(__file__).resolve().parents[2]/'e6-final/strip/verify.py'))
A=F('.234898042942')
for factor,k,L,c,target in [(2,3703,F(1,10**152),old['small_loss'],F('.1598167563')),
                             (1,3412,F(31,25*10**140),old['wide_loss'],F('.00383'))]:
    old['verify_endpoint'](factor,k,L,c)
    u=F(factor,10**k)
    assert 1600*(F('.2116')-F('.16')*F(17,16))> F(79,2)+153*F('.16')*u
    # Upward relaxation of 40 sqrt(u).
    split=F(60,10**(k//2))
    assert split**2>=1600*u
    disp=split+6*u/old['tau']+F(15,2)*u
    assert disp<L*L and F('.43258')-disp>F('.432') and F('.43259')+disp<F('.433')
    assert F('.4697960858862')/2-F('.254')*disp>A
    x=A*c/(A+c)
    y=8*A/(8+F(25,4)*A)
    assert target<min(x,y)
    print('edit loss',target,'inside floor 1e-13',int(x*10**13),'outside floor',int(y*10**13))
l,b=F('.432584'),F('.432585')
h0,h1=l*(1-l)-F('.0005'),b*(1-b)+F('.0005')
assert (1-F('.0001')/h0)**2-4*h1>F('.123')**2
assert (F('.25')-h1)>F('.062')**2
assert F('.25')-h0<F('.072')**2
assert 2*b*F('.572')/(h0*F('.123'))<17
assert (F('.5')-b)+F('.062')>F(1,8)
print('PASS moment entry slopes 8,17')
