from itertools import combinations, permutations
from fractions import Fraction as F
from math import comb, isqrt
from random import Random
from collections import Counter
from pathlib import Path
import csv
R=Random(7515)
ROOT=Path(__file__).parent

def pairs(n): return list(combinations(range(n),2))
def ed(a,b): return (min(a,b),max(a,b))
def score(n,pre,suf,labels):
    # Disjoint successful pairs, classified by sorted multiset of small endpoints.
    # Also distinguish two-small/core-core versus small-core/small-core.
    G=set(pre); live=set(pre); out=Counter(); success=set()
    def record(e,f):
        if set(e)&set(f):return
        k=tuple(sorted(labels[v] for v in e+f if labels[v]>=2))
        kind='small_small' if any(all(labels[v]>=2 for v in z) for z in (e,f)) else 'other'
        out[k,kind]+=1
        success.add(tuple(sorted((e,f))))
    for e,f in combinations(pre,2): record(e,f)
    for e in suf:
        assert e not in G
        G.add(e)
        live={f for f in live if not any(ed(f[0],v) in G and ed(f[1],v) in G for v in range(n) if v not in f)}
        for f in live:record(e,f)
    return out,success

# Exact 5-vertex maxima. No graph libraries, no floating point.
rows=[]
for typ in [(0,0),(0,1),(1,1)]:
    lab=typ+(2,3,4); es=pairs(5)
    pre=[e for e in es if (lab[e[0]]-lab[e[1]])%5 in (1,4)]
    suf=[e for e in es if e not in pre]; hist=Counter()
    for order in permutations(suf):
        C,_=score(5,pre,order,lab)
        hist[sum(v for (k,_),v in C.items() if len(k)==2)]+=1
    assert max(hist)==(5 if typ==(0,1) else 4)
    rows.append((*typ,sum(hist.values()),max(hist),str(dict(sorted(hist.items())))))
