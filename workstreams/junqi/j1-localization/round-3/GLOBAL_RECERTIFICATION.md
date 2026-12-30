# M10 · The exact density threshold for the balanced edit envelope

**Theorem.** Let $W$ be any triangle-free probability kernel of
unordered edge mass $h$. Let $a=\alpha_*$, $b=1-a$,
$z=ab$ and $s=D_*$ be minimum unordered edit to a spanning biclique
of prescribed smaller mass $a$ on an atomless extension. Put
$$
 r_*=\frac{b}{2a},\qquad h_c=r_*(1-r_*),\qquad
 .2257124098789<h_c<.225712409879 .
$$
For every $h\ge h_c$ one has
$$
                s\le s_0=(1-4a)h+z .                           \tag{1}
$$
This bound is attained at every such $h$. For **each** $0<h<h_c$
a complete unbalanced bipartite kernel violates (1). At $h=0$
equality holds trivially. This extends the $.24$
[uniform envelope](../envelope/README.md) and requires no score
hypothesis. Below $h_c$ the same argument gives conditional tests,
including tests with degree variance. All exclusions here are
structural. They apply before selecting any order.

## A retained coloring on a single graph

Write $h\ge L$. Delete vertices of degree at most $m$ times the
current order until no longer possible. We use
$$
 10/29\le m\le .37,\qquad L>C(m)=1-4m+5m^2>m/2 .
$$
For (1) take $L=.2257124098789$, $m=10/29$ and retain $h\ge h_c$. Work on convergent finite
realizations and pass to limiting masses. The total unordered
edge mass lost by deleting a fraction $e$ is at most
$M(e)=me(1-e/2)$, since the finite correction is $me/(2n)$.

We use the nonbipartite terminal density bound $C(m)$ of
[CORE_OPTIMIZATION](../refinement/CORE_OPTIMIZATION.md). Its
template argument also works above $4/11$ in the stated range.
Indeed the strict remaining minimum degree implies the same Jin
homomorphism at $k=9$. After the unused-label reductions a
nonbipartite image uses all labels of some $A_j$, $2\le j\le9$.
Writing $E_j=j-(3j-1)m$ for the total completed neighbor excess,
a used template has $0\le E_j\le E_2$ since $m>1/3$.
The three-neighborhood identity in that proof bounds every class
by $3m-1+E_j$. Thus the density is at most
$(m+(3m-1+E_j)E_j)/2\le C(m)$. In particular the extension uses
no score theorem about peeling. Nonbipartite or empty termination
would imply $h\le M(e)+(1-e)^2C(m)\le C(m)$ in the limit,
a contradiction even on a subsequence.

Let $P,Q$ be the bipartition of the retained graph with masses
$p\le q$, $p+q=1-e$. Let $T$ be retained edge mass, $A,B$
the masses from removed labels to $P,Q$ respectively, and $F$
the internal mass of the removed labels. Then
$$
 h=T+A+B+F,\quad A+B+F\le M(e),\quad F\le e^2/4,\quad
 h-M(e)\le pq,\quad q\le (1-m)(1-e).                          \tag{2}
$$
The last inequality uses the minimum degree on the larger side.
All five relations use that same coloring and deletion order.

## Crossing constructions

It suffices to exhibit crossing mass at least $2ah-\epsilon$
for an explicit $\epsilon\ge0$, since then $s\le s_0+2\epsilon$.
Write $c=1-2a$. We work below with $e\le.26<2c$ and
$m+(1/4-m/2)e<2L$. Uniform fractions are taken on an extra
independent vertex coordinate. Edges between two fractionally
split labels cross with the corresponding independent probability.

* **Both sides large**, $p\ge a$. Removed labels have total full
  degree $A+B+2F\le M(e)+e^2/4\le2he$. One retained independent
  side therefore has average full degree at least $2h$. A uniform
  mass $a$ there crosses at least $2ah$.
