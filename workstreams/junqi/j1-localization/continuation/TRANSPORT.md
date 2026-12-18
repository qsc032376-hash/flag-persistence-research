# H5 · Moving surviving incidences to current holes

This variant of [H3](VOID.md) has a different input and keeps a
two-neighbor statistic and the actual fill clock. Use a bipartite
prefix on $A=A_1\cup A_2,B$ of sizes $.21,.21,.58$ with arbitrary
cross kernel $W$. Put $a=.42,b=.58,t=.21,z=ab,d=.86$ and
$p(x)=.82,.86$ on the respective row classes. Let
$R(x,y)=1-W(x,y)/p(x)$ across $A\times B$. Define
$$
 C_A(u,v)=\int_B R(u,y)R(v,y)\,dy,\qquad
 E_A=\int_{A^2}(C_A)_+ ,
$$
and $C_B,E_B$ by transposing $R$. These are centered product
integrals, not codegrees inferred from vertex degrees. For instance
the uncentered product at two rows is
$p(u)p(v)[C_A(u,v)-b+f(u)/p(u)+f(v)/p(v)]$.
All integrals here are in whole-space units.

**Theorem.** For $E_A,E_B\le10^{-7}$ the limiting score is
less than $.0432$ for every order. For the residual kernel itself
it is less than $.040971$. For finite bipartite graphs with these
class sizes apply the inequalities to $q_n-h/(2n^2)$.
No restrictions are imposed on cross-fill order or the locations
of the positive codegree errors.

## Actual transported loads

At a suffix time let $I_A(x,u)$ be the current internal adjacency
on $A$, $M(u,y)$ the indicator of a still missing cross pair and
$L(x,y)$ that of a live original. Write $m=\int M$ and
$l(x)=\int_B L(x,y)\,dy$, $d_x=\int_A I_A(x,u)\,du$.
In a marked kernel take conditional probabilities of these events
at the time, using death tags strictly after the time for $L$.
The triple inequality and conditional independence give
$$
 L(x,y)I_A(x,u)>0\quad\Longrightarrow\quad
 M(u,y)=1,\quad W(u,y)=0
$$
almost everywhere. This holds on actual finite states as well.
Hence the live neighbors lie in the intersection of the missing
neighborhoods of almost all actual internal neighbors.

Send each surviving incidence to every internal neighbor, with
weight $I_A(x,u)$. One route charges current holes. A second route
sends the squared weight to ordered pairs of neighbors. They yield
$$
 \int_A l(x)d_x\,dx\le\int M(u,y)d_u\,du\,dy\le a m,
$$
$$
 \begin{aligned}
 \int_A l(x)d_x^2\,dx
 &\le\int_{A\times B}\left(\int_A I_A(x,u)R(u,y)\,du\right)^2dx\,dy\\
 &\le\int_{A^2}(C_A(u,v))_+
             \int_A I_A(x,u)I_A(x,v)\,dx\,du\,dv\le a E_A.
 \end{aligned}
$$
In the first square the inner integral equals $d_x$ wherever
$L>0$. The transpose costs $bm,bE_B$. Thus for $d_x\ge r>0$
on either side the total live allowance is
$$
 \min\{m/r,(aE_A+bE_B)/r^2\}.                                  \tag{2}
$$
Here $m=z-h-\text{cumulative cross fills}$ in the limit.
A finite diagonal never crosses an integral bipartition. The
multiplicities $a,b$ bound the worst allocation against the actual
internal codegree functions. More explicitly, for any function
$0\le J\le a$, the largest possible $\int J C_+$ given only
$\int C_+\le E_A$ is $E_A\operatorname{ess\,sup}J$ in this relaxation:
concentrate on sets approaching the essential supremum. The last
inequality uses $J\le a$ even there. The same masses may not be
used to deduce a second additive gain. In particular each fill
reduces both directed capacities in the weighted sum by a combined
coefficient $a+b=1$.

## Simultaneous clocks and the certificate

Take the clipped clocks $x,y$ from H3. The low-low rectangle has
mass at most
$$
 d(a-x)(b-y)-.04(t-x)_+(b-y)+\eta,\qquad
 \eta=d\max(\sqrt{bE_A},\sqrt{aE_B}).
$$
Indeed the integral of $W-p$ over any cross rectangle has magnitude
at most $d\sqrt{bE_A}$ by squaring the row integral with weight $p$
and using Cauchy in the columns. At fixed low mass its $p$ integral
is largest using the $.86$ class first, then $.82$. This expression
is increasing in both low masses. In particular $|h-H|\le\eta$.

For the two clipped clocks append any finite unused radii. Bound
the early slots by $rh$ and use (2) on the rest. The stated
numerical bound drops the improvement when $m$ is small by using
only the second alternative. Along the appended path, if
$w=(x^2+y^2)/2\le t^2/2$ then $x,y\le\sqrt{2w}$. The row discount
integrates to at least
$$
 .04\int_0^t(t-j)(b-j)j\,dj=.04(t^3b/6-t^4/12).
$$
The low-low bound with this discount is still nonnegative on
appended segments. The remaining pooled integral is at most
$d(B_+-z^2/2)$. With $E=\max(E_A,E_B)$ this proves
$$
 q\le z^2/2-(z-H-\eta)_+^2/2+r(H+\eta)+d(B_+-z^2/2)
 -.04(t^3b/6-t^4/12)+(1/2-z)(\eta+E/r^2).
$$
Use $r=.0075$, or $r\downarrow0$ if $E=0$.
[Exact replay](transport.py) rounds square roots upward.

For a marked law the clocks $u,v$ of H3 are integrated conditional
internal birth masses in unordered units, absolutely continuous
since total event mass is Lebesgue in time units $[0,1/2]$.
Each live mass integrated against a clock bounds that portion
of credited lifetime by Fubini. Prefix and fill terms use the H3
bounds. This proves the limiting statement for every decoration,
including extensions of the vertex space (all displayed input
integrals are unchanged under common pullback). The compact
[marked representation](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md)
then covers limiting finite orders at this kernel. H3 separately
allows nonbipartite perturbations. No global separation follows.