with open(ROOT/'five_vertex.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['core1','core2','orders','max','hist']);w.writerows(rows)
print('Five-vertex orders:',sum(x[2] for x in rows),'maxima:',[x[3] for x in rows])

# Random full orders; verify AB cross, exclusivity of CE directions,
# and same-side CD/DE matching constraints directly.
local_checks=0
for trial in range(240):
    sizes=[R.randint(1,4),R.randint(1,4)]+[R.randint(1,3)]*3
    lab=tuple(v for v,k in enumerate(sizes) for _ in range(k)); n=len(lab)
    pre=[e for e in pairs(n) if (lab[e[0]]-lab[e[1]])%5 in (1,4)]
    suf=[e for e in pairs(n) if e not in pre];R.shuffle(suf)
    C,P=score(n,pre,suf,lab)
    classes=[[i for i,x in enumerate(lab) if x==k] for k in range(5)]
    A,B,CC,D,E=classes
    for a in A:
      for b in B:
       for c in CC:
        for d in D:
         for e in E:
          V={a,b,c,d,e}
          assert sum(set(x+y)<=V and sum(lab[v]>=2 for v in x+y)==2 for x,y in P)<=5
          local_checks+=1
    for c in CC:
      for e in E:
        aa=sum(tuple(sorted((ed(c,a),ed(e,b)))) in P for a in A for b in A if a!=b)
        bb=sum(tuple(sorted((ed(e,a),ed(c,b)))) in P for a in B for b in B if a!=b)
        assert aa==0 or bb==0
        local_checks+=1
    for S,T,V in [(CC,D,B),(E,D,A)]:
      for z in S:
       for w in T:
        for a,b in combinations(V,2):
          assert sum(tuple(sorted((ed(z,i),ed(w,j)))) in P for i,j in [(a,b),(b,a)])<=1
          local_checks+=1
print('Random full-graph local constraints:',local_checks)

# Charge every CE double success to an effectively touched but internally
# untouched endpoint at the later connection event, in actual graph orders.
charges=0; double_pairs=0
for trial in range(240):
    sizes=[R.randint(2,5),R.randint(2,5)]+[R.randint(1,3)]*3
    lab=tuple(v for v,k in enumerate(sizes) for _ in range(k)); n=len(lab)
    pre=[e for e in pairs(n) if (lab[e[0]]-lab[e[1]])%5 in (1,4)]
    suf=[e for e in pairs(n) if e not in pre];R.shuffle(suf)
    _,P=score(n,pre,suf,lab)
    times={e:i for i,e in enumerate(suf)}
    cls=[[i for i,x in enumerate(lab) if x==k] for k in range(5)]
    for V,Z,T in [(cls[0],cls[2],cls[4]),(cls[1],cls[4],cls[2])]:
      for z in Z:
       for w in T:
        for v1,v2 in combinations(V,2):
          f1,f2=ed(z,v1),ed(z,v2)
          if tuple(sorted((f1,ed(w,v2)))) in P and tuple(sorted((f2,ed(w,v1)))) in P:
            early,late=sorted((f1,f2),key=times.get)
            v=next(x for x in early if x in V)
            G=set(suf[:times[late]+1])
            assert early in G and not any(ed(v,u) in G for u in V if u!=v)
            double_pairs+=1
          charges+=1
print('CE double-pair charging checks:',charges,'; actual double successes:',double_pairs)

# Actual expanded E graphs and safe forward movement at a cutoff.
# Expand each original E vertex 3 times, preserving original edge blocks.
# The only newly added edges are those within the three copies of one vertex.
exp_rows=[]
for trial in range(180):
    p,q,e=R.randint(2,5),R.randint(2,5),R.randint(1,3)
    lab0=[0]*p+[1]*q+[4]*e; n0=len(lab0)
    pre0=[z for z in pairs(n0) if (lab0[z[0]]-lab0[z[1]])%5 in (1,4)]
    suf0=[z for z in pairs(n0) if z not in pre0]; R.shuffle(suf0)
    cut=R.randrange(len(suf0)+1)
    mp=[]; lab=[]
    for k in lab0:
        mp.append(list(range(len(lab),len(lab)+(3 if k==4 else 1))))
        lab += [k]*len(mp[-1])
    def block(z):return [ed(i,j) for i in mp[z[0]] for j in mp[z[1]]]
    pre=[x for z in pre0 for x in block(z)]
    first=[x for z in suf0[:cut] for x in block(z)]
    tail=[x for z in suf0[cut:] for x in block(z)]+[z for L in mp for z in combinations(L,2)]
    original,_=score(n0,pre0,suf0,lab0)
    old,oldpairs=score(len(lab),pre,first+tail,lab)
    for (k,kind),v in original.items():
        assert old[k,kind]>=3**len(k)*v
    good={v for x,y in first if lab[x] in (1,4) and lab[y] in (1,4) for v in (x,y) if lab[v]==4}
    moving=[z for z in tail if z[0] in good and z[1] in good]
    newtail=[z for z in tail if z not in set(moving)]
    new,newpairs=score(len(lab),pre,first+moving+newtail,lab)
    assert oldpairs<=newpairs
    G=set(pre+first)
    W=sum(not any(ed(x,z) in G and ed(y,z) in G for z in range(len(lab)) if z not in (x,y)) for x,y in pre if {lab[x],lab[y]}=={0,1})
    assert new[(4,4),'small_small']>=comb(len(good),2)*W
    exp_rows.append((trial,p,q,e,cut,len(good),W,len(moving),old[(4,4),'small_small'],new[(4,4),'small_small']))
with open(ROOT/'expansion.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['trial','p','q','e','cut','good_copies','W_cut','moved','old_EE_AB','new_EE_AB']);w.writerows(exp_rows)
print('Expansion and forward-movement checks:',len(exp_rows),'; moved nonempty:',sum(x[7]>0 for x in exp_rows))

# Integer capacity increment and strict early delay constants.
def kmin(j):
    if j==0:return 0
    k=(1+isqrt(1+8*j))//2
    return k+(comb(k,2)<j)
checks=0
for _ in range(20000):
    j=R.randrange(1000000);L=R.randrange(1000000)
    assert kmin(j+L)-kmin(j)<=isqrt(2*L)+2
    checks+=1
print('Capacity increment checks:',checks)
checks=0
for _ in range(180):
    n=R.randrange(10000,100000);p=R.randrange(430*n//1000,434*n//1000+1);q=R.randrange(565*n//1000,570*n//1000+1)
    r=R.randrange(1,max(2,n//1000));H=2*r+2;K=2*q//3-2
    assert 100*(p-F(q,2)-H-F(1,2))>=n
    assert 100*(p-F(K*(2*q-K+1),2*(K-H)))>=n
    for k in [0,K-H-1,K-H,K-1,K]+[R.randrange(K+1) for _ in range(45)]:
        if k+H<K:
            assert F((k+H)*(k+H+1),2)-p*k<=F(H*(H+1),2)-F(n*k,100)
        else:
            assert F(K*(2*q-K+1),2)-p*k<=-F(n*k,100)
        checks+=1
    for _ in range(100):
        k=R.randrange(K-H);J=R.randrange(k+H+1,K+1);u=R.randrange(J+1)
        lo=max(k,u)+1;hi=J-1
        loss=(hi-lo+1)*(lo+hi-2)//2 if lo<=hi else 0
        if u<=k: assert loss>=r*J
        else: assert r*(J-u)-loss<=r
        checks+=1
print('Strict early-delay inequality checks:',checks)

# Late-safe relocation on canonical paths, explicit event scoring.
# No B connection before k B activations. Move connections to internally
# activated endpoints back to their activation. Count every r-copy event.
late_checks=0
for trial in range(240):
    p=R.randrange(25,45);q=R.randrange(35,55);r=R.randrange(1,6)
    K=2*q//3;k=R.randrange(6,K+1)
    core=[];x=y=0
    while x<p or y<q:
        side=1 if y<K else (1 if x==p else 0 if y==q else R.randrange(2))
        if side==0:X=2 if x==0 else x+1;core.append((0,X,max(1,x)));x=X
        else:Y=2 if y==0 else y+1;core.append((1,Y,max(1,y)));y=Y
    # at each gap insert a random number of A/B links in increasing endpoint rank
    Bcut=next(i+1 for i,(s,v,l) in enumerate(core) if s==1 and v>=k)
    gapsA=sorted(R.randrange(len(core)+1) for _ in range(p))
    gapsB=sorted(R.randrange(Bcut,len(core)+1) for _ in range(q))
    def eval(A,B):
        x=y=u=v=0;S=0
        for j in range(len(core)+1):
            if j:
                s,vv,L=core[j-1]
                if s==0:x=vv
                else:y=vv
                S+=L*((p-x)*(q-y)-max(u-x,0)*max(v-y,0))
            for z in A:
                if z==j:u+=1;S+=r*((p-x)*(q-y)-max(u-x,0)*max(v-y,0))
            for z in B:
                if z==j:v+=1;S+=r*((p-x)*(q-y)-max(u-x,0)*max(v-y,0))
        return S
    # Move only B late connections. A stays in its original timing.
    activationB=[next(i+1 for i,(s,v,L) in enumerate(core) if s==1 and v>=b) for b in range(1,q+1)]
    newB=[min(j,h) for j,h in zip(gapsB,activationB)]
    # canonical ranks may jump 0->2. lower bound from first floor(k/2) moved links
    old=eval(gapsA,gapsB);new=eval(gapsA,newB)
    assert new>=old
    kk=k//2
    lower=r*kk*p*(k-kk-1)
    assert new-old>=lower,(p,q,r,k,new-old,lower)
    late_checks+=1
print('Safe relocation gain checks:',late_checks)

# Rational sign of the resulting coefficient.
L=F(432,1000);U=F(433,1000)
assert L>F(3,10)
K=3*L-5*L*L-F(9,20)
assert K==F(-1089,12500) and K<F(-87,1000)
for i in range(432,434):
    a=F(i,1000);b=1-a
    assert a*a/2+b*b+F(11,2)*a*b-b*b-a*a-a*b-F(3,2)*(a*a+a*b)==3*a*b-2*a*a
print('Coefficient bound (exact):',K,'=',float(K))
print('ALL ASSERTIONS PASSED')
