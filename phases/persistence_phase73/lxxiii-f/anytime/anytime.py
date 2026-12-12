"""Exact designated-original lifetime search with a replayable anytime gap."""
import argparse
import json
import random
from time import monotonic
from functools import cache
from heapq import heappush, heappop
from itertools import combinations

def bits(x):
    while x:
        b=x&-x
        yield b
        x^=b

class Instance:
    def __init__(self,n,H,rank_depth=1):
        self.n=n
        self.H=tuple(sorted(set(tuple(sorted(e)) for e in H)))
        pairs=tuple(combinations(range(n),2))
        if n<3 or not set(self.H)<=set(pairs):
            raise ValueError("Expected a simple graph on 0,...,n-1 with n>=3")
        self.A=tuple(a for a in pairs if a not in self.H)
        self.full=(1<<len(self.A))-1
        self.prefix=len(self.H)*(len(self.H)+1)//2
        ix={a:1<<i for i,a in enumerate(self.A)}
        def m(a,b): return ix.get(tuple(sorted((a,b))),0)
        self.W=tuple(tuple(m(u,w)|m(v,w) for w in range(n) if w not in (u,v)) for u,v in self.H)
        if any(not all(W) for W in self.W):
            raise ValueError("The designated prefix must be triangle-free")
        self.root,self.initial,self.initial_order=self.close(0)
        self.rank_depth=rank_depth if len(self.H)<=13 else -1

    @cache
    def state(self,S):
        R=tuple(tuple(w&~S for w in row) for row in self.W if all(w&~S for w in row))
        union=0
        for row in R:
            for w in row: union|=w
        return R,union

    def close(self,S):
        rows,active=self.state(S)
        idle=self.full & ~(S|active)
        return S|idle,len(rows)*idle.bit_count(),tuple(bits(idle))

    @cache
    def children(self,S):
        result=[]
        for b in bits(self.state(S)[1]):
            T,extra,order=self.close(S|b)
            immediate=len(self.state(T)[0])+extra
            result.append((T,immediate,(b,)+order))
        return tuple(result)

    def score(self,order):
        # Plain forward replay, independent of the branch traversal.
        if len(order)!=len(self.A) or set(order)!=set(bits(self.full)):
            raise ValueError("The suffix order must contain all missing edges exactly once")
        S=0
        score=self.prefix
        for b in order:
            S|=b
            score+=sum(not any((w&S)==w for w in row) for row in self.W)
        return score

    @staticmethod
    @cache
    def match(A,B):
        mate={}
        def augment(i,seen):
            for j,b in enumerate(B):
                if j in seen or not (A[i]&b): continue
                seen.add(j)
                if j not in mate or augment(mate[j],seen):
                    mate[j]=i
                    return True
            return False
        return sum(augment(i,set()) for i in range(len(A)))

    @cache
    def rank_bound(self,S):
        """Upper from individually optimal covers along a reverse rank chain."""
        W=self.state(S)[0]
        h=len(W)
        @cache
        def cover(P):
            if not P:return 0
            return 1+min(cover(tuple(w for w in P if not (w&a))) for a in bits(P[0]))
        @cache
        def hit(S):
            one=0;two=set()
            for e in bits(S):
                for w in W[e.bit_length()-1]:
                    if w&(w-1):two.add(w)
                    else:one|=w
            return one.bit_count()+cover(tuple(sorted(w for w in two if not w&one)))
        @cache
        def rank(S):
            return 0 if not S else hit(S)+min(rank(S^e) for e in bits(S))
        ans=(self.full^S).bit_count()*h-rank((1<<h)-1)
        rank.cache_clear();hit.cache_clear();cover.cache_clear()
        return ans

    @cache
    def upper(self,S):
        A,active=self.state(S)
        r=active.bit_count()
        val=r*len(A)-sum(map(len,A))
        penalties=[]
        for i,u in enumerate(A):
            for j,v in enumerate(A[:i]):
                p=min(len(u),len(v))-self.match(u,v)
                if p:penalties.append((p,i,j))
        used=set()
        for p,i,j in sorted(penalties,reverse=True):
            if i not in used and j not in used:
                used.update((i,j));val-=p
        if (S^self.root).bit_count()<=self.rank_depth:
            val=min(val,self.rank_bound(S))
        assert val>=0
        return val

    def rollout(self,S,mode=0,rng=None):
        val=0;seq=[]
        while S!=self.full:
            kids=self.children(S)
            def key(t):
                T,reward,_=t
                alive=len(self.state(T)[0])
                if mode==1:return (reward+self.upper(T),alive)
                if mode==2:return (reward+2*alive+(rng.random() if rng else 0),)
                return (alive,reward)
            S,q,edges=max(kids,key=key)
            val+=q
            seq.extend(edges)
        return val,tuple(seq)

    def reverse_rollout(self,mode,rng):
        groups=self.state(self.root)[0]
        P=self.full^self.root
        order=[]
        while P:
            def key(b):
                touched=[len(row) for row in groups if any(b&w for w in row)]
                one=sum(c==1 for c in touched)
                gain=sum(1/(c*c) for c in touched)
                if mode==0:return (gain,one,len(touched),rng.random())
                if mode==1:return (one,len(touched),gain,rng.random())
                if mode==2:return (len(touched),gain,one,rng.random())
                return (gain+0.5*rng.random(),one,len(touched))
            b=max(bits(P),key=key)
            groups=tuple(tuple(w for w in row if not w&b) for row in groups)
            groups=tuple(row for row in groups if row)
            order.append(b);P^=b
        full_order=self.initial_order+tuple(reversed(order))
        return self.score(full_order),full_order

    def exact_upper_from_cut(self,expanded):
        # A separately verifiable Bellman cut. No use of search heap or of a reported bound.
        @cache
        def value(S):
            U=self.upper(S)
            if S not in expanded or S==self.full:return U
            return min(U,max(q+value(T) for T,q,_ in self.children(S)))
        ans=self.prefix+self.initial+value(self.root)
        value.cache_clear()
        return ans

    def reverse_threshold(self,target,limit):
        W=self.state(self.root)[0]
        h=len(W)
        if h>13:return "unknown", (), 0
        M=(1<<h)-1
        remaining=self.full^self.root
        D=self.prefix+self.initial+h*remaining.bit_count()-target
        explored=0
        class Limit(Exception):
            pass
        @cache
        def cover(P):
            if not P:return 0
            return 1+min(cover(tuple(w for w in P if not w&a)) for a in bits(P[0]))
        @cache
        def hit(L):
            singles=0; pairs=set()
            for e in bits(L):
                for w in W[e.bit_length()-1]:
                    if w&(w-1):pairs.add(w)
                    else:singles|=w
            return singles.bit_count()+cover(tuple(sorted(w for w in pairs if not w&singles)))
        @cache
        def tail(L):
            return 0 if L==M else min(hit(L|e)+tail(L|e) for e in bits(M^L))
        @cache
        def ns(L,X,B):
            nonlocal explored
            if explored>=limit:raise Limit
            explored+=1
            if L==M:return ()
            if tail(L)>B:return None
            for e in bits(M^L):
                U=L|e
                r=tail(U)
                if hit(U)+r>B:continue
                masks=W[e.bit_length()-1]
                def extend(Y):
                    if Y.bit_count()>B-r:return
                    for w in masks:
                        if not Y&w:
                            for a in bits(w):yield from extend(Y|a)
                            return
                    yield Y
                for Y in extend(X):
                    more=ns(U,Y,B-Y.bit_count())
                    if more is not None:return (Y,)+more
            return None
        try:
            try: chain=ns(0,0,D)
            except Limit:return "unknown",(),explored
            if chain is None:return "miss",(),explored
            order=[];X=0
            for Y in chain:
                order.extend(bits(X^Y));X=Y
            order.extend(bits(remaining^X))
            P=self.initial_order+tuple(reversed(order))
            assert self.score(P)>=target
            return "hit",P,explored
        finally:
            for f in (ns,tail,hit,cover):f.cache_clear()

    def solve(self,budget,rollouts=8,seconds=None,reverse_budget=0):
        deadline=monotonic()+seconds if seconds is not None else float("inf")
        init=self.prefix+self.initial
        rng=random.Random(20261212)
        tries=[self.rollout(self.root,t if t<2 else 2,rng) for t in range(rollouts)]
        q,path=max(tries)
        best=init+q;order=self.initial_order+path
        for trial in range(3*rollouts):
            q,path=self.reverse_rollout(trial%4,rng)
            if q>best:best,order=q,path
        expanded=set()
        heap=[]
        def enqueue(S,g,P,cap):
            u=min(cap,g+self.upper(S))
            if u>best:heappush(heap,(-u,-g,S,P))
        enqueue(self.root,init,self.initial_order,init+self.upper(self.root))
        seen={self.root:init}
        processed=0
        while heap and processed<budget and monotonic()<deadline:
            neg,ng,S,P=heappop(heap)
            u,g=-neg,-ng
            if u<=best:break
            if g!=seen[S]:continue
            expanded.add(S)
            processed+=1
            q,seq=self.rollout(S)
            if g+q>best:best,order=g+q,P+seq
            for T,step,actions in self.children(S):
                h=g+step
                if T==self.full:
                    if h>best:best,order=h,P+actions
                elif h>seen.get(T,-1):
                    seen[T]=h
                    enqueue(T,h,P+actions,u)
        ub=self.exact_upper_from_cut(expanded)
        miss=[]; used=0
        while best<ub and used<reverse_budget and monotonic()<deadline:
            requested=reverse_budget-used
            status,P,calls=self.reverse_threshold(ub,requested)
            used+=calls
            if status=="miss":
                miss.append([ub,requested,calls]);ub-=1
            elif status=="hit":
                best,order=self.score(P),P
                assert best==ub
            else:
                break
        assert self.score(order)==best<=ub
        return dict(n=self.n,originals=self.H,rank_depth=self.rank_depth,budget=budget,
                    lower=best,upper=ub,expansions=processed,
                    expanded=[hex(s) for s in sorted(expanded)],reverse_misses=miss,reverse_nodes=used,order=[b.bit_length()-1 for b in order])

