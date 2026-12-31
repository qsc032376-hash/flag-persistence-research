"""Whole, continuous all-order domains in row 66. Standard library only."""
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError('assertions required')

B=F('.04372729422144104836')
p0=F(9,16)
s=F(1,128)
D=10**5
a0,a1,b0,b1=40302,40306,56248,56252
N=1000
eps=F(1,10**10)
r=F(2,10**5)
tau=eps/2

def envelope(a0,a1,b0,b1,N):
    assert 0<a0<=a1<b0<=b1 and a1+b1<D
    low=D-a1-b1
    high=D-a0-b0
    z=a1*b1
    total=0
    p=[(a1*(N-j))**2 for j in range(N)]
    for i in range(N):
        row=None
        for j in range(i,N):
            c=(i*N)//(j+1)
            t=p[j]+(b1*(N-c))**2-2*low*N*min(a0*j,b0*c)
            if row is None or t>row:row=t
        total+=row
    val=F(z*z+z*(2*D*high-high*high),2*D**4)+F(z*total,2*D**4*N**3)
    return val

def slack(p,h):
    return h*(h-p*(1-p))+p*s

def main():
    base=envelope(a0,a1,b0,b1,N)
    error=(r+eps)/4+(eps+2*eps/r)/2
    top=base+error
    assert top<F('.043702')<B
    print('rectangle grid N',N,'cells',N*(N+1)//2,'ideal',base,'errors',error)
    print('upper',top,'floor gap',B-top)
    L=F('.226709800857153120391347862330604299')
    H=L+F('1e-36')
    assert L>F('.2267') and slack(p0,L)<0<slack(p0,H)<F('1e-36')
    lowp=F('.562499')
    assert slack(lowp,H)<0
    assert tau+3*F('1e-36')/tau**2<eps
    assert F('.477')**2>H+eps
    assert (F('1e-36')+7*eps)/((L-eps)*(lowp-F('.477')))<F('1e-6')
    assert F(b0,D)<lowp-F('1e-6') and F(b1,D)>p0+F('1e-6')
    assert F(a0,D)<(L-eps)*D/b1 and (H+eps)*D/b0<F(a1,D)
    print('weighted endpoint',L,H,'positive excess',slack(p0,H))
    a=F('.40305');b=F('.5625');z=a*b
    assert F(a0,D)<a<F(a1,D) and F(b0,D)<b<F(b1,D)
    assert H<z<F(1,4) and F('1e-3704')<z*(1-a-b)<s
    assert 0<b*(1-a-b)<F(1,32)
    print('actual row 66 example',a,b,'h',z,'sigma',z*(1-a-b))
    assert envelope(a0,a1,b0,b1,10)+error>B
    print('coarse mesh fails as expected')
if __name__=='__main__':main()
