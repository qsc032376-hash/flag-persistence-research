#!/usr/bin/env python3
"""Independent exact controls of A1.6/A2.7 dependency bookkeeping."""
from fractions import Fraction as Q
from itertools import combinations, permutations, product, combinations_with_replacement
from math import comb
from random import Random


def edge(i,j):
    return (i,j) if i<j else (j,i)


def all_edges(n):
    return list(combinations(range(n),2))


def tri_cols(i,j,k):
    a,b,c=sorted((i,j,k))
    return {(b,c):1,(a,c):-1,(a,b):1}


def free_graph(n,order):
    seen=[set() for _ in range(n)]
    H=set();birth_witness={}
    for i,j in order:
        wit=seen[i]&seen[j]
        if wit:birth_witness[(i,j)]=min(wit)
        else:H.add((i,j))
        seen[i].add(j);seen[j].add(i)
    return H,birth_witness


def unit_minor_controls():
    rng=Random(3107)
    specs=[(4,o) for o in permutations(all_edges(4))]
    for n in (5,6):
        for _ in range(20):
            o=all_edges(n);rng.shuffle(o);specs.append((n,tuple(o)))
    checks=minor_rows=prime_checks=0
    for n,order in specs:
        H,_=free_graph(n,order)
        normal=sorted(order,key=lambda e:e not in H)
        H2,witness=free_graph(n,normal)
        assert H==H2
        seen=[set() for _ in range(n)]
        present=[]
        for i,j in normal:
            f=(i,j);present.append(f)
            seen[i].add(j);seen[j].add(i)
            for k in range(4,n+1):
                for ext in combinations([v for v in range(n) if v not in f],k-4):
                    S=set(f)|set(ext)
                    outside=[e for e in present if not S.intersection(e)]
                    witnessed=[];suffix=[];U=[]
                    chosen=[]
                    for e in outside:
                        x,y=e
                        actual=seen[x]&seen[y]&S
                        if actual:witnessed.append(e)
                        elif e not in H:suffix.append(e)
                        else:U.append(e)
                    rows=witnessed+suffix  # suffix already in actual time order
                    for x,y in witnessed:
                        z=min(seen[x]&seen[y]&S)
                        chosen.append(tuple(sorted((x,y,z))))
                    for x,y in suffix:
                        z=witness[(x,y)]
                        assert z not in S
                        chosen.append(tuple(sorted((x,y,z))))
                    assert len(set(chosen))==len(rows)==len(outside)-len(U)
                    cols=[tri_cols(*t) for t in chosen]
                    d=1
                    for a,row in enumerate(rows):
                        diag=cols[a].get(row,0)
                        assert abs(diag)==1
                        d*=diag
                        # Entire selected minor is upper triangular. The
                        # first block columns are even entirely diagonal.
                        assert all(cols[b].get(row,0)==0 for b in range(a))
                    assert abs(d)==1
                    for p in (2,3,5,7):
                        assert d%p
                        prime_checks+=1
                    checks+=1;minor_rows+=len(rows)
    print("normal-order integer unit minors",checks,"selected row occurrences",minor_rows,
          "prime determinant controls",prime_checks)


def template_deaths(n,order,h):
    pos={e:i+1 for i,e in enumerate(order)}
    assert all(len({x,y,z})<3 or not all(pos[e]<=h for e in
               (edge(x,y),edge(y,z),edge(x,z))) for x,y,z in product(range(n),repeat=3))
    return {e:min(max(pos[e],pos[edge(e[0],z)],pos[edge(e[1],z)])
                  for z in range(n) if z not in e) for e in order[:h]}


