"""Unconditional support-cap bounds. Optional --full reruns all 21 PR9 integer grids."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import re, subprocess, sys, tempfile
assert __debug__
base=Path(__file__).resolve().parent
for filename,digest in [('aspect.cpp','1fcb28520cf1f0e4bb49fd76f6151eccb032ea2ae9a38bd3b2db3179b8a27475'),('focused_cap.cpp','30a522b6a8c71cd096ee4ce5c7e12d229c35c530ee6a15570943b93e5b7a711d')]:
    assert sha256((base/filename).read_bytes()).hexdigest()==digest
nodes=[450000,454100,460000,470000,480000,500000]
caps=[120000,163000,177000,190000,200000,200000]
bands=[(0,40000),(40000,80000),(80000,200000)]
weights=[
[21358590,21148246,20833664,20345330,20110944,19272961],
[21302299,21157614,20871288,20404209,20204250,19371898],
[20754901,21009714,20835470,20488913,20376680,19574320]]
cases=[(a,k,l,r,w) for (l,r),ws in zip(bands,weights) for a,k,w in zip(nodes,caps,ws)]
tight_nodes=[469000,480000,500000]
tight_weights=[20117099,19488907,18521201]
cases.extend((a,120000,0,40000,w) for a,w in zip(tight_nodes,tight_weights))
if '--full' in sys.argv:
    with tempfile.TemporaryDirectory() as td:
        exe=Path(td)/'support'
        subprocess.run(['c++','-std=c++17','-O3',str(base/'aspect.cpp'),'-o',str(exe)],check=True)
        inp=''.join(f'{a} {k} {l} {r}\n' for a,k,l,r,w in cases)
        out=subprocess.run([str(exe)],input=inp,capture_output=True,text=True,check=True).stdout
        vals=list(map(int,re.findall(r'ceiling in 1e-8 units (\d+)',out)))
        assert vals==[t[-1] for t in cases],vals
        print('21 integer grids reproduced')
else: print('Checking interpolation on recorded grid ceilings. Use --full for the integer grids.')
N=10**6
def gridmax(ns,ws,d):
    s=[F(a,N) for a in ns]
    u=[(a*(1-a))**2*((1-F(d,N)**2)/2+F(w,10**8)) for a,w in zip(s,ws)]
    vals=[]
    for l,r,x,y in zip(s,s[1:],u,u[1:]):
        c=F(7,20)*(r-l)**2
        t=max(0,min(1,(y-x+c)/(2*c)))
        vals.append((1-t)*x+t*y+c*t*(1-t))
    return vals
g=[gridmax(nodes,w,l) for (l,r),w in zip(bands,weights)]
limits=['.043722','.043722','.043707','.043688','.043688']
def ceil12(x): return -((-x*10**12)//1)
for i,lim in enumerate(limits):
    m=max(max(v[i:]) for v in g)
    print('a>=',nodes[i],'cap<=',caps[i],': upper in 1e-12 units',ceil12(m))
    assert m<F(lim)
b=max(gridmax(tight_nodes,tight_weights,0))
assert b<F('.04348693')
print('Narrow support upper in 1e-12 units',ceil12(b))
# Exact Focus pair. The equation for c is equivalent to the stated second moment.
h,x,y,sig=map(F,['.2401','.42','.475','.007606368'])
e=1-x-y
t=(h-x*y)/2
g=t*t/(e*(h-sig-x*(y+t/x)**2-y*(x+t/y)**2))
cl,ch=F('.46999'),F('.47001')
assert 0<cl<ch<F(1,2) and cl*(1-cl)<g<ch*(1-ch)
assert t<e*cl*x
al=x+e*cl
assert F('.469')<al<x+e*(1-cl)<F('.5')
assert e*(1-cl)<F('.12')*al
delta=al*(1-al)-e*e/4-h
assert delta>F('.006')
assert 1-h/F('.25')<F('.04')
assert b-delta**2/2<F('.04347')
print('Both exact Focus collisions: q upper in 1e-12 units',ceil12(b-delta**2/2))
