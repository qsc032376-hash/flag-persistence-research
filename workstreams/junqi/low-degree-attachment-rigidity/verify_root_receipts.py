"""Independent checks of the root contact exclusions and the charge in trimmed-clock (2)."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations,combinations_with_replacement,product
from math import isqrt,lcm


def subsets(pop):
    return [[v for j,v in enumerate(pop) if i>>j&1] for i in range(1<<len(pop))]


def small():
    # Literal six-vertex graphs. Every initial cross mask, every superset of present
    # crosses, arbitrary internal pairs and optional root contacts. No degree cap.
    A,B=list(range(2)),list(range(2,5))
    AB=list(product(A,B))
    core=list(combinations(A,2))+list(combinations(B,2))
    contact=[set(s) for s in subsets(A+B)]
    n=0
    for labels in product(range(3),repeat=len(AB)):
        h={e for e,t in zip(AB,labels) if t==2}
        if not h: continue
        present={e for e,t in zip(AB,labels) if t}
        missesA={u:sum((u,v) not in present for v in B) for u in A}
        missesB={v:sum((u,v) not in present for u in A) for v in B}
        for internal in subsets(core):
            adj={v:set() for v in A+B}
            for x,y in present|set(internal): adj[x].add(y);adj[y].add(x)
            corelive={e for e in h if not adj[e[0]]&adj[e[1]]}
            deg={v:len(adj[v]&set(A if v in A else B)) for v in A+B}
            acta=sorted((v for v in A if deg[v]),key=lambda v:(deg[v],v))
            actb=sorted((v for v in B if deg[v]),key=lambda v:(deg[v],v))
            # Retain genuine inactives, and an arbitrary number of the lowest-degree actives.
            for j in range(len(acta)+1):
                outside=acta[j:]
                for v in B:
                    q=sum(deg[a]>missesB[v] for a in acta)
                    assert sum((a,v) in corelive for a in outside)<=max(len(outside)-q,0)
            for j in range(len(actb)+1):
                outside=actb[j:]
                for u in A:
                    q=sum(deg[b]>missesA[u] for b in actb)
                    assert sum((u,b) in corelive for b in outside)<=max(len(outside)-q,0)
            # One common integer trim on both shores. Choosing floor(r) outstanding
            # vertices avoids approximating the square roots in the small finite test.
            aa=acta[len(acta)-isqrt(sum(deg[v] for v in A)):]
            bb=actb[len(actb)-isqrt(sum(deg[v] for v in B)):]
            innerA=set(A)-set(aa); innerB=set(B)-set(bb)
            price=sum(max(0,len(aa)-sum(deg[a]>missesB[v] for a in acta)) for v in B)
            price+=sum(max(0,len(bb)-sum(deg[b]>missesA[u] for b in actb)) for u in A)
            for R in contact:
                # Direct witness by intersections in the rooted graph.
                actual={e for e in h if not (adj[e[0]]|({5} if e[0] in R else set()))&
                         (adj[e[1]]|({5} if e[1] in R else set()))}
                assert actual==corelive-{(u,v) for u in R for v in R}
                assert len(actual)+len(innerA&R)*len(innerB&R)<=len(innerA)*len(innerB)+price
                # All possible live original contacts are contained in this set, even if
                # the marked star originally sees both sides of the defective ordinary core.
                star={v for v in R if not adj[v]&R}
                assert len(star&set(A))*len(R&set(B))<=len(AB)-len(present)
                assert len(star&set(B))*len(R&set(A))<=len(AB)-len(present)
                n+=1
    return n


def side_states(weights):
    pairs=list(combinations_with_replacement(range(len(weights)),2))
    states=[]
    for s in subsets(pairs):
        adj=[set() for _ in weights]
        for a,b in s: adj[a].add(b); adj[b].add(a)
        degrees=[sum(weights[v] for v in row) for row in adj]
        radius2=sum(w*d for w,d in zip(weights,degrees))
        x=isqrt(radius2)
        if x*x!=radius2: continue
        active=sum(w for w,d in zip(weights,degrees) if d)
        idle=[w if not d else 0 for w,d in zip(weights,degrees)]
        trimmed=idle.copy()
        left=active-x
        for i in sorted(range(len(weights)),key=lambda z:(degrees[z],z)):
            if degrees[i]:
                take=min(left,weights[i])
                trimmed[i]+=take;left-=take
        assert not left and sum(trimmed)==sum(weights)-x
        states.append((x,active-x,adj,idle,trimmed))
    return states


def contact_masses(weights):
    return [sum(weights[j] for j in range(len(weights)) if mask>>j&1)
            for mask in range(1<<len(weights))]


def weighted(extra_tiny):
    # Whole pair blocks, including the loop on a type (its full internal clique).
    # Type sizes chosen so that plateau, slack and all trim branches have rational examples.
    eps=Q(1,10**52);a=Q(".4326");b=1-a
    tiny=eps/4
    A=[Q(".001"),(a-Q(".001"))*Q(18,67),(a-Q(".001"))*Q(49,67)]
    little=[tiny] if not extra_tiny else [eps/50,18*eps/50]
    B=little+[(b-sum(little))*Q(162,187),(b-sum(little))*Q(25,187)]
    den=lcm(1000,8,*(w.denominator for w in A+B+[eps]))
    A=[int(v*den) for v in A];B=[int(v*den) for v in B]
    a,b,E=sum(A),sum(B),int(eps*den)
    s0=den//8
    assert A[1]<=s0 and sum(B[:len(little)])<=E
    holes={(1,j) for j in range(len(little))}
    orig=set(product(range(len(A)),range(len(B))))-holes
    h=sum(A[i]*B[j] for i,j in orig)
    ZA,ZB=side_states(A),side_states(B)
    counts=Counter()
    maskA,maskB=range(1<<len(A)),range(1<<len(B))
    for x,gA,adjA,idleA,trimA in ZA:
        for y,gB,adjB,idleB,trimB in ZB:
            if (100*y<=49*den and 200*x>den) or (100*y>=52*den and 100*x<31*den): continue
            u,v=a-x,b-y
            if 100*y<=49*den:
                if y>=6*E or (100*s0*(y+gB)<=80*u*gB and y):
                    branch="early-high" if y>=6*E else "early-low-slack"
                    AA,BB=idleA,idleB
                    slack=v*gA+10*u*gB
                    rate=0
                else:
                    branch="early-low-trim"
                    AA,BB=idleA,trimB
                    slack=100*(v-E)*gA
                    rate=330
                basic=100*(u*v+E*x)
            elif 100*y<52*den:
                basic=100*u*v; rate=118
                if gA*(v-E)>=2*E*x:
                    branch="middle-large-slack"
                    AA,BB=idleA,trimB
                    slack=50*(v-E)*gA
                else:
                    branch="middle-small-slack"
                    AA,BB=trimA,trimB;slack=0
            else:
                branch="late";basic=100*u*v;rate=144
                AA,BB=trimA,trimB;slack=0
            av,bv=contact_masses(AA),contact_masses(BB)
            for fills in subsets(sorted(holes)):
                present=orig|set(fills)
                M=sum(A[i]*B[j] for i,j in holes-set(fills))
                live=[(i,j,A[i]*B[j]) for i,j in orig
                      if not any((r,j) in present for r in adjA[i]) and
                         not any((i,r) in present for r in adjB[j])]
                if fills:
                    debit=h-sum(w for _,_,w in live)
                    assert debit>=max((a-2*s0)*y,(b-2*E)*x)
                    if 100*y>=49*den: assert 5*debit>den*den
                for i in maskA:
                    for j in maskB:
                        credited=sum(w for r,s,w in live if not (i>>r&j>>s&1))
                        z=100*av[i]*bv[j]+slack
                        assert 100*credited+z<=basic+rate*M, (branch,x,y,gA,gB)
                        counts[branch]+=1
    return counts


def budgets():
    # Rational endpoint extrema independent of the numerical assertion source. Bound
    # the worst early+middle+late fee per actual fill over its three clock intervals.
    a=Q(433,1000); b=Q(568,1000); E=Q(1,10**52)
    x0=Q(1,200); y1=Q(49,100); y2=Q(13,25); x2=Q(31,100)
    eb=Q(33,20)*(x0**2+(6*E)**2)
    mid=eb+Q(59,100)*(a*a+y2*y2-y1*y1)
    late=eb+Q(59,100)*(x2*x2+y2*y2-y1*y1)+Q(18,25)*(a*a-x2*x2+b*b-y2*y2)
    minimum_early=min(Q(".432")-Q(1,4),Q(".567")-2*E)
    assert minimum_early-Q(33,20)*(x0+6*E)>Q(2,250)
    assert Q(1,5)-max(mid,late)>Q(1,250)
    assert Q(".491")*(Q(".567")-Q(".491"))-3*a*a/16>Q(".002")
    assert E*(a*a+b*b)/2 < Q(1,10**6)
    # Optimal Cauchy constants for each coefficient conversion. Sup ratio of
    # (sum b_j x_j)^2 to sum a_j x_j^2 is sum b_j^2/a_j.
    assert 2**2*8+10+2**2*4==58 and Q(1,58)>Q(1,100)
    assert 5+2**2*4==21 and Q(1,21)>Q(1,32)>Q(1,100)
    assert Q(".0437272")*(6-8/Q(100))>Q(1,100)
    h=Q(1,10**2)
    c1=min(Q(1,300),Q(1,6)*(Q(1,2*10**16))**3)
    # Explicit absolute h-thresholds suffice to absorb the otherwise very small
    # constant and every h^4 error in the low-degree ledger.
    tiny=min(h,c1/4)
    assert tiny**4<=c1*tiny**3/4
    # Concrete eventual thresholds for the bounds which have explicit polynomial
    # dependence in the adaptive ledger. No rate for Ω is inferred.
    H=Q(1,10**80)
    Delta=H**5
    U=1-7*Delta
    assert U>Q(".99") and (8*Delta+Delta**2)/U**2<9*Delta
    # From 6D_J/(10^-16 h), mark mass <= 6e17 Delta/h <= 6e17 h^4.
    ct=6*10**17
    assert (54*10**16)<=ct and ct*H<c1/10
    assert 4*9*H**3 + 5*9*H**4 < Q(1,6)
    assert 2*Q(1,10**16)<Q(1,8*10**7)
    assert 54*Delta+2*ct*H**4 < Q(1,2*10**16)*H
    assert (2*ct)**2*H**3<1   # t <= ct Delta/h = o(sqrt Delta)
    assert (Q(".432")-Q(".1"))*7>2
    return mid,late,c1


if __name__=="__main__":
    if not __debug__: raise SystemExit("run without -O")
    print("Six-vertex arbitrary-interleaving states checked:",small(),flush=True)
    tally=weighted(False)+weighted(True)
    assert all(tally[k]>0 for k in ["early-high","early-low-slack","early-low-trim",
                                     "middle-large-slack","middle-small-slack","late"])
    for key,val in sorted(tally.items()): print("Exact-radii weighted witnesses",key,val)
    mid,late,c=budgets()
    print("Checked cumulative middle/late fill reserves >1/250.")
    print("Weak-floor and final-edit norm-square constants: 58, 21; root-loss factor",c)
