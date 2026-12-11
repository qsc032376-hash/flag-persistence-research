"""Independent labeled-state DP on small cases, and a fill-first check on every single rectangle."""
from functools import lru_cache
from itertools import combinations
from math import comb,isqrt
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent


def fill_rectangle(p,q,x,y):
    # Smallest number of nonisolated vertices that carry i distinct internal edges.
    def inactive(m,i):
        if not i: return m
        r=(1+isqrt(1+8*i))//2
        return m-r-(comb(r,2)<i)
    d={}
    h=p*q-x*y
    for i in range(comb(p,2)+1):
        for j in range(comb(q,2)+1):
            u,v=inactive(p,i),inactive(q,j)
            alive=u*v-max(0,x+u-p)*max(0,y+v-q)
            if i+j==0: d[i,j]=h*(h+1)//2+h*x*y
            else: d[i,j]=alive+max(d[k] for k in [(i-1,j),(i,j-1)] if k in d)
    return d[comb(p,2),comb(q,2)]


def labeled(g):
    n=len(g)
    H={e for e in combinations(range(n),2) if g[e[0]][e[1]]=="o"}
    missing=sorted(set(combinations(range(n),2))-H)
    bit={f:1<<i for i,f in enumerate(missing)}
    F=sum(bit[f] for f in missing if g[f[0]][f[1]]=="f")
    end=(1<<len(missing))-1
    lives=[0]*(end+1)
    nbs=[0]*n
    for a,b in H:
        nbs[a]|=1<<b
        nbs[b]|=1<<a
    # Gray code means each step inserts or removes one edge. Recount all common-neighbor tests.
    old=0
    for u in range(end+1):
        s=u^(u>>1)
        if u:
            a,b=missing[(s^old).bit_length()-1]
            nbs[a]^=1<<b
            nbs[b]^=1<<a
        lives[s]=sum(nbs[a]&nbs[b]==0 for a,b in H)
        old=s
    neg=-10**9
    arbitrary,front,relative=([neg]*(end+1) for _ in range(3))
    arbitrary[0]=front[0]=len(H)*(len(H)+1)//2
    relative[0]=0
    for s in range(end):
        missing_bits=end^s
        while missing_bits:
            v=missing_bits&-missing_bits
            missing_bits^=v
            t=s|v
            arbitrary[t]=max(arbitrary[t],arbitrary[s]+lives[t])
            if front[s]!=neg and ((v&F) or s&F==F):
                front[t]=max(front[t],front[s]+lives[t])
            delta=lives[t]-(len(H) if v&F else lives[t|F])
            relative[t]=max(relative[t],relative[s]+delta)
    return arbitrary[end],front[end],relative[end]


def main():
    data=json.loads((HERE/"rectangle_certificates.json").read_text())
    count=checks=0
    for c in data:
        if c["name"].startswith("rect-"):
            args=map(int,c["name"].split("-")[1:])
            assert fill_rectangle(*args)==c["fill_first"]
            count+=1
        if len(c["graph"])<=7:
            assert labeled(c["graph"])==(c["arbitrary"],c["fill_first"],c["max_relative_gain"])
            checks+=1
    print("Independent labeled chronology check:",checks,"cases.")
    print("Independent compressed completion-first check:",count,"rectangles.")


if __name__=="__main__":
    if not __debug__: raise SystemExit("run without -O")
    main()