def verify(C):
    if not __debug__:raise RuntimeError("Run the verifier without python -O")
    P=Instance(C["n"],C["originals"],C["rank_depth"])
    states=set(map(lambda h:int(h,16),C["expanded"]))
    assert all((s&~P.full)==0 and P.close(s)[0]==s for s in states)
    order=tuple(1<<i for i in C["order"] if 0<=i<len(P.A))
    assert len(order)==len(C["order"])
    assert P.score(order)==C["lower"]
    U=P.exact_upper_from_cut(states)
    for target,limit,count in C.get("reverse_misses",[]):
        assert target==U
        s,_,actual=P.reverse_threshold(target,limit)
        assert s=="miss" and actual==count
        U-=1
    assert U==C["upper"]
    assert C["lower"]<=C["upper"]
    return (C["lower"],C["upper"])

EX=[(int(z[0]),int(z[1])) for z in "03 04 05 06 07 12 14 15 16 17 23".split()]
if __name__=="__main__":
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument("--n",type=int,default=9)
    a.add_argument("--graph",help="JSON array of original [u,v] pairs; default is the prior eight-point prefix plus isolates")
    a.add_argument("--budget",type=int,default=100)
    a.add_argument("--rank-depth",type=int,default=1,help="-1 skips reverse ranks; otherwise bound through this many insertions")
    a.add_argument("--seconds",type=float,help="soft walltime checked between search expansions")
    a.add_argument("--reverse-budget",type=int,default=0)
    a.add_argument("--out")
    a.add_argument("--verify")
    args=a.parse_args()
    if args.verify:
        with open(args.verify) as f:C=json.load(f)
        print("VERIFIED",verify(C))
    else:
        H=EX
        if args.graph:
            with open(args.graph) as f:H=json.load(f)
        P=Instance(args.n,H,args.rank_depth)
        C=P.solve(args.budget,seconds=args.seconds,reverse_budget=args.reverse_budget)
        if args.out:
            with open(args.out,"w") as f:json.dump(C,f,indent=2)
        print(C["lower"],C["upper"],C["expansions"])
