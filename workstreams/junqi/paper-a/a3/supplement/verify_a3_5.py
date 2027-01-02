"""Independent exact A3.5 geometry, finite histories and algebra."""
from fractions import Fraction as F
from itertools import combinations, product

# All competing target subsets, directly comparing undirected edge sets.
cuts=0; cases=0; ties=0; split_isolates=0
for n in range(2,11):
    universe=set(range(n))
    for a in range(1,n//2+1):
        for b in range(a,n-a+1):
            r=n-a-b
            A=set(range(a)); B=set(range(a,a+b)); Z=universe-A-B
            W={tuple(sorted((i,j))) for i in A for j in B}
            for k in range(1,a+1):
                rows=[]
                for T in combinations(range(n),k):
                    U=set(T)
                    target={tuple(sorted((i,j))) for i in U for j in universe-U}
                    actual=len(W^target)
                    x,y,z=len(U&A),len(U&B),len(U&Z)
                    expected=a*b+k*(n-k)-2*k*b+2*b*z+2*(b-a)*y+4*x*y
                    assert actual==expected
                    rows.append((U,actual,y,z))
                    cuts+=1
                    split_isolates+=0<z<r
                opt=min(c for _,c,_,_ in rows)
                winners=[U for U,c,_,_ in rows if c==opt]
                assert opt==a*b+k*(n-k)-2*k*b
                assert opt==n*(a-k)+k*r-(a-k)**2-(a-k)*r
                for U,c,y,z in rows:
                    assert (c==opt)==(U<=A or (a==b and U<=B))
                    if a<b:
                        dist=min(len(U^V) for V in winners)
                        assert dist==2*(y+z)
                        assert c-opt>=(b-a)*dist
                        if U<=B:assert c-opt==(b-a)*dist
                    else: ties+=1
                cases+=1

# Exact finite smoothed priorities and whole-block merge.
def blocks(m,side,labels):
    if m<2:return []
    k=max(1,3*m//4-1)
    f=[i*(m-1-i) for i in range(1,m)]
    avg=F(sum(f[:k]),k)
    g=[avg if i<=k else F(f[i-1]) for i in range(1,m)]
    assert all(g[i]>=g[i+1] for i in range(len(g)-1))
    return [(g[i-1],side,i,[(labels[j],labels[i]) for j in range(i)])
            for i in range(1,m)]

def pair(a,b):return tuple(sorted((a,b)))

def history(P,Q,R):
    n=P+Q+R
    A=list(range(P)); B=list(range(P,P+Q)); Z=list(range(P+Q,n))
    C=Z+B
    original={pair(i,j) for i in A for j in B}
    fills={pair(i,j) for i in A for j in Z}
    ref=original|fills
    prefix=list(sorted(original)); fill_order=list(sorted(fills))
    suffix=[]
    merge=sorted(blocks(P,0,A)+blocks(Q+R,1,C),key=lambda t:(-t[0],t[1],t[2]))
    assert all(t[1]==1 for t in merge[:R-1])
    for _,_,_,es in merge:suffix.extend(pair(*e) for e in es)
    order=prefix+fill_order+suffix
    assert len(order)==n*(n-1)//2 and len(set(order))==len(order)
    adj=[set() for _ in range(n)]
    live_ref=set(); live_orig=set()
    Qref=0; Qorig=0; free=set(); pre_diff=None
    cutoff=len(ref)+R*(R-1)//2
    for step,(u,v) in enumerate(order,1):
        common=adj[u]&adj[v]
        e=(u,v)
        if not common:
            free.add(e)
            if e in ref:live_ref.add(e)
            if e in original:live_orig.add(e)
        for w in common:
            for f in (e,pair(u,w),pair(v,w)):
                live_ref.discard(f);live_orig.discard(f)
        adj[u].add(v);adj[v].add(u)
        assert live_orig==live_ref&original
        Qref+=len(live_ref);Qorig+=len(live_orig)
        if step==len(ref):
            pre_diff=Qref-Qorig
            assert pre_diff==P*R*(P*R+1)//2
        if step>=cutoff:
            assert not (live_ref&fills)
    assert free==ref and free!=original
    lost=Qref-Qorig
    assert lost>=pre_diff
    assert lost<=pre_diff+P*R*R*(R-1)//2
    return lost,pre_diff

histories=0
for n in range(10,71):
    P=44*n//100; R=max(2,n//20); Q=n-P-R
    if Q<P or R>=3*(Q+R)//4:continue
    # Only exercise actual pure-large-block cases, certified by
    # the exact smoothed merge, not assumed from n alone.
    C=Q+R
    if blocks(P,0,list(range(P)))[0][0]>=blocks(C,1,list(range(C)))[0][0]:continue
    history(P,Q,R); histories+=1

# Priority cumulative excess and rational limiting denominator.
for m in (F(2,5),F(43,100),F(57,100)):
    for j in range(101):
        u=3*m*F(j,400)
        diff=3*m*m*u/16-m*u*u/2+u*u*u/3
        assert diff==u*(4*u-3*m)**2/48>=0
        if j==100:assert diff==0

rational=0
for k,K in product((F(2,5),F('0.4325840424700965'),F('0.4325840424700966')),
                   (F('0.469796085886'),F('0.469796085887'))):
    coeff=K/(2*(1+K))
    assert F('.1598167563505')<coeff<F('.1598167563508')
    h0=(1-2*k)/(2+K/k)
    for j in (1,2,10,10**6,10**30):
        h=h0/j;r=K*h/k;a=k+h;b=1-a-r
        assert a<=b and (a==b)==(j==1)
        edit=h*b+k*(h+r)
        assert edit==(1+K)*h-(1+K/k)*h*h
        loss=(a*r)**2/2+a*r**3/2
        assert loss/h**2==a*a*(K/k)**2/2+a*(K/k)**3*h/2
        assert a*r**3/2<=F(1,2)*(K/k)**3*h**3
        rational+=1

print("PASS",cuts,"literal competing cuts;",cases,"integer splits/targets;",ties,"equal-side cuts;",split_isolates,"split isolates")
print("PASS",histories,"literal triangle lifetime histories, exact fill loss, suffix bound and actual free graph")
print("PASS 303 priority identities;",rational,"rational sharp-scale and coefficient checks")

# Uniform C^3 majorant from BIPARTITE_OPTIMUM (4), all rational.
q=F(3,4)
sum_j2=q*q*(1+q)/(1-q)**3
assert sum_j2==63 and F(125,8)*sum_j2<985
third=193000*4**3+3*29000*4*16+5000*96
assert third==18400000 and F(third,6)<3100000
print("PASS exact uniform C^3 majorant and cubic Taylor constant")
