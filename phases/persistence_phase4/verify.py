"""Independent integer certificate for explicit infinite counterexample families.
Run python verify.py. No third-party packages required.
"""
from math import comb
from itertools import combinations
from pathlib import Path
import csv

def block_suffix(p,q,j,d):
    # clique sizes small-side i and large-side i+d after initial phase
    assert 1<=j<=p and j+d<=q and q-p==d
    a=b=1; val=(p-1)*(q-1)
    def grow_a(target):
        nonlocal a,val
        while a<target:
            val+=a*(p-a-1)*(q-b);a+=1
    def grow_b(target):
        nonlocal b,val
        while b<target:
            val+=b*(p-a)*(q-b-1);b+=1
    grow_b(j+d);grow_a(j)
    for i in range(j+1,p+1):grow_b(i+d);grow_a(i)
    assert (a,b)==(p,q)
    return val

def optimal_suffix(p,q):
    # independently use edge-by-edge grid, not block recurrence
    def weights(p):
        k=1;out=[]
        for i in range(comb(p,2)+1):
            while comb(k,2)<i:k+=1
            out.append(p-k)
        return out
    A,B=weights(p),weights(q);dp=[0]*len(B)
    for i,a in enumerate(A):
        for j,b in enumerate(B):
            dp[j]=a*b+max(dp[j] if i else 0,dp[j-1] if j else 0)
    return dp[-1]

def even_gap(m):
    t,r=divmod(m,4)
    return [(27*t**3-50*t*t+17*t-2)//2,t*(27*t*t-29*t-4)//2,(27*t**3-8*t*t-15*t-2)//2,(27*t**3+13*t*t-16*t-6)//2][r]

def odd_gap(m):
    t,r=divmod(m,4)
    return [(27*t**3-56*t*t-17*t+10)//2,(27*t**3-35*t*t-46*t+4)//2,(27*t**3-17*t*t-44*t-10)//2,(27*t**3+4*t*t-51*t-22)//2][r]

def order(n,unbalanced=False):
    m=n//2;A=[];B=[];seq=[]
    def add(v,u):seq.append(tuple(sorted((v,u))))
    # Build balanced prefix on first n-1 (even) or n-2 (odd) vertices.
    for v in range(1,(2*m-1)+1):
        target,other=(A,B) if v%2 else (B,A)
        for u in other:add(v,u)
        target.append(v)
    for v in range(2*m,n+1):
        if unbalanced:target,other=A,B
        else:target,other=(A,B) if v%2 else (B,A)
        for u in other:add(v,u)
        target.append(v)
    A,B=sorted([A,B],key=len);p,q=len(A),len(B)
    j=(3*m-1)//4 if not n%2 else (3*m+5)//4-1
    d=q-p;a=b=1
    def grow(V,old,new):
        for k in range(old,new):
            for u in V[:k]:add(V[k],u)
        return new
    b=grow(B,b,j+d);a=grow(A,a,j)
    for i in range(j+1,p+1):b=grow(B,b,i+d);a=grow(A,a,i)
    assert len(seq)==comb(n,2) and set(seq)==set(combinations(range(1,n+1),2))
    return seq,p*q,A,B

def profile(n,unbalanced=False):
    seq,cut,A,B=order(n,unbalanced);E=set();out=[0]
    def components(V):
        left=set(V);c=0
        while left:
            c+=1;stack=[left.pop()]
            while stack:
                x=stack.pop();near={y for y in left if tuple(sorted((x,y))) in E};left-=near;stack.extend(near)
        return c
    for step,e in enumerate(seq,1):
        E.add(e)
        out.append(step-n+components(range(1,n+1)) if step<=cut else (components(A)-1)*(components(B)-1))
    return out

def main():
    rows=[]
    for n in range(12,102):
        m=n//2;odd=n%2;j=(3*m-1)//4 if not odd else (3*m+5)//4-1
        p,q=m,m+odd
        B=block_suffix(p,q,j,odd);U=block_suffix(p-1,q+1,j,odd+2)
        prefix_loss=2*m*m-2*m-2 if odd else m*(m-2)
        delta=U-B-prefix_loss
        assert delta==(odd_gap(m) if odd else even_gap(m)),(n,delta)
        assert B==optimal_suffix(p,q),(n,B)
        if not odd or n>=21:assert delta>0
        if n<=32:
            b,u=profile(n),profile(n,True);assert sum(u)-sum(b)==delta,(n,sum(u)-sum(b),delta)
            assert sum(b[p*q:])==B and sum(u[(p-1)*(q+1):])==U
        rows.append((n,p,q,B,U,prefix_loss,delta,n<=32))
    with (Path(__file__).parent/'results.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['n','balanced_p','balanced_q','balanced_suffix','explicit_unbalanced_suffix','prefix_loss','gain','explicit_edge_order_checked']);w.writerows(rows)
    print('Verified 90 sizes n=12..101; explicit edge order checked n=12..32.')
    print('n, gain:',[(r[0],r[-2]) for r in rows[:21]])
if __name__=='__main__':main()