* **Larger side overflowing**, $q\ge b$. Take mass $b$ there to
  cross at least $b(h-M(e))/q$. Since $2a(1-m)<b$, the shortfall
  $2ah-b(h-M(e))/q$ is decreasing in $h$ for fixed $q,e$.
  Alternatively, when $V=\int(f-2h)^2\le.003$, the mean full degree
  on $Q$ is at least $2h-\sqrt{.003\,a/b}$ by centering $1_Q$.
  For $L\ge.205$ the script checks $2Lc>b\sqrt{.003\,a/b}$,
  so this alternative has zero positive shortfall.
* **Both sides small**, $q<a$. Extend $P$ to mass $a$ using
  fraction $w=(a-p)/e$ of the removed labels, or extend $Q$
  using fraction $v=(a-q)/e$. Here $0<v\le w\le1/2$ since
  $q-p<e-c\le c$. The first option crosses fractions $1-w,w$
  of $A,B$, the second $v,1-v$. A convex combination gives
  fraction $1/2$ on both by giving weight
  $\theta=(1/2-v)/(1-w-v)\in[1/2,1]$ to the first cut.
  Write $\alpha=w+v=1-c/e\in[0,1/2]$. The resulting average
  fraction of $F$ crossing is
  $2\theta w(1-w)+2(1-\theta)v(1-v)\ge w(1-w)+v(1-v)\ge
  \alpha(1-\alpha)$. The better cut therefore loses at most
  $M(e)/2+[1/2-\alpha(1-\alpha)]e^2/4$ relative to $h$.
  Its shortfall from $2ah$ is at most
  $M(e)/2+e^2/8-c(e-c)/4-ch$.

In the remaining case $p<a\le q<b$ we have $e>0$. Use $w=(a-p)/e$,
$y=1-w=(b-q)/e$. Extending $P$ by fraction $w$ loses exactly
$$
          wA+yB+(w^2+y^2)F                                   \tag{3}
$$
relative to $h$. Thus the shortfall is always at most $M(e)-ch$.
If $w\ge1/2$, the three coefficients are at most $w$, giving
the additional upper $m(1-e/2)(a-p)-ch$.

If $y\ge1/2$, first try taking mass $a$ on $Q$. Unless that succeeds
in crossing $2ah$, we have $T+B\le2hq$ and hence
$A+F\ge h(1-2q)=h(2ey-c)$. Rewrite (3) as
$$
 y(A+B+F)-(2y-1)(A+wF).
$$
Since $A+wF\ge\max(0,h(2ey-c)-ye^2/4)$, it is at least
$L(2ey-c)-ye^2/4$ even when $2ey-c$ is negative. The shortfall
is consequently at most
$$
 y M(e)-(2y-1)\big[y(2eL-e^2/4)-Lc\big]-Lc.                 \tag{4}
$$
This uses both alternative target cuts and retains the shared
mass constraint on external originals. No premise identifies one
of these cuts with the actual minimizer.

## The large independent side at the sharp endpoint

In the proof of (1), if $q\ge .61$, there is a different cut
avoiding any loss from deletion. Let $d_*$ denote the limiting
full maximum degree. The sum of full degrees outside $Q$ is at
least $h$, so $d_*\ge h/(1-q)\ge L/.39>b$. Take the neighborhood
of a full maximum-degree vertex. It is an independent set of mass
$d_*$ whose complement contains internal mass $I$. The full degree
sum on this complement gives
$$
 h+I\le d_*(1-d_*),\qquad
 d_*\le r_h=(1+\sqrt{1-4h})/2\le r_* .
$$
A uniform mass $b$ of this neighborhood crosses at least
$$
 \frac{b(h-I)}{d_*}
 \ \ge\ b(2h/d_*-1+d_*)
 \ \ge\ b(2h/r_h-1+r_h)
 = b(1-r_h)\ge2ah .
