"""Exact, offline boundary certificates. Python 3.10+, standard library only."""
from itertools import combinations, product
from fractions import Fraction
from math import comb, isqrt, prod
from pathlib import Path
import csv
import json
import random
import sys

HERE = Path(__file__).resolve().parent


def graph6(s):
    n = ord(s[0]) - 63
    bits = [(ord(c)-63 >> j) & 1 for c in s[1:] for j in range(5,-1,-1)]
    return n, [(u,v) for (u,v), b in zip(((u,v) for v in range(n) for u in range(v)), bits) if b]


def matrix(n, edges):
    edges = sorted(edges)
    idx = {e:i for i,e in enumerate(edges)}
    parent = list(range(n))
    def root(v):
        while parent[v] != v:
            v = parent[v]
        return v
    forest = set()
    for e in edges:
        u,v = map(root,e)
        if u != v:
            parent[u] = v
            forest.add(e)
    chords = [e for e in edges if e not in forest]
    ci = {e:i for i,e in enumerate(chords)}
    cols = []
    for a,b,c in combinations(range(n),3):
        if all(e in idx for e in ((a,b),(a,c),(b,c))):
            col = [0]*len(chords)
            for e,sign in (((a,b),1),((b,c),1),((a,c),-1)):
                if e in ci:
                    col[ci[e]] = sign
            cols.append(col)
    return len(chords), cols


def rank(cols, p=0):
    basis = {}
    for col in cols:
        v = [x % p for x in col] if p else list(map(Fraction,col))
        for i in range(len(v)):
            if not v[i]:
                continue
            if i in basis:
                f = v[i]
                v = [(a-f*b) % p for a,b in zip(v,basis[i])] if p else [a-f*b for a,b in zip(v,basis[i])]
            else:
                inv = pow(v[i],-1,p) if p else 1/v[i]
                basis[i] = [(a*inv)%p for a in v] if p else [a*inv for a in v]
                break
    return len(basis)


def beta(n, edges, p=0):
    dim, cols = matrix(n,edges)
    return dim-rank(cols,p)


def unit_smith(dim, cols):
    """Unimodular unit pivots; return the unreduced integer block, not a generic SNF."""
    a = [[col[i] for col in cols] for i in range(dim)]
    units = 0
    while a and a[0]:
        pivot = next(((i,j) for i,row in enumerate(a) for j,x in enumerate(row) if abs(x)==1), None)
        if pivot is None:
            break
        i,j = pivot
        a[0],a[i] = a[i],a[0]
        for row in a:
            row[0],row[j] = row[j],row[0]
        if a[0][0] == -1:
            a[0] = [-x for x in a[0]]
        for i in range(1,len(a)):
            f = a[i][0]
            a[i] = [x-f*y for x,y in zip(a[i],a[0])]
        # Column clearing affects only the first row, which is then removed.
        a = [row[1:] for row in a[1:]]
        units += 1
    return units, a


def prefix(p,q):
    cap = [max((a*(s-a) for a in range(p+1) if 0<=s-a<=q),default=0) for s in range(p+q+1)]
    return sum(e-next(s for s,c in enumerate(cap) if c>=e)+1 for e in range(1,p*q+1))


def prefix_closed(p,q):
    numerator=3*p*p*q*q+p**3-6*p*p*q-3*p*q*q+6*p*q-p
    assert numerator%6==0
    return numerator//6


def bipartite(p,q):
    # Suffix exclusive of its initial K_pq; states are completed expansion counts.
    dp = [[0]*q for _ in range(p)]
    for i in range(p):
        for j in range(q):
            if i or j:
                dp[i][j] = max(([dp[i-1][j]+i*(p-i-1)*(q-j-1)] if i else [])+
                               ([dp[i][j-1]+j*(q-j-1)*(p-i-1)] if j else []))
    return prefix(p,q)+dp[-1][-1]


