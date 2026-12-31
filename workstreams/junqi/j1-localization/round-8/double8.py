"""H39. Unit ranks on a biclique with one isolate."""
from fractions import Fraction as Q
from itertools import combinations, permutations, product

if not __debug__:
    raise RuntimeError("assertions required")

a,b = Q(".00002"),Q(".001")
e = 1-a-b
assert 40*a<=b and (a*a+b*b)/(2*e*a)<=Q(".03")
assert Q(".53")==Q(1,2)+Q(".03")
assert Q(1,4)-4*Q(".53")/40>0
assert (Q(7,8)-Q(5,8))**2/2>Q(".03")
assert (Q(1,2)-Q(3,8))*(1-Q(7,8))==Q(1,64)
print("core",a,b,"isolates",e,"slope >=",Q(1,4)-Q("2.12")/40,
      "double mass >",a*b/64)

part=[0,0,1,1,1]
W=set(product(range(2),range(2,4)))
E=sorted(set(combinations(range(5),2))-W)


def pair(i,j):
    return tuple(sorted([i,j]))


lists={g:[(pair(g[0],z),pair(g[1],z)) for z in range(5) if z not in g] for g in W}


def legal(r,p):
    return all(max(p.get(i,0),p.get(j,0))>=r[g] for g in W for i,j in lists[g])


count=both=joint=benefit=clip=neutral=0
for order in permutations(sorted(W)):
    r={g:i+1 for i,g in enumerate(order)}
    T=[max([r[g] for g in W if v in g]+[0]) for v in range(5)]
    for kind in range(3):
        p={(i,j):max(T[i],T[j]) if j!=4 or part[i]!=kind else 0 for i,j in E}
        assert legal(r,p)
        for u in range(3):
            Z={i for i in E if p[i]>u}
            eligible={g:[{i for i in L if p.get(i,0)>=r[g]} for L in lists[g]]
                      for g in W if r[g]>u}

            def forced(X):
                return {g for g,H in eligible.items() if any(L<=X for L in H)}

            for bits in product([0,1], repeat=len(Z)):
                X={i for i,c in zip(sorted(Z),bits) if c}
                Y={i for i in X if part[i[0]]==part[i[1]]}
                A=forced(X)
                D=forced(Y)&forced(X-Y)
                C=A-(forced(Y)|forced(X-Y))
                assert len(A)==len(forced(Y))+len(forced(X-Y))-len(D)+len(C)
                both+=bool(D)
                joint+=bool(C)

                def new(s,lo):
                    if s<=u:
                        return s
                    t=sum(r[g]<=s for g in A)
                    return u+t if lo else s+len(A)-t

                R={g:new(r[g],g in A) for g in W}
                P={i:new(p[i],i in X) for i in E}
                assert set(R.values())==set(r.values()) and legal(R,P)
                gross=sum(p[i]-u for i in X)
                K=sum((i in X)==(p[i]>=r[g]) for g in A for i in Z)
                gain=sum(p.values())-sum(P.values())
                assert gain==gross-K>=gross-len(Z)*len(A)
                def before(pool,g):
                    return sum(p[i]<r[g] for i in pool)

                def single(pool):
                    return sum(p[i]-u for i in pool)-sum(
                        before(Z,g)+len(pool)-2*before(pool,g) for g in forced(pool))

                overlap=sum(before(Z,g) for g in D)
                charge=sum(before(Z,g)+len(X)-2*before(X,g) for g in C)
                other=sum(2*before(X-H,g)-len(X-H)
                          for H in (Y,X-Y) for g in forced(H)-D)
                left,right=single(Y),single(X-Y)
                assert gain==left+right+overlap-charge+other
                if left==right==0 and D and not C and gain>0:
                    if not neutral:
                        print("neutral singles, strict union",order,kind,u,sorted(X),sorted(D),gain)
                    neutral+=1
                assert len(A)*len(Z)-K>=sum(min(sum(r[g]<=p[i] for g in A),
                                                     sum(r[g]>p[i] for g in A)) for i in Z)
                benefit+=gain>0
                count+=1
                # Multiple levels, ties and a zero target.
                L={i:(u if i in X else p[i]//2) for i in E}
                s={g:min([r[g]]+[max(L.get(i,0),L.get(j,0)) for i,j in lists[g]]) for g in W}
                R={g:i+1 for i,g in enumerate(sorted(W,key=lambda g:(s[g],r[g])))}
                P={i:sum(s[g]<=L[i] for g in W) for i in E}
                assert legal(R,P)
                assert sum(p.values())-sum(P.values())==sum(
                    p[i]-L[i]-sum(s[g]<=L[i]<r[g] for g in W) for i in E)
                clip+=1
assert min(both,joint,benefit)>0
print("unit-rank tests",count,"with overlap",both,"joint-only",joint,
      "positive savings",benefit,"multilevel",clip,"neutral",neutral)

t=Q(1,10)
q0,q1=3*t,2*t
common=t*q1*3*t*t/2
sx=t*q0*t*t/2-common-q1*t**3/2
sy=t*q0*t*t-common-q1*t**3/6
joint=t*q0*3*t*t/2-common
assert sx==-5*q1*t**3/4 and sy==-q1*t**3/6 and joint==Q(".00015")
assert joint-sx-sy==common+q1*t**3*(Q(1,2)+Q(1,6))
print("continuous switches",sx,sy,joint)
