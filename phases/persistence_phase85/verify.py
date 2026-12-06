#!/usr/bin/env python3
"""Exact finite checks of robust-pair completion. Standard library only."""
from itertools import combinations
from fractions import Fraction as F
from random import Random
from pathlib import Path
import csv
RNG=Random(851888)
OUT=Path(__file__).resolve().parent

def edge(u,v): return (u,v) if u<v else (v,u)
def ceil(x): return -(-x.numerator//x.denominator)
def robust(A,B,H,eps):
    a,b=ceil(eps*len(A)),ceil(eps*len(B))
    for X in combinations(A,a):
        if sum(all(edge(u,v) not in H for u in X) for v in B)>=b: return False
    return True

def trace(order,H,n):
    adj=[0]*n; live=set(); out=[]
    for u,v in order:
        adj[u]|=1<<v; adj[v]|=1<<u
        if (u,v) in H: live.add((u,v))
        live={e for e in live if not (adj[e[0]]&adj[e[1]])}
        out.append(live.copy())
    return out

def run(case):
    # Four triangle-free templates, including one with an isolated class.
    templates=[(2,[(0,1)]),(4,[(0,1),(1,2),(2,3)]),(5,[(i,(i+1)%5) for i in range(5)]),(8,[(i,j) for i in range(8) for j in range(i+1,8) if (j-i)%8 in (3,4,5)])]
    k,fe=templates[case%len(templates)]; fe={edge(*e) for e in fe}
    # Isolated exceptional class allows genuinely outside-template prefix edges.
    if case%3==0:k+=1
    eps=F(1,3) if case%2==0 else F(1,4)
    sizes=[RNG.randint(5,8) for _ in range(k)]
    classes=[]; c=[]; n=0
    for i,m in enumerate(sizes):classes.append(list(range(n,n+m)));c.extend([i]*m);n+=m
    J={edge(u,v) for i,j in fe for u in classes[i] for v in classes[j]}
    H=set()
    for i,j in sorted(fe):
        E=[edge(u,v) for u in classes[i] for v in classes[j]]
        # Greedily remove edges while preserving the exact rectangle property.
        RNG.shuffle(E); X=set(E)
        for e in E:
            if RNG.random()<.75:
                X.remove(e)
                if not robust(classes[i],classes[j],X,eps):X.add(e)
        H.update(X)
        assert robust(classes[i],classes[j],H,eps)
    good=H.copy()
    allE=set(combinations(range(n),2)); adj=[set() for _ in range(n)]
    for u,v in H:adj[u].add(v);adj[v].add(u)
    candidates=sorted(allE-J);RNG.shuffle(candidates)
    # Add some outside-template prefix edges without creating a triangle.
    if case%3==0:
        for u,v in candidates[:max(1,n)]:
            if not adj[u]&adj[v] and RNG.random()<.4:
                H.add((u,v));adj[u].add(v);adj[v].add(u)
    assert H&J==good
    assert all(not(adj[u]&adj[v]) for u,v in H)
    bad=H-J
    prefix=sorted(H);suffix=sorted(allE-H);RNG.shuffle(prefix);RNG.shuffle(suffix);order=prefix+suffix
    old=trace(order,H,n);pos={f:t for t,f in enumerate(order)}
    neigh=[set() for _ in range(k)]
    for i,j in fe:neigh[i].add(j);neigh[j].add(i)
    tau={};weak=[]
    for t,live in enumerate(old):
        count={}
        for u,v in live&good:
            for x,y in ((u,v),(v,u)): count[x,c[y]]=count.get((x,c[y]),0)+1
        wk=set()
        for u,v in live&good:
            if count[u,c[v]]<eps*sizes[c[v]] or count[v,c[u]]<eps*sizes[c[u]]:wk.add((u,v))
        weak.append(wk)
        assert len(wk)<=eps*n*n
        if t>=len(H)-1:
            for (u,i),num in count.items():
                if num>=eps*sizes[i]:
                    for j in neigh[i]:
                        assert j not in neigh[c[u]]
                        tau[u,j]=t
    R=set()
    for (u,j),t in tau.items():
        rr={edge(u,z) for z in classes[j] if z!=u and edge(u,z) not in J and pos[edge(u,z)]<=t}
        assert len(rr)<eps*sizes[j]
        R.update(rr)
    assert len(R)<=eps*n*n
    moved=bad|R
    neworder=[f for f in order if f in good]+[f for f in order if f in J-good]+[f for f in order if f not in J and f not in moved]+[f for f in order if f in moved]
    assert len(neworder)==len(allE) and set(neworder)==allE and set(neworder[:len(J)])==J
    new=trace(neworder,J,n);newpos={f:t for t,f in enumerate(neworder)}
    checks=0;loss=0;discarded=0
    for t,f in enumerate(order):
        now=new[newpos[f]]
        for e in old[t]:
            if e not in now:loss+=1
            if e not in good or f in moved or (f not in J and e in weak[t]):
                discarded+=1;continue
            assert e in now,(case,e,f)
            checks+=1
    qh=sum(map(len,old));qj=sum(map(len,new));N=len(allE)
    bound=(len(bad)+eps*n*n)*(N+len(H))
    assert loss<=discarded<=bound and qh-qj<=bound
    return [case,n,k,str(eps),len(H),len(J-good),len(bad),len(R),len(order),checks,qh,qj,loss,str(bound)]

if __name__=='__main__':
    rows=[run(i) for i in range(120)]
    with (OUT/'tests.csv').open('w') as f:
        w=csv.writer(f);w.writerow(['case','n','classes','epsilon','prefix_edges','missing_template_edges','bad_edges','postponed_edges','events','preserved_pair_checks','Q_H','Q_J','actual_lost_pairs','bound']);w.writerows(rows)
    # Exact core extraction constants (tau=.34, h=.1945).
    h=F(389,2000);tau=F(17,50)
    rho2=(h-tau/2)/(F(1,4)-tau/2)
    assert rho2==F(49,160)
    assert tau/(3*tau-1)==17
    msg='\n'.join([f'Cases: {len(rows)}',f'Events: {sum(r[8] for r in rows)}',f'Preserved pairs individually checked: {sum(r[9] for r in rows)}',f'Missing template edges total: {sum(r[5] for r in rows)}',f'Bad prefix edges total: {sum(r[6] for r in rows)}',f'Postponed outside edges total: {sum(r[7] for r in rows)}',f'Cases with Q_J < Q_H: {sum(r[11]<r[10] for r in rows)}',f'Maximum n: {max(r[1] for r in rows)}','Core bound rho^2 >= 49/160, Andrasfai index <=17 for tau=.34','All assertions passed.'])+'\n'
    print(msg,end='');(OUT/'verification.txt').write_text(msg)
