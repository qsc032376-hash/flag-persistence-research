"""H11 universal annulus cutoff by an affine supporting inequality."""
from fractions import Fraction as F
if not __debug__:
    raise RuntimeError('enable assertions')
a,A=F('.432584'),F('.432585')
b,B=1-A,1-a
H=F('.1997')
d=F('.835')
assert (F('.725')-F('.5'))**2 > F('.25')-H
assert 2*d*b>F(".5")
N=20000
best=(-1,)
for left,right,kind in [(0,A,0),(a,B,1),(b,1,2)]:
    for j in range(N):
        l,r=max(left,F(j,N)),min(right,F(j+1,N))
        if l>r: continue
        L=l*l-d*(r-2*H)
        if L>min(H,F('.725')*r,r*(1-l)):
            continue
        assert L>0
        choices=[]
        if kind>=1:
            assert 2*d*(a if kind==1 else b)/r>=1
            choices.append((a if kind==1 else b)*L/r)
        if kind<=1:
            w=(b if kind==0 else a)/(1-l)
            W=min(1,(B if kind==0 else A)/(1-r))
            assert F('.5')<w<=W
            assert w*(1+(2*w-1)*(2*d-1))>=1
            choices.append(w*L+2*W*(1-W)*(H-L))
        best=max(best,(H+A*(1-A)-2*max(choices),kind,j))
print('upper',best[0],'orientation',best[1],'index',best[2])
print('ceiling 1e-9',-(-best[0]*10**9//1))
assert best[0]<F('.152176')