def bipartite_witness(p,q):
    activeA=[]; activeB=[]; order=[]
    for j in range(q):
        if j<p:
            order.extend((j,b) for b in activeB); activeA.append(j)
        order.extend((a,p+j) for a in activeA); activeB.append(p+j)
    dp=[[0]*q for _ in range(p)]; parent={}
    for i in range(p):
        for j in range(q):
            options=[]
            if i: options.append((dp[i-1][j]+i*(p-i-1)*(q-j-1),(i-1,j),'A'))
            if j: options.append((dp[i][j-1]+j*(q-j-1)*(p-i-1),(i,j-1),'B'))
            if options:
                value,previous,side=max(options)
                dp[i][j]=value; parent[i,j]=(previous,side)
    state=(p-1,q-1); blocks=[]
    while state!=(0,0):
        previous,side=parent[state]
        blocks.append((side,state[0] if side=='A' else state[1])); state=previous
    for side,j in reversed(blocks):
        offset=0 if side=='A' else p
        order.extend((offset+i,offset+j) for i in range(j))
    assert len(set(order))==comb(p+q,2)
    profiles={str(f):[beta(p+q,order[:i],f) for i in range(1,len(order)+1)] for f in (0,2,3)}
    assert all(sum(v)==bipartite(p,q) for v in profiles.values())
    assert profiles['0']==profiles['2']==profiles['3']
    record=dict(n=p+q,parts=[p,q],order=order,profiles=profiles,total=bipartite(p,q))
    (HERE/f'bipartite_witness_n{p+q}.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf8')
    print('Explicit complete bipartite witness, signed ranks in char 0,2,3:',p,q,record['total'])


def smoothed(p):
    if p==1:
        return []
    f = [i*(p-i-1) for i in range(1,p)]
    k = max(range(1,p), key=lambda k:(Fraction(sum(f[:k]),k),k))
    return [Fraction(sum(f[:k]),k)]*k+f[k:]


