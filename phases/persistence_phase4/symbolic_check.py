import sympy as s
from verify import even_gap,odd_gap
t,i,x=s.symbols('t i x', integer=True, nonnegative=True)
S=lambda e,a,b:s.summation(s.expand(e),(i,a,b))
def suffix(p,q,j,d):
    return (p-1)*(q-1)+S((i-1)*(p-1)*(q-i),2,j+d)+S((i-1)*(p-i)*(q-j-d),2,j)+S((i+d-1)*(p-i+1)*(q-i-d)+(i-1)*(p-i)*(q-i-d),j+1,p)
for e in (0,1):
    for r in range(4):
        m=4*t+r;j=3*t+((3*r-1)//4 if not e else (3*r+5)//4-1)
        L=m*(m-2) if not e else 2*m*m-2*m-2
        poly=s.expand(2*(suffix(m-1,m+e+1,j,e+2)-suffix(m,m+e,j,e)-L))
        shift=(2 if r<2 else 1)+e
        coeff=s.Poly(poly.subs(t,x+shift),x).all_coeffs()
        assert min(coeff)>=0 and coeff[-1]>0
        f=odd_gap if e else even_gap
        for k in range(shift,shift+5):assert poly.subs(t,k)==2*f(4*k+r)
        print('epsilon=',e,'r=',r,'2*gain=',poly,'shifted coefficients=',coeff)
