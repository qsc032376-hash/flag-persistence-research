"""Four simultaneous choices of the ordinary sets, no path search."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import runpy
from subprocess import run, check_output
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("enable assertions")
base=Path(__file__).resolve().parents[2]
original=(base/'e6-chain/tail/potential.cpp').read_bytes()
assert sha256(original).hexdigest()=='cb92edfe232afb90809a7adc3921cad7eb5023ceb089e784870e2e889643ff6c'
src=original.decode().split('int main()')[0]
S=10**6
B=F('.04372729422144104836')
def up(x):
    return -(-x//1)
def bound(a,D,M,caps,T=700,H=2000):
    # Rerun the immutable integer potential at the stated parameters.
    g=int(a*10000)
    assert F(g,10000)==a and 4000<=g<=5459
    assert 0<D<=M<=160000 and M*H%S==0 and S%H==0
    node=(*caps,g)
    changes=[
        ('D=31300, M=40000',f'D={D}, M={M}'),
        ('T=700, F=80, H=25*F',f'T={T}, F={M*H//S}, H={H}'),
        ('4541 <= aspect','4000 <= aspect'),
        ('I product=', '''cap=min(cap,active_upper(a0,b,K,L,K,L0,0,E));
        cap=min(cap,active_upper(a,b0,K,L,K0,L,J,0));
        I product=''')]
    text=src
    for old,new in changes:
        assert text.count(old)==1
        text=text.replace(old,new)
    text+='int main(){check({'+','.join(map(str,node))+'});}\n'
    with TemporaryDirectory() as tmp:
        f=Path(tmp)/'potential.cpp'
        exe=f.with_suffix('')
        f.write_text(text)
        run(['c++','-std=c++17','-O3','-Wall','-Wextra','-Werror',str(f),'-o',str(exe)],check=True)
        data=check_output([str(exe)],text=True).split()
    assert tuple(map(int,data[:-1]))==node
    print('K L K0 L0 J E aspect',*node,'D M T H',D,M,T,H,'potential',data[-1])
    return F(data[-1])
def g(x):
    return x*(1-x)
def report(value):
    print('upper',value,'ceiling /1e12',up(value*10**12),'margin',B-value)
    assert value<F('.04361')
old=runpy.run_path(str(base/'e6-next/delayed/verify.py'))
runpy.run_path(str(base/'e6-chain/regression.py'))['delayed']()
h0,sig=old['H'],old['SIGMA']
for cell,A,mu in old['DATA']:
    a,m,c=map(F,(A,mu,'.23'))
    b,z=1-a,g(a)
    w=(z-h0-b*m)/(c-m)
    u=((b-w)*m)**2/(z-h0-sig-w*c*c-(b-w)*m*m-c*w*w-2*w*(b-w)*m)
    R=w+(b-w)*m/u
    vals=(R/b,c/a,w/b,m/a,u/a,w/b)
    assert 0<m<u<c<a and 0<w<R<b
    print('focused',cell,'caps for realization',*vals)
    caps=[up(x*S)+100 for x in vals]
    eps=F('.0005')
    lo,hi=a-eps,a+eps
    assert (lo-F('.5'))*(hi-F('.5'))>0
    Z0,Z1=sorted([g(lo),g(hi)])
    hl,hu=F('.24007'),F('.24013')
    D=int(S*(1-hu/Z0))
    M=500*up(2000*(1-hl/Z1))
    assert 0<F(D,S)<=1-hu/Z0<=1-hl/Z1<=F(M,S)
    v=bound(a,D,M,caps)
    change=max(hi/(1-hi)-a/b,(1-lo)/lo-b/a)/2
    print('aspect interval',lo,hi,'weight correction',change)
    assert v>0
    report(hu*(Z1-hu/2)+Z1**2*(v+change))
a=F('.42')
v=bound(a,160000,160000,[180000,160000,180000,160000,0,0],1400,4000)
value=g(a)**2*((1-F('.16')**2)/2+v)
report(value)
assert value<F('.041377')
