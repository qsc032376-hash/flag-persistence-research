# J1 · An orientation-free necessary hole in the peeled core

Use unordered pair units and limiting designated lifetimes. This is a gap from the unrestricted supremum $C_*$, not an absolute upper below $B_*$. The input is the balanced chronological table in Junqi PR9, commit 7c808e7, workstreams/junqi/e5-cap/CAP.md (1) and the joint table immediately below it; the largest upper there is .18555035, which we round up to $U=.185557$. We use the certified lower $B=.0437272942214410<B_*\le C_*$.

## Statement

Let $X,Y$ be independent core parts with masses $0<x\le y$. Let $E$ be all remaining vertices with mass $e=1-x-y$, $s=y-x$, $z=xy$, and $D$ be the missing $XY$ mass. Suppose each remaining core vertex misses at most .16 of its opposite core side and $D/z\le.065$. Write $h$ for total original mass and $T$ for $EX$ original mass. Any one of these three conditions implies
$$
 C_*-q>1.99\cdot 10^{-10}:
$$
1. $2e+s\le .105$, with no restriction on $h$;
2. $2e+s\le .11$ and $h\ge .24$;
3. $x\ge .451$, $y\ge .5$, $h\ge .24$, $T\le .001$.

This applies to **any** such decomposition, not only to one prescribed peeling. No condition is placed on exceptional orientations, their internal edges or the number of witnesses in 1 and 2. In Junqi's E6 focused box, the peeled core automatically meets both core assumptions by e6-joint/README.md §1; in particular every sufficiently near maximizer there has $2e+s>.11$, equivalently $2x-e<.89$. This is not a proof that the remaining profiles are empty.

## Derivation

Let $w=x^2+y^2$, $\gamma=(y^2-x^2)/w$. Count credits on disjoint pairs in finite approximants, passing to limits (shared endpoints have negligible mass). Use full prefix credits; conservative credits can be extended before applying the result. Each unordered pair of originals gives one credit during the prefix. For a set $A$ of mass $a$, put $g=1_E-\gamma1_A-(e-\gamma a)$, $r=\int |g|$, $\lambda=1-4e+\gamma(4a-2)$. For each successful comparison write $j$ for its number of $E$ endpoints and $S$ for its number of $A$ endpoints minus two. Write the integral against the credit mass as a sum. The first variation for weighting vertices by $1+tg$ is
$$
 V=\lambda q-\sum(1-j+\gamma S).
$$
The competitor lower bound is obtained by lifting the old successful disjoint comparisons. For rational vertex weights, expand each vertex into independent clones, play each old pair as a whole block and append within-clone pairs last. A new witness prior to an old success would project to an old witness. Pass to general bounded positive weights by approximation. Each successful four-set has at most three pairings, so the symmetrized credit kernel is between 0 and $3/24=1/8$. For each quadratic term the negative part of the product of the two centered factors integrates to $r^2/2$; bound cubic and quartic terms absolutely. Hence
$$
 C_*-q\ge tV-[3(tr)^2+4(tr)^3+(tr)^4]/8.
$$

In both tests below $A\cap(X\cup Y)=X$. At $j=0$, delete the exceptional vertices and project the order. Since the weight $1+\gamma S$ is nonnegative, retained credits can only improve. Core cross originals and cross fills have weight one and the two internal event types have weights $1+\gamma,1-\gamma$. Writing $A',B'$ for normalized internal rewards and $F'\ge0$ for the normalized fill debit as in CAP.md, the projected weighted score is
$$
 (z^2-D^2)/2+(2z^3/w)(A'+B')-z^2F'
 \ \le\ L:=z^2/2+(2z^3/w)U .
$$
Indeed $(1+\gamma)zx^2=(1-\gamma)zy^2=2z^3/w\le z^2$. The same argument works for core caps reached in the limit by using the limiting marked law and the closed cap conditions in the chronological table.

**First direction: $A=X$.** For exactly one exceptional endpoint, positive $S$ only occurs for an $EX$ original paired with an $XX$ event, at cost at most $\gamma T x^2/2$. For $j\ge2$, $S\le0$ and the coefficient is at most $-1$. In particular all pairs among the mass $P=h-z+D$ of originals touching $E$ save at least $P^2/2$. Thus
$$
 V\ge\lambda q-L+P^2/2-uT,\qquad u=\gamma x^2/2.
$$
For $h\ge H$, $\beta\ge0$ and $0\le v\le1$, use $T\le P$, $T\le ex$ and complete the square:
$$
 P^2/2-uT\ge \beta(H-z)-(\beta+vu)^2/2-(1-v)uex.
$$
The exact check below certifies that substituting this and putting $q=B$ on the right gives more than .000004 in both triangles 1 and 2. Its choices of $v,\beta$ are constants in each angular sector, not interpolations.

