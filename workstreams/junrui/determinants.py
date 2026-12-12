"""Check the sparse determinant identity and exceptional-row Laplace bounds."""
from itertools import product,combinations
from math import comb
from random import Random
from verify import rank

def determinant(rows):
    # Fraction-free Bareiss elimination with exact divisibility checks.
    a=[list(row) for row in rows]
    if not a:
        return 1
    sign=prev=1
    n=len(a)
    for j in range(n-1):
        t=next((i for i in range(j,n) if a[i][j]),None)
        if t is None:
            return 0
        if t!=j:
            a[t],a[j]=a[j],a[t]
            sign=-sign
        pivot=a[j][j]
        for i in range(j+1,n):
            for k in range(j+1,n):
                z=a[i][k]*pivot-a[i][j]*a[j][k]
                assert z%prev==0
                a[i][k]=z//prev
        prev=pivot
    return sign*a[-1][-1]

def sparse(n):
    return [col for col in product((-1,0,1),repeat=n) if sum(map(abs,col))<=2]

def test(n,j,cols):
    assert len(cols)==n and all(len(c)==n for c in cols)
    D=abs(determinant(cols))
    if not D:
        return False
    g=n-rank(cols,2)
    norm2=max(sum(x*x for x in c) for c in cols)
    assert D%(2**g)==0
    if j==0:
        assert D==2**g
    acc=0
    for take in combinations(range(n),j):
        first=[cols[i][:j] for i in take]
        other=[cols[i][j:] for i in range(n) if i not in take]
        d=abs(determinant(other))
        if d:
            assert d==2**(n-j-rank(other,2)) and d<=2**(g+j)
        acc+=abs(determinant(first))*d
    assert D<=acc
    assert acc**2<=comb(n,j)**2*norm2**j*4**(g+j)
    return True

if __name__=='__main__':
    assert __debug__
    for n in range(1,4):
        C=sparse(n)
        print('n,all,nonsingular',n,len(C)**n,sum(test(n,0,A) for A in product(C,repeat=n)))
    rng=Random(1415)
    count=0
    for n in range(2,10):
        for j in range(1,min(n,3)+1):
            C=sparse(n-j)
            for _ in range(100):
                A=[tuple(rng.randint(-4,4) for _ in range(j))+rng.choice(C) for _ in range(n)]
                count+=test(n,j,A)
    print('nonsingular exceptional-row cases',count)
    print('PASS')
