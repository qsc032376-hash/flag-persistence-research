from fractions import Fraction
from math import comb
from itertools import product
import csv
from pathlib import Path

def smooth(p):
    if p==1:return []
    k=max(range(1,p),key=lambda k:(Fraction((k+1)*(3*p-2*k-4),6),k))
    f=[i*(p-i-1) for i in range(1,p)]
    return [Fraction(sum(f[:k]),k)]*k+f[k:]

def suffix_merge(p,q):
    return (p-1)*(q-1)+sum(max(a,b) for a,b in product(smooth(p),smooth(q)))

def suffix_grid(p,q):
    def weights(p):
        k=1; w=[]
        for e in range(comb(p,2)+1):
            while comb(k,2)<e:k+=1
            w.append(p-k)
        return w
    A,B=weights(p),weights(q); D=[0]*len(B)
    for i,a in enumerate(A):
        for j,b in enumerate(B):D[j]=a*b+max(D[j] if i else 0,D[j-1] if j else 0)
    return D[-1]

def prefix(p,q):
    n=p+q
    cap=[max(a*(s-a) for a in range(max(0,s-q),min(s,p)+1)) for s in range(2,n+1)]
    s=2;v=0
    for e in range(1,p*q+1):
        while cap[s-2]<e:s+=1
        v+=e-s+1
    return v

def main():
    count=0
    for n in range(2,41):
        for p in range(1,n//2+1):
            q=n-p;assert suffix_merge(p,q)==suffix_grid(p,q),(p,q);count+=1
    print('Exact rational merge vs full edge grid:',count,'partitions (n=2..40)')
    rows={int(row['n']):row for row in csv.DictReader(open(Path(__file__).parent/'results.csv'))}
    for n in range(4,41):
        best=max(prefix(p,n-p)+suffix_merge(p,n-p)-(p-1)*(n-p-1) for p in range(1,n//2+1))
        assert best==int(rows[n]['best']),(n,best)
    print('Independent maxima match C++ n=4..40')
if __name__=='__main__':main()