**Second direction: $A=X\cup E$.** For exactly one exceptional endpoint and an original crossing to $Y$, positive $S$ requires an $E,X,X',Y$ tuple. Count only $XY$ or $X'Y$ originals paired with the opposite $EX'$ or $EX$ event, and $EY$ originals paired with $XX'$. If all three $Y$ spokes are original then only the earliest of the three internal events can yield such a credit: it kills the two spokes at its endpoints. Otherwise there are at most two such credits. If $P_Y$ denotes $EY$ original mass, the all-three-original tuples have mass at least $P_Y x^2/2-e x D$, by the union bound on a missing $XY$ spoke. Thus the total positive count of this type is at most $exz-P_Yx^2/2+exD$. This improves the old $exz$ estimate for concentrated holes. An $EX$ original costs at most $T(x^2+z)$ before multiplying by $\gamma$ ($S=2$ on $XX$ and $S=1$ on $XY$). For $j\ge2$ the coefficient is nonpositive; all $EY$ original pairs have coefficient $-1$. Consequently
$$
 V\ge\lambda q-L+P_Y^2/2+\gamma[P_Yx^2/2-ex(z+D)-T(x^2+z)] .
$$
In case 3, $P_Y\ge p+D$ with $p=.24-z-e^2/4-.001$ by Mantel inside $E$. Use the tangent $P_Y^2/2\ge .27 eP_Y-(.27e)^2/2$. Since $x/2\ge e$, the resulting coefficient of $D$ is nonnegative. For $e\le.007$ case 1 applies by $2e+s=1-2x+e$; for larger $e$ the final triangle in the code verifies the same .000004 margin after setting $q=B$.

In these regions $\gamma\le 2s/(1-e)\le .233$, $e\le.055$, $0\le\lambda\le1$ and $r\le2e(1-e)+2\gamma a(1-a)<.23$. At $t=.0001$ the weights are positive. Since $q\ge B-(C_*-q)$, the result follows from
$$
 C_*-q\ \ge\
 \frac{.000004t-[3(.23t)^2+4(.23t)^3+(.23t)^4]/8}{1+t}
 >1.99\cdot10^{-10}.
$$

## Exact check

The variables E,S in the program are **simplex coordinates** (not populations), nonnegative with E+S at most one. All entries in the degree-14 triangular Bernstein basis are checked positive after clearing $w^2$ or $w$. The coefficient of the monomial E to power l times S to power k at index (i,j) is $\binom{i}{l}\binom{j}{k}/[\binom{N}{l}\binom{N-l}{k}]$, from factorial moments of the multinomial distribution. This proves positivity on the whole closed simplex.

```python
from sympy import symbols, Poly, Rational as F
from math import comb
E,S=symbols("E S")
B=F(".0437272942214410")
U=F(".185557")
def proof(d,H,i,n,N=14):
    s0,s1=d*i/n,d*(i+1)/n
    y0=(s0+s1)/2
    e0=(d-y0)/2
    a=(1-e0-y0)/2;b=a+y0
    u0=(b*b-a*a)*a*a/(2*(a*a+b*b))
    v=min(1,e0*a/u0)
    beta=max(0,H-a*b-v*u0)
    s=s0*E+s1*S
    e=(d*(E+S)-s)/2
    x=(1-e-s)/2;y=x+s;z=x*y
    w=x*x+y*y;g=y*y-x*x;u=g*x*x/2
    A=((1-4*e)*w+g*(4*x-2))*B-z*z*w/2-2*z**3*U
    p=(A+w*(beta*(H-z)-F(".000004"))-(1-v)*u*e*x)*w-(beta*w+v*u)**2/2
    return bern(p,N)
def bern(p,N):
    t=Poly(p,E,S).terms()
    assert all(l+k<=N for (l,k),c in t)
    return min(sum(c*F(comb(i,l)*comb(j,k),comb(N,l)*comb(N-l,k))
                   for (l,k),c in t if l<=i and k<=j)
               for i in range(N+1) for j in range(N-i+1))
for d,H,n in ((F(".105"),0,8),(F(".11"),F(".24"),11)):
    vals=[proof(d,H,i,n) for i in range(n)]
    print(d, H, [round(float(z)*1e6,5) for z in vals])

    assert min(vals)>0
x=F(".451")+F(".042")*E
y=F(".5")+F(".042")*S
e=1-x-y;z=x*y;w=x*x+y*y;g=y*y-x*x
p=F(".24")-z-e*e/4-F(".001")
bet=F(".27")*e
A=((1-4*e)*w+g*(2-4*y))*B-z*z*w/2-2*z**3*U
V=A+w*(bet*p-bet*bet/2-F(".000004"))+g*(p*x*x/2-e*x*z-F(".001")*(x*x+z))
print(float(bern(V,14)))
assert bern(V,14)>0

```
