"""H5 graphon bounds, in unordered score units."""
from fractions import Fraction as F
from math import isqrt
from void import z,H,Bplus,Bminus
if not __debug__:
    raise RuntimeError("enable assertions")
a,b,t,d=map(F,['.42','.58','.21','.86'])
bonus=(t**3*b/6-t**4/12)*F('.04')
def rup(x):
    if not x:
        return F(0)
    d=10**14
    return F(isqrt((x*d*d)//1)+1,d)
for E,r in [(F(0),F(0)),(F('1e-7'),F('.0075'))]:
    err=max(d*rup(b*E),d*rup(a*E))
    leak=E/r**2 if r else F(0)
    D=max(0,z-H-err)
    cap=z*z/2-D*D/2+r*(H+err)+d*(Bplus-z*z/2)-bonus+(F('.5')-z)*(err+leak)
    print('E',E,'r',r,'debit',bonus,'cap',cap,'margin',Bminus-cap)
    assert cap < (F('.0432') if E else F('.040971')) < Bminus
