from functools import lru_cache
from itertools import product
from math import comb
import csv
from pathlib import Path
from profile_dp import profiles,bip,upper
out=Path(__file__).parent

@lru_cache(None)
def transitions(a,c,i,P):
    A,C,u,xC=P;xA=a-A;res=set()
    # AA edges; newly active large endpoints r, previously protected endpoints s
    for r in range(3):
        for s in range(3-r):
            if r<=A and s<=u and 2-r-s<=xA-u:
                res.add((A-r,C,u-s,xC))
    # AC edges
    for r,t in product(range(2),repeat=2):
        if r<=A and t<=C and (r or xA) and (t or xC):res.add((A-r,C-t,u+r,xC+t))
    # CC edges
    for t in range(3):
        if t<=C and 2-t<=xC:res.add((A,C-t,u,xC+t))
    return tuple(sorted(res.intersection(profiles(a,c,i+1))))

def solve(a,b,c,e):
    p=a+c;q=b+e;l=c*e;h=p*q-l;I=comb(p,2);J=comb(q,2)
    P0=(a,c,0,0);Q0=(b,e,0,0); neg=-10**20
    @lru_cache(None)
    def tail(i,j):
        # Canonical complete bipartite continuation, excluding current state.
        if i==I and j==J:return 0
        from profile_dp import k
        z=neg
        if i<I:z=max(z,(p-k(i+1))*(q-k(j))+tail(i+1,j))
        if j<J:z=max(z,(p-k(i))*(q-k(j+1))+tail(i,j+1))
        return z
    @lru_cache(None)
    def f(i,j,z,P,Q):
        A,C,u,xC=P;B,E,v,yE=Q
        if z>e*xC+c*yE-xC*yE:return neg
        if z==l:
            return (A+C)*(B+E)+tail(i,j)
        # Incomplete columns/rows: every extra surviving protected edge needs a missing CE witness.
        live=A*B+A*E+C*B+u*min(E,l-z)+v*min(C,l-z)
        best=neg
        if i<I:
            for pp in transitions(a,c,i,P):best=max(best,f(i+1,j,z,pp,Q))
        if j<J:
            for qq in transitions(b,e,j,Q):best=max(best,f(i,j+1,z,P,qq))
        best=max(best,f(i,j,z+1,P,Q))
        return live+best
    val=h*(h-1)//2+f(0,0,0,P0,Q0)
    return val,f.cache_info().currsize

def main():
    rows=[]
    for r in list(csv.DictReader(open(out/'profile_bounds.csv')))[:57]:
        a,b,c,e=map(lambda x:int(r[x]),'abce');actual=int(r['exact']) if r['exact'] else None;U=int(r['profile_upper']);K=int(r['complete_opt']);M,S=solve(a,b,c,e)
        if actual is not None:assert M>=actual
        assert M<=U
        rows.append([a,b,c,e,actual if actual is not None else '',U,M,K,K-M,S]);print('case',a,b,c,e,'bound',M,'gap',K-M,'states',S,flush=True)
    with (out/'monotone_bounds.csv').open('w') as f:
        w=csv.writer(f);w.writerow('a b c e exact previous_upper monotone_upper complete_opt certified_gap states'.split());w.writerows(rows)
    print('Strict certificates:',sum(r[8]>0 for r in rows[:56]),'/56');print('Exact matches:',sum(r[4]==r[6] for r in rows[:56]));print('Total states:',sum(r[-1] for r in rows))
if __name__=='__main__':main()
