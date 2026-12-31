"""L33–35. Small negative controls, independent of any certificate search."""
from fractions import Fraction as Q
from pathlib import Path
from itertools import combinations
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from five_class_certificate import cells, TABLE, data, S, INF, trim, ceil, sret, extra, bill

if not __debug__:
    raise RuntimeError("enable assertions")


def window(first,second):
    a,b,A,B,R=first
    x,y,X,Y,H=second
    return (a<=x and b<=y and A<=X and B<=Y and (a<x or A==X)
            and (b<y or B==Y) and H<=R)


def moments(pairs,side):
    d=[Q(sum(x[side]==j for x in pairs),5) for j in range(5)]
    return sum(x*x for x in d)/5,[sum(x>Q(i,5) for x in d) for i in range(6)]


def controls():
    p,x,y=map(Q,('.5125','.1435','.492'))
    assert p*p==x*x+y*y
    Z=set()
    assert not window((0,p*p,Z,Z,Z),(x*x,y*y,Z,Z,Z))
    A,B,C=[set(range(i,i+4)) for i in (0,43,47)]
    assert not window((0,6,Z,B,Z),(6,6,A,C,Z))
    assert window((0,6,Z,B,Z),(6,6,A,B,Z))
    print("L33 rejected clock reversal and idle support swap, accepted unchanged support")
    holes={(0,0),(0,1),(1,2),(3,3),(4,3)}
    for i in range(len(holes)+1):
        for subset in combinations(holes,i):
            d=Q(len(holes)-i,25)
            for side in (0,1):
                p,v=moments(holes,side)
                q,w=moments(subset,side)
                assert d*d<=p-q<=2*Q(2,5)*d
                assert all(b<=a for a,b in zip(v,w))
    H={(i,i) for i in range(4)}
    for X in [{(0,0),(4,4)},{(i,(i+1)%4) for i in range(4)}]:
        assert all(moments(X,k)[0]<=moments(H,k)[0] for k in (0,1))
        assert not window((0,0,Z,Z,H),(0,0,Z,Z,X))
    print("L34 checked 32 nested subsets on both sides, rejected 2 hole replacements")


def layers():
    # For all small labelled internal graphs, the top x retreat must fit.
    n=5
    edges=list(combinations(range(n),2))
    count=0
    for m in range(len(edges)+1):
        for graph in combinations(edges,m):
            deg=[sum(i in edge for edge in graph) for i in range(n)]
            for xi in range(10*n+1):
                if xi*xi>200*m:
                    break
                for d in (1,2,3):
                    w=sum(q>d for q in deg)
                    assert sret(xi,10*d,10*n)>=max(0,xi-10*w)*S
                    count+=1
    for _,(params,_,_) in TABLE.items():
        n,F,k,l,a,A,d,D,ka,lb,ea,eb=params
        for i in (0,n//4,3*n//4,n-1):
            ret,cost=data(i,k,l,ka,lb,ea,eb,n)
            for v in (0,k,n):
                by_layer=sum(r*(min(h,v)-(min(v,ret[j+1][1]) if j+1<len(ret) else 0))
                             for j,(_,h,r) in enumerate(ret))
                assert cost(v)==by_layer>=0
            assert bill(ret,i,n,k-1,1)==INF
            assert bill(ret,i,n,k,1)==cost(n)
        X,Y,Z=cells(n-1,0,*params)
        assert min(X)<0 and max(Z)<0
        assert extra(0,0,A,10000-A,n)>0 and extra(0,n-1,A,10000-A,n)==0
    print("L35 labelled retreat inequalities",count,"and profile endpoints PASS")
    assert trim(0,10,200)==INF and (trim(7,12,100)-1)*7<193*S<=trim(7,12,100)*7
    for r in (-1,1):
        assert 3*(ceil(r,3)-1)<r<=3*ceil(r,3)
    slopes=[-11,-8,-3,-7]
    assert any(max(slopes)-1<x for x in slopes)
    assert max(slopes)<0
    print("L35 negative edge, full tail endpoints and outward ceiling controls PASS")


if __name__=='__main__':
    controls()
    layers()
