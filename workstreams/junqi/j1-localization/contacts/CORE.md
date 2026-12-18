# A bipartite core is necessary at benchmark score

**Theorem.** Choose $m=4/11$ or $3/8$. In a triangle-free designated
prefix iteratively remove any vertex of degree at most $m$ times
the **current** number of vertices, until none is eligible. If the
terminal graph is empty or nonbipartite then, for every suffix and
$n\ge1000$,
$$
 q_n\le .043725083654649687+1/n .
$$
In particular the limiting upper is strictly below
$B_-=.04372729422144104836<B_*$ by the
[benchmark certificate](../../e6-final/BENCHMARK.md).
If the original density less the peeling correction below exceeds
$.1997$, the constants before $1/n$ improve to $.043723$ for $4/11$
and $.04365$ for $3/8$.

Consequently in any sequence with $\liminf q_n\ge B_*$, eventually
**every** such procedure ends in a nonempty induced bipartite graph
of minimum degree greater than $m$ times its order. Its retained mass
$r$ satisfies
$$
 \liminf r^2\ge
 \begin{cases}1967/7500& m=4/11,\\122/625& m=3/8.\end{cases}
$$
Thus the respective retained proportions eventually exceed $.512$
and $.441$. The two procedures need not have the same terminal set.
Nothing here requires a prescribed cut, minimum initial degree or
a special ordering of the edges incident to removed vertices.

## 1. The terminal template

Use the [rank convention](RANK.md). Write $e=1-r$.
Each removal at time $\tau=j/n$, $0\le j<en$, charges at most
$m(1-\tau)/n$ mass of original edges. Every lost edge is charged
exactly once, for a total at most
$$
 m(1-r^2)/2+\xi,\qquad \xi=me/(2n).
$$
Set $h'=h-\xi$. If $h'\le c=.1997$, demote the last
$\lceil n^2(h-c)_+\rceil$ originals in their block. The corrected
score is at most $U_{\rm low}+(\xi+1/n^2)/2$ by [RANK](RANK.md).
This includes the empty terminal case.

