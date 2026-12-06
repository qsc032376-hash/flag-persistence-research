"""Exact arithmetic certificates for Phase VII. Standard library only."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb
from pathlib import Path
import csv

D=Q(3,100000); eta=Q(7,1000); C=Q(506,1000)
a=Q(339,1000); b=Q(341,1000)
assert (C-Q(1,2))**2>D
R2=2*(a-Q(1,4)-eta)
r0=Q(404,1000); s0=Q(286,1000)
assert r0**2<R2 and 2*s0**2<R2 and R2>0
bound=max(C*(C-r0),(C-s0)**2)+4*D*C/eta+D
assert bound<Q(61,1000)
u=Q(9,4); tw=(u**4-u*u+2*u)/(2*(1+u*u)**2); ew=u/(1+u*u)**2
assert tw>b and ew>Q(61,1000)
gap1=D*D/2; gap2=(b-a)*(ew-Q(61,1000)); assert gap2>gap1
print('near-balanced upper:',bound, float(bound))
print('static witness:',tw,ew,float(ew))
print('area gaps:',gap1,gap2, 'guaranteed:',min(gap1,gap2))

# Rational right/left Riemann sums at a fixed feasible ratio, using
# the exact Phase V restricted formula. Profiles are nonincreasing.
def riemann(p,q,N,right):
    assert N%4==0
    def h(i): return 3*N*N//16 if 4*i<=3*N else i*(N-i)
    I=range(1,N+1) if right else range(N)
    A=[p*p*h(i) for i in I]; B=[q*q*h(i) for i in I]
    j=0; pref=0; result=0
    for v in A:
        while j<N and B[j]>=v:
            pref+=B[j];j+=1
        result+=pref+(N-j)*v
    n=p+q
    return Q(p*p*q*q,2*n**4)+Q(p*q*result,n**4*N**4)

p,q,N=432584,567416,100000
lo=riemann(p,q,N,True); hi=riemann(p,q,N,False)
assert lo<=hi and lo>Q(437272,10000000)
print('restricted F(x) bracket:',float(lo),float(hi))
print('exact lower:',lo,'exact upper at this x:',hi)

# Independent finite test of nontriangular-edge normal form and lifetime formula.
def solve(n):
    E=list(combinations(range(n),2)); m=len(E); ix={e:i for i,e in enumerate(E)}
    triangles=[sum(1<<ix[e] for e in combinations(t,2)) for t in combinations(range(n),3)]
    size=1<<m; neg=-10**9
    dp=[neg]*size; pre=[neg]*size; post=[neg]*size; pred=[0]*size
    dp[0]=pre[0]=0
    for g in range(1,size):
        covered=0
        for t in triangles:
            if t&g==t:covered|=t
        val=(g&~covered).bit_count()
        a=g
        while a:
            bit=a&-a;a-=bit;h=g^bit
            if dp[h]+val>dp[g]:dp[g]=dp[h]+val;pred[g]=bit
            if bit&covered:post[g]=max(post[g],max(pre[h],post[h])+val)
            else:pre[g]=max(pre[g],pre[h]+val)
    assert dp[-1]==max(pre[-1],post[-1])
    g=size-1;order=[]
    while g:
        bit=pred[g];order.append(bit.bit_length()-1);g^=bit
    birth={e:i+1 for i,e in enumerate(reversed(order))}
    death={e:m+1 for e in birth}
    for t in triangles:
        es=[i for i in range(m) if t>>i&1]; k=max(birth[i] for i in es)
        for i in es:death[i]=min(death[i],k)
    assert sum(death[i]-birth[i] for i in birth)==dp[-1]
    return n,size,dp[-1],max(pre[-1],post[-1])

with Path(__file__).with_name('results.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['n','labeled_states','max_nontriangular_area','normal_form_max'])
    for n in range(3,7):
        row=solve(n);w.writerow(row);print(row)
