from itertools import combinations
from collections import defaultdict
import random
from previous import edge, alive, trace, solve, repair

def score(n,H,O):return len(H)*(len(H)+1)//2+sum(map(len,trace(n,H,O)))

def release(n,H,J,O,protect=None):
    P=J-H; T=[f for f in O if f not in P]; rank={f:i+1 for i,f in enumerate(O)}
    hist=trace(n,H,O); L=[len(H)]+list(map(len,hist)); m=len(O)
    death={e:next((i for i,S in enumerate(hist,1) if e not in S),m+1) for e in H}
    if protect is None:protect=H
    threat={f:set() for f in T}
    for e in H:
        for z in range(n):
            if z in e:continue
            a,b=edge(e[0],z),edge(e[1],z)
            if a in P and b in threat:threat[b].add(e)
            if b in P and a in threat:threat[a].add(e)
    r={f:max([rank[f]]+[death[e] for e in threat[f]&protect]) for f in T}
    assert all(v<=m for v in r.values())
    new=sorted(T,key=lambda f:(r[f],rank[f]));newhist=trace(n,J,new)
    for f,S in zip(new,newhist):assert {e for e in protect if death[e]>r[f]}<=S
    oldpairs=sum(L[rank[f]] for f in T)
    guaranteed=sum(sum(death[e]>r[f] for e in protect) for f in T)
    bonus=sum(len(S&P) for S in newhist)
    Z=sum(len(H)-L[rank[f]] for f in P)
    base=len(P)*(len(P)+1)//2+Z
    lower=base-oldpairs+guaranteed+bonus
    actual=score(n,J,new)-score(n,H,O)
    assert actual>=lower
    if protect==H:assert oldpairs-guaranteed==sum(L[rank[f]]-L[r[f]] for f in T)
    return lower,actual,new,oldpairs-guaranteed,bonus

def best_release(n,H,J,O):
    b,a,*_=release(n,H,J,O); S=set(H)
    while S:
        opts=[(release(n,H,J,O,S-{e})[:2],e) for e in sorted(S)]
        (bb,aa),e=max(opts,key=lambda t:(t[0][1],t[0][0]))
        if aa<=a:break
        S.remove(e);b,a=bb,aa
    return b,a

def main():
    rng=random.Random(1919); stats=defaultdict(int)
    for _ in range(300):
        n=rng.randint(4,8);E=list(combinations(range(n),2));rng.shuffle(E);J=set()
        for f in E:
            if rng.random()<.65 and alive(n,{f},J|{f}):J.add(f)
        H={f for f in J if rng.random()<.65};O=sorted(set(E)-H);rng.shuffle(O)
        b,a,*_=repair(n,H,J,O);c,d,*_=release(n,H,J,O);e,g=best_release(n,H,J,O)
        stats['random']+=1;stats['release_bound_better']+=c>b;stats['release_actual_better']+=d>a;stats['greedy_actual_better']+=g>d;stats['release_rescues_bound']+=b<=0<c;stats['release_rescues_actual']+=a<=0<g
    print(dict(stats),flush=True)
    rows=[]
    for n in range(4,8):
        for cuts in combinations(range(1,n),3):
            V=[range(a,b) for a,b in zip((0,)+cuts,cuts+(n,))];w=tuple(map(len,V));H={edge(u,v) for i in range(3) for u in V[i] for v in V[i+1]};q,O=solve(n,H);A=set(V[0])|set(V[2]);J={edge(u,v) for u in A for v in range(n) if v not in A}
            b,a,*_=repair(n,H,J,O);c,d,*_=release(n,H,J,O);e,g=best_release(n,H,J,O);rows.append((w,q,b,a,c,d,e,g))
    print('P4 count',len(rows),'release bound better',sum(r[4]>r[2] for r in rows),'release actual better',sum(r[5]>r[3] for r in rows),'positive release bounds',sum(r[4]>0 for r in rows),'greedy better',sum(r[7]>r[5] for r in rows),flush=True)
    print('examples', [r for r in rows if r[5]>r[3]][:5],flush=True)
    print('all assertions passed')
if __name__=='__main__':main()