def template_specs():
    rng=Random(3108)
    specs=[]
    for o in permutations(all_edges(3)):
        specs.extend((3,o,h) for h in (0,1,2))
    for n in (4,5):
        for z in range(15):
            o=all_edges(n);rng.shuffle(o);o=tuple(o)
            H,_=free_graph(n,o)
            top=next((i for i,e in enumerate(o) if e not in H),len(o))
            specs.append((n,o,top if z%2 else top//2))
    return specs


def incremental_betti(n,order,live_counts,p):
    """Actual boundary rank increments, no sample-projection lemma."""
    index={e:i for i,e in enumerate(order)}
    basis={};seen=[set() for _ in range(n)];parent=list(range(n));cc=n
    total=0
    def root(x):
        while parent[x]!=x:x=parent[x]
        return x
    for t,(i,j) in enumerate(order):
        for z in seen[i]&seen[j]:
            vec={index[e]:v%p for e,v in tri_cols(i,j,z).items()}
            while vec:
                pivot=max(vec)
                if pivot not in basis:
                    inv=pow(vec[pivot],-1,p)
                    basis[pivot]={a:b*inv%p for a,b in vec.items()}
                    break
                weight=vec[pivot]
                for a,b in basis[pivot].items():
                    c=(vec.get(a,0)-weight*b)%p
                    if c:vec[a]=c
                    else:vec.pop(a,None)
        seen[i].add(j);seen[j].add(i)
        ri,rj=root(i),root(j)
        if ri!=rj:parent[ri]=rj;cc-=1
        beta=t+1-n+cc-len(basis)
        assert beta>=0 and beta>=live_counts[t]-(n-1)
        total+=beta
    return total


def helper_construct(k,order,h,sizes):
    classes=[];offset=0
    for m in sizes:
        classes.append(list(range(offset,offset+m)));offset+=m
    ordinary=list(range(offset))
    helper_neigh={}
    for nodes in classes:
        helper_neigh[offset]=set(nodes);offset+=1
    for i,j in order[h:]:
        helper_neigh[offset]=set(classes[i]+classes[j]);offset+=1
    original=[edge(x,y) for i,j in order[:h] for x in classes[i] for y in classes[j]]
    helper_prefix=[edge(x,z) for z,neighbors in helper_neigh.items() for x in sorted(neighbors)]
    remaining_cross=[edge(x,y) for i,j in order[h:] for x in classes[i] for y in classes[j]]
    within=[e for b in classes for e in combinations(b,2)]
    later_helper=[edge(x,z) for z,Nz in helper_neigh.items() for x in ordinary if x not in Nz]
    last=list(combinations(helper_neigh,2))
    full=original+helper_prefix+remaining_cross+within+later_helper+last
    assert len(full)==comb(offset,2) and len(set(full))==len(full)
    return offset,full,set(original),set(original+helper_prefix)


def reverse_controls():
    tests=steps=field_count=0;templates_with_free_suffix=0
    for idx,(k,o,h) in enumerate(template_specs()):
        H,_=free_graph(k,o)
        templates_with_free_suffix+=bool(H-set(o[:h]))
        deaths=template_deaths(k,o,h)
        QH=sum(j-(o.index(e)+1) for e,j in deaths.items())
        for m in (1,2):
            # Intentionally uneven ordinary classes.
            sizes=[m+((a+idx)%2) for a in range(k)]
            n,full,designated,free=helper_construct(k,o,h,sizes)
            seen=[set() for _ in range(n)];live=set();live_counts=[]
            for t,(i,j) in enumerate(full):
                wit=seen[i]&seen[j]
                assert (not wit)==((i,j) in free)==(t<len(free))
                if (i,j) in designated:
                    assert not wit;live.add((i,j))
                for z in wit:
                    live.discard(edge(i,z));live.discard(edge(j,z))
                seen[i].add(j);seen[j].add(i)
                live_counts.append(len(live))
            lower=m**4*QH-Q(h,2)*(m**4-m*m)
            assert sum(live_counts)>=lower
            if idx%8==0 and m==1:
                for p in (2,3,5):
                    B=incremental_betti(n,full,live_counts,p)
                    assert B>=lower-(n-1)*comb(n,2)
                    field_count+=1
            tests+=1;steps+=len(full)
    print("actual normal helper replays",tests,"birth steps",steps,
          "templates with additional free suffix",templates_with_free_suffix,
          "incremental field Betti totals",field_count)


def exact_lift_controls():
    triples=claims=0
    for n,o,h in template_specs():
        death=template_deaths(n,o,h)
        pos={e:i+1 for i,e in enumerate(o)}
        D=Q(2,n*n)
        N=comb(n,2)
        tag={e:(j-1)*D for e,j in death.items()}
        start=lambda x,y:N*D if x==y else (pos[edge(x,y)]-1)*D
        for e in death:
            i,j=e
            assert pos[e]*D<=tag[e]
            for k in range(n):
                assert tag[e]<=max(start(i,j),start(i,k),start(j,k))
                triples+=1
        score=sum((D*(tag[e]-(pos[e]-Q(1,2))*D)/4 for e in death),Q(0))
        finite=sum(j-pos[e] for e,j in death.items())
        assert score==(finite-Q(h,2))/n**4
        claims+=1
    print("exact equal-block lift claims",claims,"repeat-inclusive witness checks",triples)


def support_controls():
    rng=Random(3110)
    tests=early=0
    for n in (3,4,5):
        types=list(combinations_with_replacement(range(n),2))
        mass={e:Q(1 if e[0]==e[1] else 2,n*n) for e in types}
        base=[e for e in types if e[0]<n//2<=e[1]]
        for i in range(50):
            S={e for e in base if rng.randrange(3)}
            if not S:continue
            W={e:(Q(rng.randrange(1,5),4) if e in S else Q(0)) for e in types}
            s=sum(mass[e] for e in S)
            tau=sum(mass[e]*W[e] for e in types)
            ord1=list(sorted(S))+[e for e in types if e not in S]
            rng.shuffle(ord1[len(S):])  # explicit permutations below
            tail=[e for e in types if e not in S];rng.shuffle(tail)
            o=list(sorted(S))+tail
            start={};cursor=Q(0)
            for e in o:start[e]=cursor;cursor+=mass[e]
            assert cursor==1
            def ee(i,j):return tuple(sorted((i,j)))
            D={e:min(max(start[ee(e[0],z)],start[ee(e[1],z)])
                     for z in range(n)) for e in S}
            tag={e:(s+D[e])/2 for e in S}
            # Conditional birth minima of nonoriginal support may be in
            # its fill interval, originals in its prefix. Either way the
            # later outside leg is unchanged.
            for e in S:
                assert tau<=s<=tag[e]<=D[e]
                for z in range(n):
                    legs=(ee(e[0],z),ee(e[1],z))
                    assert any(t not in S for t in legs)
                    assert max(start[t] if t not in S else 0 for t in legs)>=tag[e]
            VS=(sum(mass[e]*D[e] for e in S)-s*s/2)/4
            VW=(sum(mass[e]*W[e]*D[e] for e in S)-tau*tau/2)/4
            actual=(sum(mass[e]*W[e]*tag[e] for e in S)-tau*tau/2)/4
            mu=(s-tau)/2
            surv=sum(mass[e]*(1-W[e])*(D[e]-s) for e in S)/4
            tagdebit=sum(mass[e]*W[e]*(D[e]-tag[e]) for e in S)/4
            assert min(surv,tagdebit,mu)>=0
            assert VS-VW==mu*mu/2+surv
            assert VS-actual==mu*mu/2+surv+tagdebit
            early+=tagdebit>0;tests+=1
    print("common-support rank algebra cases",tests,"positive conservative tag debits",early)


def sample_and_diagonal():
    samples=0
    for n in range(4,41):
        for k in range(4,n+1):
            avoid=Q(comb(n-4,k-4),comb(n-2,k-4))
            inclusion=Q(comb(n-4,k-4),comb(n,k))
            assert avoid==Q(comb(n-k+2,2),comb(n-2,2))
            assert inclusion==Q(comb(k,4),comb(n,4))
            assert avoid/inclusion*Q(1,comb(n,k))==Q(1,comb(n-2,k-4))
            samples+=1
    dchecks=0
    c=Q("0.1598167563506")
    for k in range(2,30):
        d=Q(1,k)
        for x,y in product((-1,0,1),repeat=2):
            den=d+y*d**3
            assert den>0
            ratio=(c*d*d+x*d**3)/(den*den)
            bound=(d+c*(2*d*d+d**4))/(1-d*d)**2
            assert abs(ratio-c)<=bound
            dchecks+=1
    print("exact S/T sampling proportions",samples,"diagonal signed tolerances",dchecks)


if __name__=="__main__":
    if not __debug__:raise RuntimeError("Assertions required")
    unit_minor_controls()
    reverse_controls()
    exact_lift_controls()
    support_controls()
    sample_and_diagonal()
