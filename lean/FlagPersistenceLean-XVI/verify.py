from itertools import combinations,permutations
from random import Random
from math import comb
from fractions import Fraction
import csv
rng=Random(1616)
def edges(n): return list(combinations(range(n),2))
def live(adj,H): return {e for e in H if not(adj[e[0]]&adj[e[1]])}
def insert(adj,e):
    u,v=e; adj[u]|=1<<v; adj[v]|=1<<u
def score(n,H,suffix):
    adj=[0]*n
    for e in H: insert(adj,e)
    h=len(H); q=h*(h+1)//2
    for e in suffix:
        insert(adj,e); q+=len(live(adj,H))
    return q

def beta(A,B,missing,k):
    m={u:{v for v in B if tuple(sorted((u,v))) in missing} for u in A}
    return max((len(set.intersection(*(m[u] for u in s))) for s in combinations(A,k)),default=0)

def compare(n,a,H,suffix,stats):
    A=list(range(a)); B=list(range(a,n)); b=n-a
    cross={(u,v) for u in A for v in B}; H0=H&cross; D=cross-H0; I=H-H0; h=len(H0)
    QH=score(n,H,suffix); order=suffix+sorted(I); q0=score(n,H0,order)
    assert QH<=q0+len(I)*comb(n,2)
    stats['general_cut']+=1
    adj=[0]*n
    for e in H0: insert(adj,e)
    counts=[0]*n; records=[]; cross_score=0
    for f in order:
        u,v=f; insert(adj,f); L=live(adj,H0)
        if f in D: cross_score+=len(L);continue
        counts[u]+=1; counts[v]+=1
        records.append((f,tuple(counts),L))
    assert q0==h*(h+1)//2+cross_score+sum(len(L) for _,_,L in records)
    betaA=[None]+[beta(A,B,D,k) for k in range(1,a+1)]
    betaB=[None]+[beta(B,A,D,k) for k in range(1,b+1)]
    M=len(records); assert M==comb(a,2)+comb(b,2)
    for k in range(1,a+1):
      for l in range(1,b+1):
        dropped=[]; lost=0; qk=len(cross)*(len(cross)+1)//2; ad=[0]*n; kept=0
        for f in cross:insert(ad,f)
        for f,c,L in records:
            u,v=f; t=k if u<a else l
            if c[u]<t or c[v]<t: dropped.append(f);continue
            kept+=1;insert(ad,f); LK=live(ad,cross);qk+=len(LK)
            bad={e for e in L if c[e[0]]>=k or c[e[1]]>=l}
            assert L-bad<=LK
            assert len(bad)<=a*betaA[k]+b*betaB[l]
            lost+=len(L-LK)
        assert len(dropped)<=a*(k-1)+b*(l-1)
        assert q0<=qk-len(D)*(len(D)+1)//2+h*len(dropped)+lost
        upper=-len(D)*(len(D)+1)//2+h*(a*(k-1)+b*(l-1))+M*(a*betaA[k]+b*betaB[l])
        assert q0-qk<=upper
        if k==l and betaA[k]<k:
            assert betaB[l]<l
            assert q0-qk<=-len(D)*(len(D)+1)//2+(h+M)*n*(k-1)
            stats['balanced_forbidden']+=1
        stats['threshold_pairs']+=1;stats['kept_events']+=kept
    stats['states']+=len(order)

def main():
    stats=dict(general_cut=0,balanced_forbidden=0,threshold_pairs=0,kept_events=0,states=0)
    n=5;a=2; C=[(u,v) for u in range(a) for v in range(a,n)];E=edges(n)
    for mask in range(1<<len(C)):
        H={e for i,e in enumerate(C) if mask>>i&1};S=[e for e in E if e not in H]
        orders=permutations(S) if len(S)<=6 else (rng.sample(S,len(S)) for _ in range(20))
        for order in orders: compare(n,a,H,list(order),stats)
    print('small fixed-cut tests:',stats,flush=True)
    for _ in range(750):
        n=rng.randrange(5,15);a=rng.randrange(1,n);E=edges(n);rng.shuffle(E);H=set();adj=[0]*n;p=rng.random()
        for e in E:
            u,v=e
            if rng.random()<p and not(adj[u]&adj[v]):H.add(e);insert(adj,e)
        S=[e for e in E if e not in H];rng.shuffle(S);compare(n,a,H,S,stats)
    print('all tests:',stats,flush=True)
    p=Fraction(43,100);c=Fraction(1,3)
    with open('obstruction.csv','w') as f:
      w=csv.writer(f);w.writerow(['e','sigma','loss_upper','loss/sigma','loss/sigma_squared'])
      for k in range(2,10):
        e=Fraction(1,10**k);s=c*e*(1-c-e);loss=c*e**2*(p/2+e/6)
        w.writerow([str(e),str(s),str(loss),float(loss/s),float(loss/s**2)])
    print('obstruction ratios: exact Fraction calculations completed; all assertions passed.')
if __name__=='__main__':main()