$$
The middle expression decreases in $d_*$ because
$2h\ge 2L>r_*^2$. The last inequality uses $r_h\le b/(2a)$.
All these maximum-degree statements use finite pivots and limiting
scalars, without assuming that a graphon degree supremum is attained.
The exact threshold hypothesis is needed here. In using the other
overflow bound in the proof of (1) we may now cap $q_1$ at $.61$.

## Continuous arithmetic for the sharp threshold

Use $a_\pm,z_\pm$ from [MULTI_PROJECTION](MULTI_PROJECTION.md),
$c_-=1-2a_+$, $c_+=1-2a_-$. By (2) the squared imbalance is
at most
$$
 d(e)=(1-e)^2-4[L-M(e)] .
$$
This decreases for $e<1$ since its derivative is
$-2(1-2m)(1-e)$. Use closed intervals $[l,u]$ of width
$10^{-4}$ from zero. Stop when $d(l)<0$. On each preceding slab
let $\delta$ be $\sqrt{d(l)}$ rounded up at mesh $10^{-10}$ by
integer square root followed by adding one unit. Use
$$
 p_0=(1-u-\delta)/2,\quad
 q_1=\min\{(1-l+\delta)/2,(1-m)(1-l)\},\quad
 M_1=M(u),\quad K=2lL-l^2/4 .
$$
These bound $p$ below and $q,M(e)$ above. Also $K\le 2eL-e^2/4$
by monotonicity. The nonnegative bound $\epsilon$ is the maximum
of zero and the following four shortfall uppers over all slabs.
Cap $q_1$ at $.61$ in the first line alone when the above endpoint
argument applies. Use the concentrated alternative only when
indicated. In the last line put $y_0=\max(1/2,(1-a_+-q_1)/u)$,
using the uncapped $q_1$, since $ey=b-q$. When $y_0>1$ there is
no such case and we may use zero as a shortfall upper.
$$
\begin{aligned}
 &2a_+L-(1-a_+)(L-M_1)/q_1,\\
 &M_1/2+u^2/8-c_-(l-c_+)_+/4-c_-L,\\
 &\min\{M_1,m(1-l/2)(a_+-p_0)_+\}-c_-L,\\
 &\min\left\{M_1,\,
 \max_{y_0\le y\le1}
 [(M_1+K+2Lc_+)y-2Ky^2]-Lc_+\right\}-Lc_- .
\end{aligned}
$$
For the last line replace $c$ by $c_+$ in the term with coefficient
$2y-1$ in (4). The maximum is at a clipped quadratic vertex or a
linear endpoint. For the first line we always have $L>M_1$.
At $L=.2257124098789$, $m=10/29$ the
[exact replay](global_replay.py) gives $\epsilon=0$ on all 1712
slabs through $.1712$, and $d(.1712)<0$. This proves (1).
All cut arguments pass to limiting scalars. In particular if
$e\to0$, the closed limiting partition has $p\ge a$ or $q\ge b$,
and sizes may be adjusted by vanishing mass. Continuity and
fractional labels are as in [GRAM_RESIDUAL](GRAM_RESIDUAL.md).
Graphon sampling gives triangle-free finite realizations. For a
fixed finite equal-block graphon one may equivalently blow up
each vertex uniformly and pass to the limit. Finally, balanced
bipartite kernels of constant cross density $4h$ have constant
degree $2h$. No target crosses more than its degree sum $2ah$,
and an independent target attains this.

