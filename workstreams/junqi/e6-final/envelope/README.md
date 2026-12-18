# A uniform upper on all rows, with a fixed dual transcript

For every triangle-free designated prefix and every completion,
$$
             q\le 45349832739459363/10^{18}.
$$
This still exceeds the benchmark. For example it does not certify any
strict separation in the neighborhood of the optimal split by itself.

The new ingredients are the [sharp maximum-cut table](../repair/README.md),
152 late anchors, signed integration and a complete tree of dual witnesses.
The static and four-block inequalities below are restated from the
[previous analytical audit](https://github.com/qsc032376-hash/flag-persistence-research/blob/7c808e7b14b8a871d38a402dc5da35abd0d16cc6/workstreams/junqi/global-structural-theory/GLOBAL_CERTIFICATE_AUDIT.md).
Keep both the chart cut and one fixed maximum cut of $H$ for all times.
Use the same full labelled insertion states and nested endpoint sets
as in the [regressions](../labelled/README.md). The auxiliary $X,Y$
below are degree tests on such a state. They are not the activation
sets. Relabelling which side is called first at a particular evaluation
of a symmetric inequality leaves all vertices and both clocks unchanged.
We prove pointwise upper bounds on **every** state and sum along the
actual history. This does not imply realizability of the pointwise
upper envelope.

## Static comparison

Use units of $n$ for vertices and $n^2$ for edges, including time. For a triangle-free prefix with density $h$, let $L(t)$ be the density of its original edges still present and in no triangle. Before the prefix ends use the installed original edges. Then $L(t)\le h$. At all times $L(t)$ is bounded by the density of all nontriangular edges in the current graph.

Gruslys and Letzter, Theorem 3, gives for every sufficiently large graph a graph on the same number of vertices with at least as many edges and nontriangular edges, consisting of a clique of size $a n$ and independent sets of sizes $b n,c n$, with all $AB,BC$ edges. For time strictly above $1/4$, a witness with at least as many edges cannot have a clique of size zero or one, as either case produces a bipartite graph. Thus exactly its $BC$ edges are nontriangular. Dropping the negative diagonal correction in the clique yields the upper envelope at time $t>1/4$
$$
 E(t)=\max\{bc:a+b+c=1,\quad a^2/2+b(1-b)\ge t,\quad a,b,c\ge0\}.
$$
Use $E(t)=t$ up to $1/4$. Theorem 2 in the same source also suffices, with an additive $3/(2n)$ allowance above the threshold. [Gruslys–Letzter, original statement, pp. 3–4](https://arxiv.org/abs/1605.00528)

At fixed $b$, the least feasible $a$ equals $\sqrt{2(t-b+b^2)}$, with $0\le b\le\sqrt{1-2t}$. For $1/4<t<1/2$ the objective is positive in the interior and zero at the endpoints. Setting its derivative to zero gives $(1-2b)(1+b/a)=a$. With $u=1+a/b$, this gives $(a,b,c)=(u(u-1),u,1)/(1+u^2)$. Hence
$$
 T(u)=\frac{u^4-u^2+2u}{2(1+u^2)^2},\qquad
 E(T(u))=\frac{u}{(1+u^2)^2}.
$$
Here $T'(u)=(u-1)(3u^2-1)/(1+u^2)^3>0$ for $u>1$, and $T(1)=1/4, T(\infty)=1/2$. This proves uniqueness of the stationary point. The envelope decreases strictly past $1/4$. An antiderivative of $E(T(u))T'(u)$, verified by differentiating, is
$$
 \frac{3u^7+11u^5-43u^3+48u^2-3u}{96(1+u^2)^4}
 +\frac{\arctan u}{32}.
$$
Evaluation at $1,\infty$ and addition of the first triangular area $1/32$ give $1/48+\pi/128$.

## Suffix inequality and coefficient audit

For the fixed maximum cut and an arbitrary later graph, write $X\subset A,Y\subset B$ for vertices whose live original cross degree exceeds their current missing cross degree. An internal edge forces the live neighbors of each endpoint to be missing neighbors at the other. Thus both $X,Y$ are independent. Relabel the sides to make $x\ge y$, use $R_0=A\setminus X,S=B\setminus Y$ of masses $r,s$, and let $d_i,l_i$ be missing and live masses on $XY,R_0Y,XS,R_0S$ in that order. Put $L_c=\sum l_i$, $D=\sum d_i$. Then $l_1+l_3\le d_1+d_3,\ l_2+l_3\le d_2+d_3$, and
$$
 L_c\le xy-d_0+d_1+d_2+2d_3.
$$
In all potentially surviving boxes $L_c>2D$, so $xy>0$. Write $K=r/y+s/x$, $A_0=r/(2y), B_0=s/(2x), c=x/y, c'=y/x$.

For completeness, summing over live $R_0Y$ pairs shows
$\int_{R_0} l_Y(v)\deg_{R_0}(v)\le\int_Y l_{R_0}(w)m_{R_0}(w)\le r d_1-d_1^2/y$.
Degrees here are normalized and integrals divide the vertex sum by $n$. The first inequality counts missing neighbors forced at a live edge, and the second uses $l_{R_0}\le r-m_{R_0}$ and Cauchy–Schwarz. Since $l_Y\le y$, the internal $R_0$-edge mass is at most
$r^2/2-r(l_1-d_1)/(2y)-d_1^2/(2y^2)$. The same argument applies on $S$.

For $v\in R_0$ put $k=\deg_X(v)$. Its $X$-neighbors and live $Y$-neighbors induce a missing rectangle, giving $k l_Y(v)\le d_0$, and likewise $k l_S(v)\le d_2$. Count live $XY$ pairs to get $l_0\le(x-k)y+k m_Y(v)$. In bounding the integral of the last term, three valid bounds on $\int_{R_0}k m_Y$ are
$$
 x d_1,\qquad r d_0+x(d_1-l_1+d_3),\qquad
 r(d_0+d_2)+x(d_1+d_3-l_1-l_3).
$$
The second uses $(l_Y-m_Y)_+\le m_S$. For the third use $m_Y\le l_Y+l_S+(m_Y+m_S-l_Y-l_S)$ with the final bracket nonnegative, and the preceding missing rectangles. On $S$ use the first bound with sides exchanged.

With $P=d_1^2/(2y^2)+d_2^2/(2x^2)$ and $b_0=(1-x^2-y^2)/2$, adding internal and present cross edges first gives
$$
 t\le b_0-K l_0+c d_1+c'd_2-D-A_0(l_1-d_1)-B_0(l_2-d_2)-P.
$$
For $0\le\tau\le1$, let $\beta=\min(c,K/2+\tau B_0)$, $\gamma=(\beta-K/2)_+$. Replace the first integral estimate by the convex combination with weights $1-\beta/c,(\beta-\gamma)/c,\gamma/c$. The added terms are $-\beta l_1-\gamma l_3+\beta(r/x)d_0+\gamma(r/x)d_2+\beta d_3$. Write $l_0=L_c-l_1-l_2-l_3$ and use the two bad-support inequalities. The multipliers on $l_1,l_2$ are nonnegative, and the residual $l_3$ coefficient is $-K/2+\beta-\gamma\le0$. This yields
$$
 t\le b_0-KL_c+\sum C_i d_i-P,
\quad C_0=K-1,\quad C_1=\max(K/2+c-1-\tau B_0,K-1),
$$
with $C_2=K+c'-1+\tau B_0 r/x, C_3=3K/2-1$ usable upper coefficients. For the older family, put the full coupling weight on the second estimate. Increase the multiplier on $l_2+l_3$ by $\gamma$ to absorb the possible positive residual on $l_3$. This gives $C_2=K+c'-1+\tau B_0, C_3=3K/2-1+\tau B_0$. Both families are valid separately for each state.

If $L_c\ge L$, add $\eta(xy-L_c-d_0+d_1+d_2+2d_3)$ with $\eta\ge0$, and use $-d_1^2/(2y^2)\le-\theta d_1+\theta^2 y^2/2$. Discard the second square. The bound becomes
$$
 b_0-KL+\eta(xy-L)+\theta^2 y^2/2+
 \max\{\langle w,z\rangle:0\le z_i\le m_i,\ \sum z_i\le D_0\},
\quad w=(C_0-\eta,C_1+\eta-\theta,C_2+\eta,C_3+2\eta)
$$
where $m=(xy,ry,xs,rs)$ and $D_0$ bounds actual omissions. Sorting positive weights and filling in descending order is exact: any mass on a smaller weight can be moved to a larger unsaturated weight, and omitting negative weights preserves feasibility. For each fixed feasible allocation, the $K$ slopes of the positive coefficient terms are at most $3/2$. Thus their joint expression with $-KL$ decreases in $K$ when $L>2D_0$. This justifies substituting the same lower endpoint in **every** occurrence before maximizing. Substituting a lower endpoint in the positive terms individually without this argument would be invalid.

## Time, boxes, and integer bounds

For a proposed cap $V$ on total live mass, the threshold on the cross mass is $L=V-I$. Indeed at most $I$ original internal mass can survive. The repaired cut satisfies $|a-1/2|\le\sqrt{\delta+I}$; after the prefix only edges are added, so its current missing mass satisfies $D\le\delta+I-(a-1/2)^2$. Partition the full allowed $a$ interval into 64 closed cells $[a_l,a_u]$. Subtract a downward-rounded minimum square on the cell. For support rectangles start with $x\le a_u,y\le1-a_l$ and the lower endpoints implied by $xy\ge L-2D_0$. Shrinking $y_u$ to $x_u$ preserves all states. Empty rectangles, insufficient upper product, or lower-endpoint sum exceeding one may be discarded. The only other successful exits in the independent program certify its upper density strictly below the lower endpoint of the time query. Splits at the same midpoint on both children cover every point, including grid faces. Depth or budget exhaustion invalidates the query. A search failure has no weight in either integral.

For $x\ge y$, the expression $(a-x)/y+(1-a-y)/x$ increases with $a$. For fixed $x,y$ it is minimized at the smallest feasible $a\ge\max(a_l,x)$. If $x_u\le a_l$, evaluate this lower bound at $a_l,x_u,y_u$ using monotonicity in both supported variables (the input numerators are nonnegative). Otherwise use $\max(0,(1-x_u-y_u)/x_u)$. For this last step the decreasing function $(1-y)/x-1$ is the value at the relaxed choice $a=x$. Bound $c$ by $x_u/y_l$, $c'$ by $\min(1,y_u/x_l)$ and $B_0$ between $(1-a_u-y_u)_+/(2x_u)$ and $(1-a_l-y_l)/(2x_l)$. Bound $r,s$ above by $a_u-x_l,1-a_l-y_l$, and round all four cap products upward. Use the upper endpoint of $B_0$ in costs, the lower endpoint in the discount. The $C_1$ maximum in the independent program keeps both branches through pricing. In the original coarse tests the competing $C_2$ branch covers the alternative $K-1$, including the common $+\eta$ shift. All selected multipliers are feasible, regardless of optimality.

The transcript checker uses integer scale $R=10^9$ and separates the possibly signed $\eta(xy-L)$ contribution from the nonnegative knapsack. It accumulates the complete linear objective in signed 128-bit units of $1/(2R^2)$. Rounding the positive tangent upward once yields a conservative comparison. The original uses the ceiling of the signed shift, computed as minus a floor for a negative numerator. Time and cross-live targets are rounded down, allowed defect and split radius up.

Elementary size checks also apply here. For all independent queries the checker enforces $D_0<.009,L>.021$, giving starting positive $x_l,y_l>.005R$ in integer units after flooring. All ratio bounds are less than $119R$, except combined products such as $B_0 r/x$, which are below $7100R$. In particular signed 64-bit inputs, coefficient sums, grid products in the original split and $y_u^2$ fit. The independent linear expressions are below $10^6 R^2$ in absolute value using these elementary bounds. The one dangerous fourth-degree product equals $(\theta_1 y_u)^2$ in the scaled LII knapsack code. The choice $\theta_1\le\min(100R,\lceil D_0 R^3/y_u^2\rceil)$, with $D_0$ now in real units and $y_u$ integer, gives $\theta_1 y_u\le\sqrt{100D_0}\,R^2+R$. The squared numerator fits signed 128 bits, and its ceiling after division by $R^2$ fits signed 64 bits. The second tangent is zero in all executed queries.

## Transcript and disjoint integrals

Run **python3 -BS verify.py**. First verify the ten internal-edge
bounds, taking the first eight in order. For each record in
[values.json](values.json) the upper endpoints $\delta,I$ are in
millionths. Put $d=1/4-h$. For $d$ between the previous endpoint $p$
(zero initially) and $\delta$ the repaired maximum cut works
throughout. For any endpoint limit, one may either use inequalities
on limits of the cut and degree statistics, or approximate with
$d\le\delta+o(1)$. The repair proof is strict at its threshold and
excludes $I_{\rm actual}\ge I$ even at that limit. Rounding the aspect
radius strictly upward and the strictly negative terminal inequalities
on finitely many boxes give the same asymptotic conclusion. Equivalently,
apply the entire uniform inequality to each finite graph in its own
slab, then take the limit.

For each triple $(k,g,j)$ set $u=k/1000$, $v=j/10^6$ and
$V=E(T(u))-g/10^6$. The checker requires $u\ge2$, $u<v$,
$V\le E(T(v))$ and disjoint interiors in each slab. With integer
scale $R=10^9$, the four inputs of the [tree checker](replay.cpp) are
$$
 \lfloor R T(u)\rfloor,\quad
 \lfloor R(V-I)\rfloor,\quad e=R(\delta+I),\quad
 R/2+\lfloor\sqrt{Re}\rfloor+1 .
$$
No input to this checker represents $\sigma$. The positive gate is
kept separately as an exact fraction throughout [domain](../domain/README.md)
and [structural](../structural/README.md).

The [binary transcript](support.gz) is concatenated in table order.
Each uncompressed row has a fixed length and SHA-256. For each query,
visit nonempty aspect slabs in order. A byte 0 requests the two closed
halves on the wider support axis (first axis on ties), lower half first.
Byte 1 requires a geometric contradiction. Every other byte has form
$$
  2+2\big[9(2j_0+m)+l\big]+c,\qquad
 j_0=0,\ldots,4,\quad m,c\in\{0,1\},\quad l=0,1,2,4,8.
$$
It specifies $\tau=j_0/4$, coefficient family $m$ in the order above,
the multiplier $l$ for $\eta$ and whether to use the positive tangent.
The deterministic integer formulas in the checker generate exactly
one nonnegative price pair. Any such pair is legitimate. A dual leaf
must satisfy the strict comparison by itself. No other prices or
splits are tried. Depth overflow, premature end, mismatched length,
bad digest and leftover bytes all invalidate a row. Thus for the
whole time interval $[T(u),T(v)]$ the actual live-original mass
cannot exceed $V$.

Starting with $1/48+\pi/128$, subtract $p^2/2$ for the pre-quarter
loss. From $1$ to $1+7p/2$ in the static parameter use the cap
$1/4-p$. Then use the late anchors of this slab. Above the last slab
use only the first two debits with $p=.0075$. For any cap $C$
on a stated parameter interval $[\alpha,\beta]$ subtract at least
the positive part of
$$
 R_0(\beta)-R_0(\alpha)+
 \frac1{32}\arctan\frac{\beta-\alpha}{1+\alpha\beta}
       - C[T(\beta)-T(\alpha)],
$$
where $R_0$ here denotes the rational term of the static primitive.
This integrates a signed lower bound and never counts a window twice.
The eight-term alternating series underestimates each positive arctangent
here. For $\pi$ use Machin's formula $16\arctan(1/5)-4\arctan(1/239)$
with respectively 21 and 8 terms for an upper. This identity follows by
the tangent addition law and the angles' ranges. Round the base up and
every debit down at $10^{-18}$. The [log](replay.log) lists the individual
slab totals. The worst upper occurs for $d\in[.0073,.0075]$.
The number of intervals is fixed. Endpoint slots and ordinary Riemann
sum discrepancies tend uniformly to zero in normalized scores. Thus
no asymptotic window error is left to add. All arithmetic relaxations
are included in the returned bound.

### Per-row refinement

If the structural proof gives a possibly smaller upper $H$ on density,
cap live mass by $\min(t,H)$ until $T(u)$, for any rational
$1\le u\le2$, then integrate the static envelope to the end. This gives
$$
 q\le H T(u)-H^2/2-R_0(u)
      +[\pi/4-\arctan((u-1)/(u+1))]/32 .
$$
The ledger records $u$ as a witness. Its optimality is immaterial.
The verifier uses 20 alternating terms in the subtracted arctangent,
then rounds the expression up at $10^{-18}$ and takes the smaller
of this result and the uniform upper. These are unrestricted upper
bounds on the respective rows.
