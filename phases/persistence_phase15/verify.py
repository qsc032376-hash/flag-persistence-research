from itertools import combinations
import random,csv
from fractions import Fraction

def baselines(st):
    pa=[0];pb=[0]
    for (a,b),(c,d) in zip(st,st[1:]):
        pa.append(pa[-1]+(a-c)*c*d);pb.append(pb[-1]+(b-d)*c*d)
    return pa,pb

def verify_dp(st,lam=1):
    pa,pb=baselines(st);dp=[0]*len(st)
    for j,(c,d) in enumerate(st[1:],1):
        dp[j]=max(dp[i]+max(0,(a-c)*(a-lam)*b-pa[j]+pa[i],(b-d)*a*(b-lam)-pb[j]+pb[i]) for i,(a,b) in enumerate(st[:j]))
    a,b=st[0];single=max(0,a*(a-lam)*b-pa[-1],a*b*(b-lam)-pb[-1]);assert dp[-1]==single,(st,lam,dp[-1],single)
    return pa[-1]+pb[-1]+single

def states(p,q,order):
    a,b=p,q;out=[(a,b)];first=[True,True]
    for s in order:
        k=2 if first[s] else 1;first[s]=False
        if s==0:a-=k
        else:b-=k
        out.append((a,b))
    assert out[-1]==(0,0)
    return out

def core_edges(p,q,order):
    k=[1,1];edges=[]
    for s in order:
        offset=0 if s==0 else p
        edges.extend((offset+i,offset+k[s]) for i in range(k[s]));k[s]+=1
    return edges

def unrestricted(p,q,order):
    # Exact subset DP. Objective counts core old edges only, including intersecting edge pairs (lambda=0).
    n=p+q;A=(1<<p)-1;B=((1<<n)-1)^A;N=1<<n
    masks=[(A,B)]
    for u,v in core_edges(p,q,order):
        a,b=masks[-1];m=(1<<u)|(1<<v);masks.append((a&~m,b&~m))
    dp=[-10**18]*N;dp[0]=0;baseline=0
    for t,(a,b) in enumerate(masks):
        base=a.bit_count()*b.bit_count();reward=[base-(a&m).bit_count()*(b&m).bit_count() for m in range(N)]
        if t:dp=[v+r for v,r in zip(dp,reward)];baseline+=base
        for m in range(N):
            remaining=(N-1)^m
            while remaining:
                bit=remaining&-remaining;remaining-=bit;new=m|bit
                dp[new]=max(dp[new],dp[m]+reward[new])
    return dp[-1]-baseline

def optimized_order(p,q):
    def blocks(n):
        k=max(1,3*n//4-1);f=lambda i:i*(n-i-1)
        return [(Fraction(sum(f(i) for i in range(1,k+1)),k),k)]+[(Fraction(f(i)),1) for i in range(k+1,n)]
    a,b=blocks(p),blocks(q);i=j=0;out=[]
    while i<len(a) or j<len(b):
        if j==len(b) or (i<len(a) and a[i][0]>=b[j][0]):out.extend([0]*a[i][1]);i+=1
        else:out.extend([1]*b[j][1]);j+=1
    return out

if __name__=='__main__':
    count=0
    # all interleavings for core sizes through 16, both lambda=0 and 1
    for n in range(4,17):
        for p in range(2,n-1):
            q=n-p
            for inds in combinations(range(n-2),p-1):
                ids=set(inds);st=states(p,q,[0 if i in ids else 1 for i in range(n-2)])
                verify_dp(st,0);verify_dp(st,1);count+=1
    print('Exhaustive clique schedules (each lambda):',count)
    rng=random.Random(1515);count=0
    for _ in range(3000):
        a,b=rng.randint(1,50),rng.randint(1,50);st=[(a,b)]
        while a or b:
            if a and (not b or rng.random()<.5):a=max(0,a-rng.randint(1,4))
            else:b=max(0,b-rng.randint(1,4))
            st.append((a,b))
        verify_dp(st,0);verify_dp(st,1);count+=1
    print('Random monotone paths (each lambda):',count)
    with open('results.csv','w') as f:
        w=csv.writer(f);w.writerow(['p','q','safe_gain_Q','unrestricted_gain_Q','excess'])
        for n in range(4,15):
            p=max(2,round(.43258404247*n));q=n-p;order=optimized_order(p,q);safe=verify_dp(states(p,q,order),0);actual=unrestricted(p,q,order);assert actual>=safe
            w.writerow([p,q,safe,actual,actual-safe]);print(p,q,safe,actual,actual-safe,flush=True)
