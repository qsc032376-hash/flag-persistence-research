"""Exact stratified-sampling verification for the fixed-template refinement theorem."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
from random import Random
from pathlib import Path
import csv
from transfer_reference import blocks, score
from order_dp import solve


def fall(n,k):
    return prod(range(n-k+1,n+1)) if k<=n else 0


def blowup(H, sizes):
    cls=[i for i,s in enumerate(sizes) for _ in range(s)]
    edges={(u,v) for u,v in combinations(range(len(cls)),2) if tuple(sorted((cls[u],cls[v]))) in H}
    return cls,edges


def successes(n,H,O):
    """Pairs (prefix edge, suffix edge) with disjoint supports, prefix edge live AFTER insertion."""
    G=[set() for _ in range(n)]
    for u,v in H: G[u].add(v);G[v].add(u)
    L=set(H); pairs=[]; full_suffix=0
    for u,v in O:
        G[u].add(v);G[v].add(u)
        L={e for e in L if not G[e[0]]&G[e[1]]}
        full_suffix+=len(L)
        for a,b in L:
            if len({a,b,u,v})==4:pairs.append(((a,b),(u,v)))
    return pairs,full_suffix


def check_case(H,sizes,m,rng,idx):
    cls,E=blowup(H,sizes);n=len(cls);k=len(sizes);W=[F(s,n) for s in sizes]
    O=[e for e in combinations(range(n),2) if e not in E];rng.shuffle(O)
    pairs,full=successes(n,E,O)
    hist=Counter(tuple(Counter(cls[v] for v in e+f).get(i,0) for i in range(k)) for e,f in pairs)
    h=F(len(E),n*n);D=F(len(pairs),n**4)
    weighted=sum((F(c,n**4)*prod(F(fall(m[i],r)*sizes[i]**r, m[i]**r*fall(sizes[i],r)) for i,r in enumerate(ks)) for ks,c in hist.items()),F(0))
    # Exact expected loss bound using actual multiplicity profile.
    profile_bound=sum((F(c,n**4)*sum(F(r*(r-1),2*m[i]) for i,r in enumerate(ks)) for ks,c in hist.items()),F(0))
    deg=[sum(W[j] for j in range(k) if tuple(sorted((i,j))) in H) for i in range(k)]
    add=sum((W[i]**2*(deg[i]*(1-deg[i])+h/2)/m[i] for i in range(k)),F(0))
    assert D-weighted<=profile_bound<=add
    assert add<=F(3,8)*sum(W[i]**2/m[i] for i in range(k))
    mm=min(m);beta=F((mm-1)*(mm-2),mm**2) if mm>=3 else F(0)
    assert weighted>=beta*D
    groups=[[u for u in range(n) if cls[u]==i] for i in range(k)]
    total=0;sr=F(0);ss=F(0);sb=F(0);best=F(0);retained_count=0;events=0
    for choice in product(*(list(combinations(g,mi)) for g,mi in zip(groups,m))):
        sel=tuple(v for group in choice for v in group);chosen=set(sel);r=len(sel);mp={v:i for i,v in enumerate(sel)}
        rw=[W[cls[v]]/m[cls[v]] for v in sel]
        EH={tuple(sorted((mp[u],mp[v]))) for u,v in E if u in chosen and v in chosen}
        OO=[tuple(sorted((mp[u],mp[v]))) for u,v in O if u in chosen and v in chosen]
        pp,_=successes(r,EH,OO);pp=set(pp)
        s=F(0)
        for e,f in pairs:
            if not set(e+f)<=chosen:continue
            ee,ff=(tuple(sorted(mp[u] for u in a)) for a in (e,f))
            assert (ee,ff) in pp
            s+=prod(rw[mp[u]] for u in e+f);retained_count+=1
        s2=sum((prod(rw[u] for u in e+f) for e,f in pp),F(0))
        b=score(EH,blocks(r,EH,OO),rw)
        assert h*h/2+s<=h*h/2+s2<=b
        sr+=s;ss+=s2;sb+=b;best=max(best,b);total+=1;events+=len(OO)
    assert sr/total==weighted
    assert best>=sb/total>=h*h/2+weighted
    assert best>=h*h/2+D-add
    return [idx,k,n,';'.join(map(str,sizes)),';'.join(map(str,m)),len(E),len(pairs),full,total,retained_count,events,str(h),str(D),str(weighted),str(profile_bound),str(add),str(sb/total),str(best)]


def main():
    rng=Random(95001);rows=[]
    templates=[{(0,1)}, {(0,1),(1,2)}, {(0,1),(1,2),(2,3)}, {(0,1),(1,2),(2,3),(3,4),(0,4)}]
    for t in range(48):
        if t<24:
            H=templates[t%4];k=max(max(e) for e in H)+1
        else:
            k=rng.randint(2,5);H=set();es=list(combinations(range(k),2));rng.shuffle(es)
            for u,v in es:
                if rng.random()<.75 and not any(tuple(sorted((u,z))) in H and tuple(sorted((v,z))) in H for z in range(k)):H.add((u,v))
            if not H:H={(0,1)}
        if t%3==0: m=[3]*k
        elif t%3==1: m=[rng.randint(1,3) for _ in range(k)]
        else: m=[2]*k
        sizes=[x+rng.randint(0,1) for x in m]
        rows.append(check_case(H,sizes,m,rng,t))
    out=Path(__file__).with_name('refinement_checks.csv')
    with out.open('w') as f:
        wr=csv.writer(f);wr.writerow(['id','template_classes','vertices','class_sizes','sample_sizes','prefix_edges','suffix_disjoint_pairs','suffix_full_score','samples','retained_pairs_checked','sample_suffix_events','h','disjoint_suffix_mass','expected_retained_mass','profile_error','additive_error','average_block_score','best_sample_block_score']);wr.writerows(rows)
    print('exact stratified sampling cases',len(rows))
    print('all sample selections',sum(r[8] for r in rows))
    print('retained success pair checks',sum(r[9] for r in rows))
    print('sample suffix events',sum(r[10] for r in rows))
    print('original disjoint suffix pairs',sum(r[6] for r in rows))
    # Actual optimal block values on small refinements: K2 and P3, with exact DP.
    dp=[]
    for H,W,ms in [({(0,1)},[F(1,2)]*2,[(1,1),(2,2),(3,3),(4,4)]),({(0,1),(1,2)},[F(1,5),F(1,2),F(3,10)],[(1,1,1),(2,1,2),(2,2,2),(3,1,2)])]:
        h=sum(W[u]*W[v] for u,v in H)
        for m in ms:
            cls,E=blowup(H,m);ww=[W[i]/m[i] for i in cls];val,order,st,*_=solve(len(cls),E,ww)
            assert val>=h*h/2
            dp.append([str(sorted(H)),str(W),str(m),st,str(val),float(val)])
    with Path(__file__).with_name('refinement_dp.csv').open('w') as f:
        wr=csv.writer(f);wr.writerow(['template','weights','refinement','states','score','decimal']);wr.writerows(dp)
    print('exact refined order DP cases',len(dp),'states',sum(r[3] for r in dp))
    for r in dp:print(r[0],r[2],r[3],r[-1])
    print('all assertions passed')

if __name__=='__main__':main()
