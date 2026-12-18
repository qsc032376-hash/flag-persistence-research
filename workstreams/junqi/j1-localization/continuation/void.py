"""H3 upper ceilings with exact rational inputs."""
from fractions import Fraction as F
if not __debug__:
    raise RuntimeError('enable assertions')
z = F('.42')*F('.58')
H = F(12789,62500)
Bplus = F('.04372729422144104837')
Bminus = F('.04372729422144104836')
def cap(e,r):
    leak = e/(F('.82')*r) if e else F(0)
    D = z-H-e
    assert D>=0
    return (z*z/2-D*D/2+e/2+r*(H+e)
            + F('.86')*(Bplus-z*z/2)+(F('.5')-z)*(e+leak))
if __name__=='__main__':
    for eps,t,ceiling in [('0','0','.041'),('.000028','.0065','.04372')]:
        upper = cap(F(eps),F(t))
        print('eps',eps,'trim',t,'upper',upper,'margin',Bminus-upper)
        assert upper < F(ceiling) < Bminus