For $0<h<h_c$, use instead the complete biclique on masses
$p'=1-r_h$ and $r_h>r_*=b/(2a)>b$. In a target of smaller mass
$a$ let the mass in the smaller original class be $x\in[0,p']$.
The crossing mass is $x(b-p'+x)+(a-x)(p'-x)$, convex in $x$.
Its maximum is the larger endpoint value $bp'$. Hence
$s-s_0=2p'(2ar_h-b)>0$, proving that the universal density
threshold cannot be decreased.

## Applying the bounds to every input box

Use [the original 710 boxes](../refinement/remaining_boxes.csv),
with one-based data IDs, and the exact parent-face conventions
of [JOINT_MOMENT_EDIT](../refinement/JOINT_MOMENT_EDIT.md).
For $[s_l,s_u]\times[L,U]\times(d,D]$, the target Gram inequality
implies
$$
 \sigma\le h-4h^2-
       \frac{[(1-4a_+)h+z_--s_u]_+^2}{4z_+} .
$$
Keep the same $h$ in both terms. The derivative is at most
$1-8(.1997)+(4a_+-1)/2<0$, so substitution of $L$ throughout is
safe and sharper than independent endpoint selection. This is
the GRAM column.

For $L\ge.225712409879$ use (1). On lower slabs with $L\ge.205$ use
$m=.37,.36,.35,10/29$ respectively on lower endpoints starting
at $.205,.21,.215,.22$ and stopping before the next threshold.
The script checks $C(m)<L$ and uses the concentrated alternative
when $L-4L^2-d\le.003$. The deletion interval ends at the first
negative imbalance test or $.26$, whichever comes first.
For a rational endpoint $t$ the [all-prefix projection](MULTI_PROJECTION.md)
at $\lambda=0$ gives, if deletion reaches $t$,
$$
 V\ge \frac{t}{1-t}(2L-m-\beta t)^2+\frac{\beta^2t^3}{3},
 \qquad\beta=1/4-m/2 .
$$
The sign hypothesis is checked for every trial. If this lower
bound is at least $L-4L^2-d$ then $e<t$, since $\sigma>d$.
In that case use all slabs up to and including $t$ (PREFIX).
Otherwise use the entire density range only if the negative
imbalance test was reached (DENSITY). A failed trial gives no
exclusion. For either case the certified upper is
$s\le (1-4a_-)L+z_++2\epsilon$. A blank core column means no
core bound was used. This procedure derives an outer cover and
does not optimize every shorter deletion interval.

## Ledger and replay

[remaining_boxes_v2.csv](remaining_boxes_v2.csv) retains exact
input endpoints, including the string $1\mathrm{e}{-3412}$
parsed as a strictly positive rational. The global E6 threshold
$10^{-3704}$ stays below it. Every nonempty output uses unchanged
lower and density endpoints and the two new closed upper endpoints.
All original analytical constraints still apply pointwise.
SPLIT removes only the part strictly beyond at least one new upper.
INFEASIBLE requires $s_l$ strictly greater than its upper or the
open lower $\sigma$ endpoint at least its upper. Adjacent closed
faces obey all applicable tests. To assign each point once one
can give a shared face to the smallest original ID containing it.
The following are counts of input rows, with a single first reason
on overlap. They are neither measures nor counts of E6 chart rows.

| Status | Number | Reason |
|---|---:|---|
| INFEASIBLE | 25 | GRAM |
| INFEASIBLE | 72 | CORE_DENSE |
| INFEASIBLE | 12 | CORE_DENSITY |
| INFEASIBLE | 102 | CORE_PREFIX |
| SPLIT | 170 | proper reduction of at least one upper endpoint |
| OPEN | 329 | unchanged outer box |

This removes 211 whole parent boxes, leaving 499 outer boxes.
Among those 499, matching the [retention ledger](projection_boxes.csv)
by ID gives 146 improved conditional floors (98 SPLIT and 48 OPEN).
The other 167 improvements on the parent cover concern whole
infeasible boxes. No assertion of realization or chronological optimality is made
on them. In particular no complete Focus row is settled by this
table. The counts do not assume the parent cover is exhaustive.
Using it for global localization inherits its stated dependencies.

Run `python3 -BS global_replay.py` and compare
[global_replay.log](global_replay.log). The replay checks the
parent SHA-256, computes all endpoint inequalities over rational
slabs and compares the entire file byte for byte. The optional
`--write` switch regenerates the output. The analogous
projection script has the same convention. The analysis above
is required in addition to the scalar checks.