def bipartite_tables():
    rows = []
    for n in range(2,121):
        vals = [bipartite(p,n-p) for p in range(1,n//2+1)]
        for p in range(1,n//2+1):
            assert prefix(p,n-p)==prefix_closed(p,n-p)
        if n<=32:
            for p,v in enumerate(vals,1):
                assert v==prefix(p,n-p)+sum(max(a,b) for a in smoothed(p) for b in smoothed(n-p))
        rows.append(dict(n=n,B=max(vals),balanced=vals[-1],splits=';'.join(str(p) for p,v in enumerate(vals,1) if v==max(vals))))
    write_csv('bipartite.csv',rows)
    first = next(r for r in rows if r['B']>r['balanced'])
    print('Restricted exact sweep n=2..120; first strict unbalanced improvement:',first)
    print('Restricted n=10..21:',[r for r in rows if 10<=r['n']<=21])
    return rows


def write_csv(name, rows):
    with (HERE/name).open('w',newline='',encoding='utf8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)


def torsion_checks():
    # Adamaszek arXiv:1208.3892v1, source appendix (first four graph6 records).
    strings = ['JEhbtj{rve?', 'JCpVTqu\\rZ?', 'JCZJdq}xuu?', 'JCR`upvvd]?']
    records = []
    for s in strings:
        n,edges=graph6(s)
        dim,cols=matrix(n,edges)
        units,rest=unit_smith(dim,cols)
        nonzero=[x for row in rest for x in row if x]
        assert len(rest)==1 and nonzero and all(abs(x)==2 for x in nonzero)
        # A single remaining row with gcd 2 gives exactly Z/2, with no free summand.
        assert units==dim-1
        assert [beta(n,edges,p) for p in (0,2,3,5)]==[0,1,0,0]
        all_edges=list(combinations(range(n),2))
        order=sorted(edges)+[e for e in all_edges if e not in edges]
        profiles={str(p):[beta(n,order[:i],p) for i in range(1,len(order)+1)] for p in (0,2,3)}
        assert all(a>=b for a,b in zip(profiles['2'],profiles['0']))
        assert sum(profiles['2'])>sum(profiles['0'])
        records.append(dict(graph6=s,edges=len(edges),unit_pivots=units,remaining_row=rest[0],order=order,profiles=profiles,totals={p:sum(v) for p,v in profiles.items()}))
    (HERE/'torsion_witnesses.json').write_text(json.dumps(records,indent=2)+'\n',encoding='utf8')
    n=11; N=comb(n,2)
    U=[0]+[e-next(s for s in range(1,n+1) if s*s//4>=e)+1 for e in range(1,n*n//4+1)]
    bounds=[]
    for t in sorted({r['edges'] for r in records}):
        bound=max(sum(U[:h+1])+(t-h-1)*(h-n+1)+(N-t+1) for h in range(n-1,min(t,n*n//4+1)))
        bounds.append((t,bound))
    B=max(bipartite(p,n-p) for p in range(1,n//2+1))
    assert max(b for t,b in bounds)<B
    print('Four torsion graphs: integral H1=Z/2; order totals Q,F2,F3:',[r['totals'] for r in records])
    print('Normal 11-vertex orders meeting torsion, upper by stage:',bounds,'< B_11 =',B)


def small_dp():
    rows=[]
    for n in range(2,7):
        edges=list(combinations(range(n),2)); N=len(edges); size=1<<N
        cuts=set()
        for part in range(1,1<<n-1):
            cuts.add(sum(1<<i for i,(u,v) in enumerate(edges) if ((part>>u)^(part>>v))&1))
        dp=[0]*size; qdp=[0]*size; hit=[-10**9]*size
        for mask in range(1,size):
            es=[e for i,e in enumerate(edges) if mask>>i&1]
            dim,cols=matrix(n,es)
            ranks=[rank(cols,p) for p in (0,2,3)]
            assert len(set(ranks))==1
            b=dim-ranks[0]
            adj=[set() for _ in range(n)]
            for u,v in es: adj[u].add(v); adj[v].add(u)
            live=sum(not(adj[u]&adj[v]) for u,v in es)
            preds=[mask^(1<<i) for i in range(N) if mask>>i&1]
            dp[mask]=b+max(dp[s] for s in preds)
            qdp[mask]=live+max(qdp[s] for s in preds)
            hit[mask]=dp[mask] if mask in cuts else b+max(hit[s] for s in preds)
        assert dp[-1]==hit[-1]==max(bipartite(p,n-p) for p in range(1,n//2+1))
        lower_error=N*(n-1)-3*(n-1)*(n-2)//2
        assert qdp[-1]-dp[-1]<=lower_error
        rows.append(dict(n=n,states=size,M=dp[-1],through_bipartite=hit[-1],Q=qdp[-1],gap=qdp[-1]-dp[-1],lower_error=lower_error))
    write_csv('small_dp.csv',rows)
    print('Independent labeled-state rational/F2/F3 DP:',rows)


def elementary4(sizes):
    e=[1,0,0,0,0]
    for s in sizes:
        for j in range(4,0,-1): e[j]+=s*e[j-1]
    return e[4]


def transfer_error(sizes):
    n=sum(sizes); k=len(sizes); N=comb(n,2)
    I=sum(comb(s,2) for s in sizes)
    D=N*(N+1)//2-3*elementary4(sizes)
    return (N-I)*(k*n-k*(k+1)//2)+D


def transfer_checks():
    rng=random.Random(20261211)
    for n in range(2,13):
        edges=list(combinations(range(n),2)); N=len(edges)
        for _ in range(20):
            k=rng.randint(1,n)
            labels=list(range(k))+[rng.randrange(k) for _ in range(n-k)]
            sizes=[labels.count(i) for i in range(k)]
            bad=sum(len({labels[u] for u in e+f})<4 for i,e in enumerate(edges) for f in edges[i:])
            assert bad==N*(N+1)//2-3*elementary4(sizes)
    rows=[]
    for n in (4,8,11,12,20,50,100,1000,10000):
        candidates=[]
        for k in range(1,n+1):
            q,r=divmod(n,k)
            sizes=[q+1]*r+[q]*(k-r)
            candidates.append(transfer_error(sizes))
        best=min(candidates); k=candidates.index(best)+1
        old=4*comb(n,2)*n*(isqrt(n)+(isqrt(n)**2<n))
        rows.append(dict(n=n,k=k,new_upper_error=best,old_upper_error=old,lower_error=comb(n,2)*(n-1)-3*(n-1)*(n-2)//2))
    write_csv('transfer_bounds.csv',rows)
    print('Exact collision counts: 220 partitions; optimized balanced-part transfer bounds:',rows)


def sampling_checks():
    """Enumerate every representative sample on 120 seeded normal orders."""
    rng=random.Random(73119)
    checked=0
    for n in range(3,9):
        for trial in range(20):
            order=list(combinations(range(n),2)); rng.shuffle(order)
            adj=[set() for _ in range(n)]; free=[]; suffix=[]
            for u,v in order:
                (suffix if adj[u]&adj[v] else free).append((u,v))
                adj[u].add(v); adj[v].add(u)
            order=free+suffix; H=set(free); h=len(H)
            k=min(n,3+trial%2)
            parts=[list(range(i,n,k)) for i in range(k)]
            sizes=list(map(len,parts)); expected=Fraction(0)
            times={e:i for i,e in enumerate(order)}
            for reps in product(*parts):
                rep_edges=sorted(combinations(range(k),2),key=lambda ij:times[tuple(sorted((reps[ij[0]],reps[ij[1]])))])
                adj=[set() for _ in range(k)]; weighted=0
                for f in rep_edges:
                    u,v=f; adj[u].add(v); adj[v].add(u)
                    for e in rep_edges:
                        a,b=e
                        if len(set(e+f))<4: continue
                        original=tuple(sorted((reps[a],reps[b])))
                        if original in H and b in adj[a] and not(adj[a]&adj[b]):
                            weighted+=sizes[a]*sizes[b]*sizes[u]*sizes[v]
                expanded=[]; J=set()
                for a,b in rep_edges:
                    block=[tuple(sorted((u,v))) for u in parts[a] for v in parts[b]]
                    expanded.extend(block)
                    if tuple(sorted((reps[a],reps[b]))) in H: J.update(block)
                expanded.extend(e for part in parts for e in combinations(part,2))
                adj=[set() for _ in range(n)]; reward=0; present=set()
                for u,v in expanded:
                    adj[u].add(v); adj[v].add(u); present.add((u,v))
                    reward+=sum(e in present and not(adj[e[0]]&adj[e[1]]) for e in J)
                assert weighted<=reward
                expected+=Fraction(weighted,prod(sizes))
            P=sum(beta(n,order[:i],2) for i in range(1,len(order)+1))
            assert P<=expected+transfer_error(sizes)
            # Exact correction, over Q and F2, with the designated normal prefix.
            Q=0; correction={0:0,2:0}
            for i in range(1,len(order)+1):
                es=order[:i]; adj=[set() for _ in range(n)]
                for u,v in es: adj[u].add(v); adj[v].add(u)
                live={e for e in es if e in H and not(adj[e[0]]&adj[e[1]])}
                Q+=len(live)
                residual=[e for e in es if e not in live]
                dimG,_=matrix(n,es); dimR,_=matrix(n,residual)
                delta_c=dimR-len(residual)-dimG+len(es)
                for p in correction: correction[p]+=beta(n,residual,p)-delta_c
            for p in correction:
                total=sum(beta(n,order[:i],p) for i in range(1,len(order)+1))
                assert total-Q==correction[p]
                A=comb(n,2)*(n-1)-3*(n-1)*(n-2)//2
                assert total>=Q-A
            checked+=1
    print('Sampling/correction checks:',checked,'normal orders, all representative samples, Q and F2 corrections')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run without -O: certificate assertions must be enabled.')
    print('Python:',sys.version.split()[0],'; deterministic seed dates: 20261211, 73119')
    bipartite_tables()
    bipartite_witness(5,6)
    bipartite_witness(5,7)
    torsion_checks()
    small_dp()
    transfer_checks()
    sampling_checks()
    print('PASS (assertions enabled); no floating point, external packages, or network required.')
