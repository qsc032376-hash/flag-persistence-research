"""Fixed rank grids, with separate primal merge and dual checks. No floats."""
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError('enable assertions')

def bins(values):
    total=sum(values)
    for j,p in enumerate(values):
        total-=p
        yield (6*j+3)*total+(3*j+1)*p,p

def pools(values):
    stack=[]
    for j,(s,w) in enumerate(bins(values)):
        left=j
        while stack and stack[-1][2]*w <= s*stack[-1][3]:
            left,_,t,v=stack.pop()
            s+=t
            w+=v
        stack.append((left,j+1,s,w))
    return stack

def dual(values,groups):
    # Independent check of prefix domination, exact total on each pool.
    j=0
    previous=None
    terms=iter(bins(values))
    for start,end,S,W in groups:
        assert j==start<end<=len(values) and W>0
        if previous:
            t,v=previous
            assert t*W>S*v
        s=w=0
        while j<end:
            x,y=next(terms)
            assert y>0
            s+=x
            w+=y
            j+=1
            assert s*W<=S*w
        assert (s,w)==(S,W)
        previous=S,W
    assert j==len(values)

def check(A,B):
    X,Y=pools(A),pools(B)
    dual(A,X)
    dual(B,Y)
    # Sum integrated dual maxima by blocks of A. B with larger priority
    # earns its numerator; all later B earn A's numerator times their weight.
    upper=spent=idx=0
    remaining=sum(B)
    for _,_,s,w in X:
        while idx<len(Y) and Y[idx][2]*w>s*Y[idx][3]:
            spent+=Y[idx][2]
            remaining-=Y[idx][3]
            idx+=1
        upper+=spent*w+remaining*s
    # Replay a feasible merge by charging each individual mesh interval.
    chunks=[*map(list,(X,Y))]
    terms=list(map(lambda vs: list(bins(vs)),(A,B)))
    left=[sum(A),sum(B)]
    pos=[0,0]
    lower=0
    while pos[0]<len(X) or pos[1]<len(Y):
        if pos[0]==len(X):
            side=1
        elif pos[1]==len(Y):
            side=0
        else:
            _,_,x,y=X[pos[0]]
            _,_,s,w=Y[pos[1]]
            side=int(x*w<s*y)
        start,end,_,_=chunks[side][pos[side]]
        for j in range(start,end):
            cost,mass=terms[side][j]
            lower+=cost*left[1-side]
            left[side]-=mass
        pos[side]+=1
    assert left==[0,0] and lower==upper
    return lower,len(X),len(Y)

def grid(n):
    assert n%100==0
    A=[82]*(21*n//100)+[86]*(21*n//100)
    B=[100]*(58*n//100)
    value,x,y=check(A,B)
    p,q=F(sum(A),100*n),F(sum(B),100*n)
    a,b=F(len(A),n),F(len(B),n)
    h=p*q
    assert h==F(12789,62500)
    lower=h*a*b-h*h/2+F(value,6*100**2*n**4)
    upper=lower+(a*q+b*p)/(8*n*n)
    print('N, pools',n,x,y,'interval',lower,upper)
    print('outward 1e-14',lower*10**14//1,-(-upper*10**14//1))
    assert upper<F('.040971')
    return lower,upper

if __name__=='__main__':
    old=grid(1000)
    new=grid(200000)
    assert old[0]<=new[0]<=new[1]<=old[1] and new[1]-new[0]<F('1.5e-12')
    # Constant p=q=1: the balanced biclique value is 1051/24576.
    val,x,y=check([100]*400,[100]*400)
    assert F(1,32)+F(val,6*100**2*800**4)<=F(1051,24576)
    assert F(1051,24576)<=F(1,32)+F(val,6*100**2*800**4)+F(1,16*800**2)
    print('PASS exact ordered merge, balanced check')