Assume henceforth $h'>c$ and a nonbipartite terminal graph.
We use **Jin's homomorphism theorem** with $k=3$ (G. P. Jin,
*Triangle-free graphs with high minimal degrees*, Combin. Probab.
Comput. 2 (1993), 479–490, also
[Theorem A here](https://arxiv.org/abs/1001.2070)).
The threshold is strict, $\delta(G)>4|G|/11$. The target is
the complement of the square of the eight-cycle, equivalently the
graph on $\mathbb Z/8$ with differences $\pm1,4$ after multiplication
by 3. If all classes are occupied, let $x_i$ be their masses in
**terminal** units, $d_i$ the sum of neighboring masses there.
Then $d_i\ge4/11$, $\sum d_i=3$ and
$d_{i-1}+d_i+d_{i+1}=1+x_i$. The total excess over $4/11$ is
$1/11$, so $x_i\le2/11$ and the completed template has density
$$
 \tfrac12\sum x_i d_i\le(4/11+2/121)/2=23/121<c .
$$
Combining with the removal bound contradicts $h'>c$, since
$m/2<c$ too. If a class is unused, rotate it to 0. The images
$1,2,3,4,0,1,2$ for $1,\ldots,7$ define a homomorphism to
the ordinary five-cycle. Every cycle class must now be occupied,
since a proper induced subgraph of that cycle is bipartite.

Return to whole-graph units. Write $w_i$ for the five masses,
$d_i=w_{i-1}+w_{i+1}=mr+s_i$, $s_i\ge0$, and put
$E=2-5m$, $g=3m-1$. Then
$$
 \sum s_i=Er,\qquad
 w_i=gr+s_{i-1}+s_i+s_{i+1}\le(1-2m)r .
$$
The identity follows by adding three consecutive $d$'s. The
consecutive rectangles together have mass
$\sum w_i d_i/2\le H r^2$ where
$H=[m+(1-2m)E]/2=1-4m+5m^2$. Define
$$
 L(r)=m/2+(H-m/2)r^2,\qquad d=L(r)-h'.
$$
Thus $d$ dominates the total holes in those rectangles, with
$0\le d\le H-c$ and $r>.84$ since $L(.84)<c$. Within the
terminal graph each vertex of type $i$ misses at most $s_i$ of
its two neighboring classes.

## 2. Three disjoint supplies of strong pairs

For $0<\gamma\le\min(gr,.075)$ we count original nonedges having
at least $\gamma$ common-neighbor mass. The witnesses used below
can all be taken in the terminal graph.

**Two retained endpoints.** A pair in classes $i-1,i+1$ has
common mass at least $w_i-s_{i-1}-s_{i+1}=gr+s_i$.
A pair within class $i$ has at least $mr-s_i\ge 2gr$.
Thus the strong mass here is at least
$(1/2-H)r^2-r/(2n)$.

**One removed endpoint.** Write $t$ for its degree into the
terminal graph, in whole-graph units. Integration over removed
vertices gives
$$
 \int t\ge A=\left[m(1-r^2)/2-d-e^2/4\right]_+ ,
$$
by bounding the two induced graphs separately, using Mantel on
the removed part. For each removed vertex let $s$ be the mass of
retained vertices sharing at least $\gamma$ retained neighbors
with it. These are nonneighbors by triangle-freeness. The sum
of common-neighbor masses over retained vertices is at least
$mrt$ and at most $st+\gamma(r-t-s)$. Hence
$$
 (t-\gamma)s\ge (mr+\gamma)(t-t_0),\qquad
 t_0=\frac{\gamma r}{mr+\gamma}.                                \tag{3}
$$
Using $t\le m$, the integrated bound is
$S_1=((mr+\gamma)A-\gamma re)/(m-\gamma)$.

Here is a second estimate to retain concentration information.
Fix $\lambda=.0375$, $f=.83$ and $P=m(1-fe)$. Put
$$
 C=\min\left\{\frac{mr+\gamma}{\max(Er+\lambda,\gamma+2\lambda)},
        \frac{(mr-d/\lambda)_+}{P-t_0}\right\}.
$$
For all thresholds used below, $P>t_0$ and $C\le3$
($P>.315$, $t_0\le .075/(4/11+.075)<.172$).
We claim $s\ge C(\min(t,P)-t_0)$. For
$t\le\max(Er+\gamma+\lambda,2\gamma+2\lambda)$ this follows
from (3) when $t>t_0$ by bounding $t-\gamma$ above, and
otherwise from nonnegativity.

For larger $t$, let $t_i$ be its contacts in class $i$.
If $t_i>0$, independence of the contacts gives
$t_{i-1}+t_{i+1}\le s_i$. Summing over occupied types bounds
the total contact mass on types with an occupied neighbor by
$Er$. If at most one occupied type is isolated, the bound on
$t$ forces a type with contact mass exceeding $\gamma+\lambda$.
If two are isolated they are the only occupied types, by the
five-cycle, and the same conclusion follows from $t>2\gamma+2\lambda$.
The two classes neighboring that large contact type have mass
at least $mr$. Each of their vertices failing the common-neighbor
test misses at least $\lambda$ mass of contacts in that type.
For this fixed removed vertex these absent pairs are distinct,
so $s\ge mr-d/\lambda$. This proves the claim. Reusing the
uniform bound $d$ for different removed vertices weakens each
lower bound on **different** pairs. It does not sum their missing
pairs as disjoint or deduct $d$ multiple times from the score.

The deletion time gives $t\le m(1-\tau)$, whence
$$
 \int(t-P)_+\le mf^2e^2/2+mfe/n
$$
by the left sum of the decreasing function $m(fe-\tau)_+$.
The mixed strong mass is at least $S-3mfe/n$, where
$$
 S=\max\{0,S_1,C(A-et_0-mf^2e^2/2)\}.
$$

**Two removed endpoints.** Their common retained degree, integrated
over ordered pairs including the diagonal, is the integral of
squared removed degrees over retained vertices. It is at least
$A^2/r$ by Cauchy. Pointwise the common mass is at most $m$.
Thus the unordered strong mass here is at least $V-e/(2n)$ for
$$
 V=\frac{[A^2/r-\gamma e^2]_+}{2(m-\gamma)}.
$$
Subtract the three supplies from $1/2-h-1/(2n)$. The diagonal
corrections cancel and $3mfe<2$. Therefore
$$
 W_\gamma\le
 \left[(1-m)(1-r^2)/2+d-S-V\right]_+ +2/n .                    \tag{4}
$$

## 3. Continuous certificate and finite errors

Take $X=.194$, $Y=h'-X=L(r)-d-X$ and use [RANK (2)](RANK.md)
with $x=\lfloor X n^2\rfloor/n^2$. Use thresholds
$.03,.05,.06,.07,.075$ on successive rank intervals ending at
$.001,.002,.003,.004,Y$. Through $Y$ the score bound before
finite errors is
$$
 .0434+Y^2/2+\int_0^Y\left(
 [(1-m)(1-r^2)/2+d-S-V]_++G_{\gamma(y)}(y)\right)dy .          \tag{5}
$$
There is no window approximation. The antiderivative pieces of
$G$ integrate exactly, including the jump. The error from (4)
is at most $2Y/n$. The omitted rank length is at most
$m/(2n)+1/n^2$ and the integrand including $y$ costs at most
$1/2$ there by the trivial time cap. Adding also $h/(2n^2)$
for the self correction gives less than $1/n$ since $Y<.013$.
The same allowance covers the low-density branch in §1.

[leaves.csv](leaves.csv) partitions $[.84,1]\times[0,H-c]$
for each threshold $m$. On $[a,b]\times[l,u]$ one can discard
only $L(b)-l<c$ by density. Otherwise take $Y$ at $b,l$ since
the charges are nonnegative. Lower-bound $A$ at $b,u$ using
$m-(m+1/2)(1-r)>0$. In $S_1$ use $a$ for the positive factor
and $a(1-a)$ as upper bound for $re$. Bound $t_0,P$ by their
endpoint ranges. In $C$ lower-bound the numerators and upper-bound
the denominators, keeping the nonnegative part. Apply the resulting
lower multiplier only to a nonnegative bracket, or take zero.
For $V$ use $r\le b$, $e\le1-a$. All remaining replacements in
(4) are monotone. The [independent replay](verify.py) checks the
entire rectangle by vertical sweeps, and recomputes each rational
upper. Inputs are exact decimals or fractions. No search or
floating point is needed for replay.

| $m$ | Density leaves | Score leaves | Upward ceiling of largest leaf | Used upper |
|---|---:|---:|---:|---:|
| $4/11$ | 30 | 710 | .043722995998 | .043723 |
| $3/8$ | 12 | 34 | .043648835699 | .04365 |

## 4. Consequences for limiting graphs and actual persistence

For a sequence as in the theorem the low-density bound forces
$h'>c$ eventually for all choices. Apply Mantel in the terminal
graph to obtain
$r^2\ge(c-m/2)/(1/4-m/2)$, giving the claimed numbers.

For $V_W\ge B_*$ take a realizing finite sequence by
[Theorem 1](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md).
Pass to a subsequence with retained proportions converging to $r$
and mark the retained sides and deletion ranks on vertices.
The same compact sample argument, adding these vertex marks,
gives a representation on a common extension of $W$. The two
retained color classes have total mass $r$, no internal originals,
and retained degree at least $mr$ almost everywhere there. Indeed
all moments of the retained degree against a color indicator are
sample probabilities of rooted stars with retained leaves, up to
vanishing collisions. Thus the limiting joint degree law preserves
the closed inequality. Likewise the deleted part has time measure
Lebesgue on $[0,1-r]$, and a deleted vertex at time $\tau$ has
degree at most $m(1-\tau)$ into retained or later vertices.
Use the same star test with later ranks and continuous functions
of the center time. The strict time tests have null boundary
on pairs of deleted vertices. This is an existence statement
on an extension, with no claim of canonical graphon peeling.

## 5. The actual free graphs of Betti filtrations

**Corollary.** The eventual peeling conclusion, including the
proportions, holds on the actual full free graphs of any sequence
of flag orders with normalized degree-one total persistence of
liminf at least $B_*$. The fields may vary.

One needs an additional argument. The sampled upper comparison in
[BETTI_BRIDGE §3](../../BETTI_BRIDGE.md) gives $V_W\ge B_*$ at
each cut limit of the **full free graphs**. It does not give a
reward lower bound for the individual free graphs. Nor is a
terminal peeling stable under cut convergence.

For a prefix kernel $U$ put $c_U(x,y)=\int U(x,z)U(y,z)\,dz$
and push forward $(1-U(x,y))\,dx\,dy/2$ by $c_U$ to a measure
$\nu_U$ on $[0,1]$. Its $j$th moment is half the difference
of the homomorphism densities of $K_{2,j}$ and the same graph
with the two centers joined, also for $j=0$. These simple graph
densities are cut-continuous. Polynomial approximation on the
compact interval gives weak convergence of the measures. In the
equal-block representation $\nu_U([0,\gamma))$ differs from
$W_\gamma$ by at most $1/(2n)$ from the diagonal blocks.

Suppose infinitely many free graphs $H_n$ admit a bad terminal
graph. Take a subsequence with cut limit $W$ and convergent scalar
parameters, fixing $m$. Choose prefixes $J_j$ and orders realizing
$V_W$ as in §4. If $\lim h_n\le c$, demoting excess originals of
$J_j$ as in §1 gives $V_W\le U_{\rm low}$. Otherwise §1 forces
the five-cycle case. For each of the five thresholds and any fixed
$0<\epsilon<.03$, weak convergence at closed and open sets gives
$$
 \limsup_j W_{\gamma-\epsilon}(J_j)
 \le\nu_W([0,\gamma-\epsilon])
 \le\nu_W([0,\gamma))
 \le\liminf_n W_\gamma(H_n).
$$
The last quantity is bounded by (4) at the limiting $r,d$ and
**original** $\gamma$. Apply RANK (2) to $J_j$ with thresholds
$\gamma-\epsilon$ and the same rank knots, truncating or extending
the last interval at $h(J_j)-x_j\to Y$. Take the limsup, keeping
the preceding bounds for the weak masses. Then let $\epsilon$
decrease to zero. The integrals of (1) in RANK depend continuously
on the positive threshold by bounded convergence away from finitely
many breakpoints. This recovers (5), contradicting $V_W\ge B_*$.
The same low-density argument and Mantel give the retained fractions.
No equality of weak masses at threshold atoms was needed.

This corollary uses every edge inserted without creating a triangle
in the order, including those inserted late. It supplies no such
conclusion for an arbitrary initial segment.
