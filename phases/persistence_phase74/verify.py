from fractions import Fraction as F
from random import Random
from math import comb
import csv
from pathlib import Path
R=Random(7401)
ROOT=Path(__file__).parent

def g(s):
    l=max(1,3*s//4-1)
    a=[i*(s-i-1) for i in range(1,s)]
    return [F(sum(a[:l]),l)]*l+[F(x) for x in a[l:]]

def late(p,q,r,steps,u,v,x,y):
    # virtual one-vertex activations, with the first virtual rank weight zero.
    K=y; P=p-x; Q=q-y; assert P>=Q and K>r
    S=r*(r+1)//2; H=(S+K-r-1)//(K-r)
    E=r*p*q+(2*r+1)*q*S+r*r*p*(H+1)
    gain=loss=good=bad=0; badA=[]; badB=[]; stack=[]
    # Pair-level accounting, independent of aggregate bound.
    debts=[[0]*q for _ in range(p)]
    # Track the B ranks seen at each bad A block, for inversion sum.
    pairs=[]
    for side in steps:
        # add early connections in activation order; arbitrary monotone increments
        if R.random()<.35:u=R.randint(u,p)
        if R.random()<.35:v=R.randint(v,q)
        P,Q=p-x,q-y; a,b=u-x,v-y
        if side==0:
            badstep=P-1<Q; ell=x; X,Y=x+1,y
        else:
            badstep=P<Q; ell=y; X,Y=x,y+1
        Wdrop=Q if side==0 else P
        z=r*Wdrop*(a+b-P); gain+=z
        if badstep:
            bad+=z
            if side==0:
                badA.append(Q); stack.append(Q); pairs.append((x,Q))
            else:
                badB.append(Q); assert stack and stack.pop()>=Q
        else:
            assert z<=r*a*b
            good+=z
        U,V=max(u,X),max(v,Y)
        L=ell*(U-X)*(V-Y);loss+=L
        # direct per-pair sum of good-step majorant (including all steps for upper bound)
        for i in range(x,u):
            for j in range(y,v):
                debts[i][j]+=r
                if i>=X and j>=Y:debts[i][j]-=ell
        x,y,u,v=X,Y,U,V
    assert x==p and y==q
    pairupper=sum(max(0,z) for row in debts for z in row)
    assert good-loss<=pairupper<=E,(p,q,r,pairupper,E)
    assert bad<=2*r*sum(z*z for z in badA)
    assert gain-loss<=E+2*r*sum(z*z for z in badA)
    return gain-loss,E,sum(z*z for z in badA),pairupper

def path_case(p,q,r):
    K=2*q//3-2; x=R.randrange(min(4,p-q+K+1)); y=K
    # virtual path; if x==1, this is still a valid relaxed virtual path
    u=R.randint(x,p);v=R.randint(y,q)
    steps=[0]*(p-x)+[1]*(q-y);R.shuffle(steps)
    return late(p,q,r,steps,u,v,x,y)

# exact profile comparison on a grid of rational remaining masses
# H_s(R) in units q^2, q=1, p in [.74,.78].
def prof(s,z):return F(3,16)*s*s if z>=s/4 else (s-z)*z
profile=0
for p in [F(i,1000) for i in range(740,781)]:
    for Q in [F(i,300) for i in range(1,101)]:
        for frac in [F(9,10),F(19,20),F(1)]:
            z=frac*Q
            assert prof(F(1),z)-(p-Q)*Q>=F(3,100)*Q
            profile+=1

# Exact small-class endpoint counting. Enumerate every matching on 4 vertices.
def count(p,q,c,d,e):
    sizes=[p,q,c,d,e]; cls=[i for i,s in enumerate(sizes) for _ in range(s)]
    from itertools import combinations
    def old(i,j):return (cls[i]-cls[j])%5 in (1,4)
    pref=potential=0
    for i,j,k,l in combinations(range(len(cls)),4):
        if sum(cls[v]>=2 for v in (i,j,k,l))!=2:continue
        for (a,b),(x,y) in [((i,j),(k,l)),((i,k),(j,l)),((i,l),(j,k))]:
            pref+=old(a,b) and old(x,y)
            potential+=old(a,b) or old(x,y)
    m=p+q; h=p*q;r=c+d+e
    prefix=comb(c,2)*q*(q-1)+comb(e,2)*p*(p-1)+c*e*p*q+h*(c*d+d*e)
    # small-small plus core-core matching
    cap=comb(r,2)*h+(c*d+d*e)*(comb(p,2)+comb(q,2))
    # two small-core edges, at least one prefix
    for i,j in combinations(range(r),2):
        deg=[q]*c+[0]*d+[p]*e
        common=deg[i] if ((i<c and j<c) or (i>=c+d and j>=c+d)) else 0
        cap+=(deg[i]+deg[j])*(m-1)-deg[i]*deg[j]+common
    assert pref==prefix and potential==cap,(sizes,pref,prefix,potential,cap)
    return pref,cap

rows=[]
for _ in range(700):
    q=R.randint(24,100);p=round(.762*q);r=R.randint(1,max(1,q//12))
    z,E,A,pair=path_case(p,q,r);rows.append((p,q,r,z,E,A,pair))
# Structured long short-A runs with many early B connections, plus random late paths.
for q in [60,100,160,240]:
    p=round(.762*q);K=2*q//3-2
    for r in [1,2,4,8]:
        for k in [0,min(2*r,p),min(4*r,p),p]:
            steps=[0]*k+[1]*(q-K)+[0]*(p-k)
            z,E,A,pair=late(p,q,r,steps,p,q,0,K);rows.append((p,q,r,z,E,A,pair))
with open(ROOT/'late_tests.csv','w') as f:
    w=csv.writer(f);w.writerow(['p','q','r','late_gain_minus_loss','good_bound','bad_A_sum_Q2','positive_pair_debt']);w.writerows(rows)
for _ in range(300):count(*(R.randint(1,4) for i in range(5)))
# symmetric coefficient bound, alpha bracket, exact rational
for a in [F(i,1000000) for i in range(432000,433001)]:
    assert 2+F(11,2)*a*(1-a)-F(3,2)*a < F(27,10)+F(1,100)
print('late interval and bad-region tests:',len(rows))
print('rational profile gap tests:',profile)
print('exact two-small matching count tests: 300')
print('quadratic coefficient rational grid tests: 1001')
print('All assertions passed.')
a0,a1=F(432,1000),F(433,1000);b0,b1=1-a1,1-a0
assert F(11,2)*(1-2*a0)-F(3,2)<0
assert 2+F(11,2)*a0*(1-a0)-F(3,2)*a0-F(9,20)<F(226,100)
assert F(1,2)+5*a0*b0+a0*a0/2+F(15,16)*b0*b0>F(21,10)
assert F(3,2)*(a1*a1+b1*b1+a1)+F(9,20)<F(187,100)
print('Exact endpoint bounds for 2.26, 2.1, and 1.87 passed.')
