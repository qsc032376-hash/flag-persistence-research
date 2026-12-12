"""Independent full-schedule check. Standard library Python 3."""
from itertools import combinations
from math import comb
if not __debug__: raise RuntimeError("Use Python without -O")
def check(n):
    k=n-4
    H=[(0,3),(1,2),(2,3)]+[(a,i) for i in range(4,n) for a in [0,1]]
    J=[0]*n
    def put(a,b):
        assert a!=b and J[a]&(1<<b)==0
        J[a]|=1<<b; J[b]|=1<<a
    for a,b in H: put(a,b)
    assert not any(J[a]&J[b] for a,b in H)
    order=[(0,2),(1,3)]
    for i in range(4,n):
        order.extend([(2,i),(3,i)])
        order.extend((j,i) for j in range(4,i))
    order.append((0,1))
    h,m=len(H),len(order)
    assert h+m==comb(n,2)
    credit=comb(h+1,2)
    active=H
    deaths=[]
    for t,(u,v) in enumerate(order):
        put(u,v)
        nxt=[(a,b) for a,b in active if not J[a]&J[b]]
        deaths.extend([t]*(len(active)-len(nxt)))
        credit+=len(nxt)
        active=nxt
    assert not active and all(x.bit_count()==n-1 for x in J)
    assert deaths==[0,0,1]+[comb(i-1,2)+2*i for i in range(1,k+1) for _ in range(2)]
    assert credit*3==(n-3)*(n*n+5)
    print(n,h,m,credit)
for n in [5,6,7,8,9,10,12,20,30,50,70,100,200,300]:check(n)
