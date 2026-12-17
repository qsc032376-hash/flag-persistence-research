"""Exact new five-vertex regressions for the monotone score interface."""
from fractions import Fraction as Q
from itertools import combinations, permutations
from weighted_score import envelope
import json


def value(h, V, mus, z, theta, caps, w, t):
    beta = [a*b/(1-2*c) for a,b,c in zip(w,theta,z)]
    D = sum(a*((1-b)*u-2*h*c*b/(1-2*c))
            for a,b,c,u in zip(w,theta,z,caps))
    A,E,B = envelope(h,V,mus,beta)
    return D+A+(t*E+B/t)/2


def gradient(h,V,mus,z,theta,caps,w,t):
    delta = [a-b for a,b in zip(mus,mus[1:])]
    M = sum(delta)
    c = [a/(1-2*b) for a,b in zip(theta,z)]
    beta = [a*b for a,b in zip(c,w)]
    b = [sum(beta[j:],Q(0)) for j in range(1,len(mus))]
    bar = sum(a*x for a,x in zip(delta,b))/M
    return [(1-theta[i])*caps[i]-2*h*z[i]*c[i]
            +c[i]*(2*h*mus[i]-V+V*sum(delta[:i])/M
            +sum(a*(x-bar) for a,x in zip(delta[:i],b[:i]))/t)
            for i in range(len(w))]


def main():
    n=5
    edges=list(combinations(range(n),2))
    originals=[{tuple(sorted((i,(i+1)%5))) for i in range(5)},
               {(i,j) for i in range(2) for j in range(2,5)}]
    counts=dict(orders=0,partitions=0,transport_checks=0,score_checks=0,gradient_checks=0)
    for H in originals:
        assert not any(set(combinations(v,2))<=H for v in combinations(range(n),3))
        h=Q(len(H),n*n)
        f=[Q(sum(v in e for e in H),n) for v in range(n)]
        V=sum((x-2*h)**2 for x in f)/n
        prefix=h*h/2+h/(2*n*n)
        for order in permutations(set(edges)-H):
            states=[set(H)]
            for e in order: states.append(states[-1]|{e})
            live=[]
            omissions=[]
            for J in states:
                ns=[{u for u in range(n) if tuple(sorted((u,v))) in J} for v in range(n)]
                live.append(Q(sum(not(ns[u]&ns[v]) for u,v in H),n*n))
                omissions.append([1-Q(len(s),n) for s in ns])
            score=prefix+sum(live[1:])/ (n*n)
            counts['orders']+=1
            for ids in (list(range(len(states))),[0,0,2,len(states)-1]):
                ms=[omissions[i] for i in ids]
                mus=[sum(m)/n for m in ms]
                ls=[live[i] for i in ids[:-1]]
                ds=[(a-b)/2 for a,b in zip(mus,mus[1:])]
                k=len(ds)
                z=[min(min(m),Q(1,4)) for m in ms[:-1]]
                theta=[Q(i%3,2) for i in range(k)]
                caps=[h]*k
                counts['partitions']+=1
                for mode in range(3):
                    w=list(ds)
                    if mode==1:
                        w=[sum(ds)]+[Q(0)]*(k-1)
                    if mode==2:
                        for i in range(1,k):
                            w[i-1]+=ds[i]/2
                            w[i]-=ds[i]/2
                    R=[sum(w[:j+1])-sum(ds[:j+1]) for j in range(k-1)]
                    assert all(x>=0 for x in R) and sum(w)==sum(ds)
                    gain=sum((a-b)*l for a,b,l in zip(w,ds,ls))
                    assert gain==sum(r*(a-b) for r,a,b in zip(R,ls,ls[1:]))>=0
                    counts['transport_checks']+=1
                    for t in (Q(1,10),Q(1),Q(10)):
                        assert score<=prefix+value(h,V,mus,z,theta,caps,w,t)
                        counts['score_checks']+=1
                    # Central differences are exact for this quadratic,
                    # including algebraic evaluations outside the weight polytope.
                    t=Q(3,7)
                    g=gradient(h,V,mus,z,theta,caps,w,t)
                    for i in range(k):
                        eps=Q(1,100)
                        plus,minus=list(w),list(w)
                        plus[i]+=eps
                        minus[i]-=eps
                        assert g[i]==(value(h,V,mus,z,theta,caps,plus,t)
                                      -value(h,V,mus,z,theta,caps,minus,t))/(2*eps)
                        counts['gradient_checks']+=1
    d=[Q(1,10)]*2
    U=[Q(1,10),Q(1,5)]
    w=[Q(1,5),Q(0)]
    lam=Q(1,10)
    u=[Q(0),Q(1,10)]
    v=Q(0)
    assert U==[lam+u[0]+v,lam+u[1]]
    assert all(a*b==0 for a,b in zip(u,w)) and v*(w[0]-d[0])==0
    before=sum(a*b for a,b in zip(d,U))
    after=sum(a*b for a,b in zip(w,U))
    assert before==Q(3,100) and after==Q(1,50)
    print(json.dumps(counts,sort_keys=True))
    print('PASS monotone transport identities, finite mixed score bounds and exact quadratic gradients')
    print('PASS rational optimality certificate: abstract cap cost',before,'->',after)
    print('No new annular gap or graph counterexample certified')


if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    main()
