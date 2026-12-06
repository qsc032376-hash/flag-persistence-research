"""Exact no-premature-core-death extension DP for specified clique schedules."""
from fractions import Fraction
from itertools import product
import csv

def optimal_core_schedule(p,q):
    # Phase V exact optimal Betti core block order. Used only as a specified schedule.
    def blocks(n):
        k=max(1,3*n//4-1)
        f=lambda i:i*(n-i-1)
        if n<2:return []
        return [(Fraction(sum(f(i) for i in range(1,k+1)),k),list(range(1,k+1)))]+[(Fraction(f(i)),[i]) for i in range(k+1,n)]
    A,B=blocks(p),blocks(q);i=j=0;out=[]
    while i<len(A) or j<len(B):
        if j==len(B) or (i<len(A) and A[i][0]>=B[j][0]):
            out.extend((0,k) for k in A[i][1]);i+=1
        else:
            out.extend((1,k) for k in B[j][1]);j+=1
    return out

def states(p,q,order):
    a,b=p,q; out=[(a,b)]
    for side,k in order:
        if side==0:a-=2 if k==1 else 1
        else:b-=2 if k==1 else 1
        out.append((a,b))
    assert out[-1]==(0,0)
    return out

def extension(st):
    # baseline: every vertex joins z at its own core activation time.
    base=[0,0]; pref=[(0,0)]
    for (a,b),(c,d) in zip(st,st[1:]):
        base[0]+=(a-c)*c*d; base[1]+=(b-d)*c*d
        pref.append(tuple(base))
    N=len(st); dp=[0]*N; pred=[None]*N
    for j in range(1,N):
        c,d=st[j]; ca,cb=pref[j]; best=-1
        for i in range(j):
            a,b=st[i];pa,pb=pref[i]
            ga=(a-c)*(a-1)*b-(ca-pa)
            gb=(b-d)*a*(b-1)-(cb-pb)
            val=dp[i]+max(ga,gb,0)
            if val>best: best=val; pred[j]=(i,0 if ga>=gb else 1)
        dp[j]=best
    path=[];j=N-1
    while j:
        i,s=pred[j];path.append((i,j,s));j=i
    return sum(base)+dp[-1],sum(base),path[::-1]

def brute(st):
    # direct independent insertion-time enumeration, only for small cases.
    p,q=st[0];dead=[]
    for s in range(2):
        for t in range(1,len(st)):
            dead += [(s,t)]*(st[t-1][s]-st[t][s])
    best=-1
    for times in product(*(range(t+1) for _,t in dead)):
        if any(max(times[i],times[j])<min(t,u) for i,(s,t) in enumerate(dead) for j,(r,u) in enumerate(dead) if s==0 and r==1):continue
        val=0
        for (s,t),at in zip(dead,times):
            a,b=st[at];val+=(a-(s==0 and at<t))*(b-(s==1 and at<t))
        best=max(best,val)
    return best

if __name__=='__main__':
    checks=0
    from itertools import combinations
    for p in range(2,5):
      for q in range(2,5):
        for inds in combinations(range(p+q-2),p-1):
          ids=set(inds);a=b=1;order=[]
          for k in range(p+q-2):
            if k in ids:order.append((0,a));a+=1
            else:order.append((1,b));b+=1
          st=states(p,q,order)
          assert extension(st)[0]==brute(st),(p,q,order,extension(st),brute(st))
          checks+=1
    print('Direct exhaustive schedule checks:',checks)
    with open('results.csv','w') as f:
      w=csv.writer(f);w.writerow(['n','p','q','exact_contribution','normalized','baseline','segments'])
      for n in [20,50,100,200,400,800,1600,3200]:
        p=round(.4325840424700965*n);q=n-p;st=states(p,q,optimal_core_schedule(p,q));v,base,path=extension(st)
        w.writerow([n,p,q,v,v/n**3,base,len(path)]);print(n,p,q,v,v/n**3, len(path),flush=True)
