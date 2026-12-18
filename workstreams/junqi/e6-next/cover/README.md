# Large independent sets and a shared charge for cross omissions

Work with an arbitrary sequence of triangle-free designated originals
and arbitrary chronological completions. Masses of vertices, unordered
pairs and total post-insertion credits are in units $n,n^2,n^4$.
Write $h,q$ for limiting original mass and score. It suffices to take a
subsequence at the limsup of the score. We use the static extremal
theorem stated in the [previous envelope](../../e6-final/envelope/README.md).

**Theorem.** Suppose $h\ge3/16$ and there are independent sets of
asymptotic mass at least $a$. The following are uniform upper bounds.

| $a$ | $h$ upper allowed by the cut | $q$ at most | Number of density intervals |
|---|---:|---:|---:|
| $11/16$ | $55/256$ | .043033860949079572 | 28 |
| $2/3$ | $2/9$ | .043699924392942522 | 70 |
| $5/8$ | $15/64$ | .044814933916304619 | 47 |

The first two bounds give a strict score gap. The third is useful
when restricted to shorter density intervals. No bipartiteness or
minimum degree is required. We can always take subsets tending to the
indicated mass. On global rows 1–3 the maximum original degree $p$
satisfies $p\ge2h\ge3/8>5/16$, so that $p$ lies in the *larger*
canonical interval. The neighborhood of the pivot is independent.
The first line therefore covers these three **entire** rows,
including all their low-density parts and all admissible $\sigma$.
For rows 4–17 the same reasoning gives $p\ge5/8$ when $h>3/16$.
The boundary $h=3/16$ can always use the first density interval's
static bound with its inside debit removed, or the low-density result
when that is smaller than the row bound.

## 1. One labelled chain

Fix an independent set $A$ in the original $H$, of mass $a>1/2$,
and complement $B$ of mass $b=1-a>0$. We use finite notation first.
Once and for all fix the original pairs and every event label in order.
At each suffix step retain the full graph $J$, both lists of internal
insertions and both sets of their endpoints, built by unions. A
cross fill changes neither list. Without a $B$ insertion no $B$
endpoint can change. In addition to these clocks the present internal
masses include the original pairs, which are always retained in $J$.
All estimates apply to this very chain. No projection is used as a
criterion for whether partial histories can be joined.

Put $z=ab$, $i=|H[B]|/n^2$, $D=z-h+i$ (original cross omissions).
These are auxiliary cut data, independent of how the canonical chart
is read. If $uv$ is an original in $B$, the original neighborhoods in
$A$ are disjoint, so at least $a$ mass is missing in total at the two
endpoints. Summing counts a hole at most $b$ times in normalized units.
Consequently for $\delta=a/b$ we have
$$
 ai\le bD,\qquad R=D-\delta i=z-h-(\delta-1)i\ge0 .
$$
In particular $h\le z$. At a suffix state let $x^2/2,e$ be its
internal masses on $A,B$, $M$ its missing cross mass. Let $L$ be
its mass of live originals and $l$ the portion inside $B$. The time
and ranges are
$$
 T=z+x^2/2+e-M,\quad i\le e\le b^2/2,\quad
 0\le M\le D,\quad 0\le l\le i.
$$

## 2. A chord and two uses of the same missing mass

At $v\in B$ let $g_v$ be its live original cross degree and $r_v$
its current missing degree into $A$. Take any $0\le x_0\le x$,
$t=a-x_0$, $U=\sqrt{a^2-x_0^2}$. Among present neighbors in $A$
each live neighbor has no internal edge to another neighbor.
Counting the union of the two ordered forbidden rectangles yields
$$
 g_v^2\le 2g_v(a-r_v)-g_v^2\le U^2 .
$$
Here absent ordered pairs include the diagonal. For $C\ge1/a$ put
$w\ge\max(t,U-C(a-U))$. Then
$$
                         g_v\le w+C r_v.                         \tag{1}
$$
For $t\le g_v\le U$ with $g_v>0$, we have
$r_v\ge a-g_v/2-U^2/(2g_v)$. Subtract $C$ times the right side from
$g_v$. The resulting convex function takes its maximum at an endpoint,
with values $t,U-C(a-U)$. Smaller $g_v$ and the cases $x_0=0,a$
are immediate. In particular take $w=t$ and
$c=\max(1/a,2t/(U-t))$ for $0<x_0<a$ since
$(U-t)^2=2t(a-U)$. At either $x_0=0$ or $x_0=a$ use $c=1/a$.

Let $s_v=w+C r_v-g_v$. Every **present** pair $uv$ in $B$ implies
$g_u\le r_v$ and $g_v\le r_u$. Sum $s_u+s_v$ on those pairs,
using the degree bound $b$ and $s_v\ge0$. With $J[B]$ integrated in
unordered pair units this gives
$$
 b\{bw+CM-(L-l)\}\ge 2we+(C-1)\int_{J[B]}(r_u+r_v).
$$
The last integral is at least **each** of the following quantities.

* $al$, because every live internal original has disjoint current
  neighborhoods in $A$.
* $ai-b(D-M)$, by summing on the original internal edges. At the
  start their endpoint omissions totaled at least $ai$, and each
  cross fill can reduce the total by at most $b$ in vertex units.

Use the maximum, never the sum. Accordingly
$$
 L\le bw-2we/b+CM+l-(C-1)\max(\delta l,M-R).
$$
Since $(C-1)\delta\ge1$, the last dependence on $l$ is maximized
over $l\ge0$ at $(M-R)_+/\delta$. Thus
$$
 L\le bw-2we/b+C\min(M,R)+(M-R)_+/a .                           \tag{2}
$$
This is where keeping both internal originals and the original
deficit matters. Neither term treats all missing pairs as freely
available at every root.

## 3. Level and time tests

Use $(t,c)$ in (2) and $e\ge i$, $M\le R+\delta i$. Then
$$
 L\le bt+cR+(1-2t)i/b
 \le bt+\max\{c,(1-2t)/(a-b)\}(z-h).                            \tag{3}
$$
For either chord, multiply (2) by $0\le k\le a$ and use the time
identity. Beyond $R$ the coefficient of excess missing mass is
$k/a-1\le0$. Since $R\le z-h$,
$$
 T\le z+x^2/2+k(bw-L)+(1-2wk/b)_+b^2/2+(kC-1)_+(z-h).           \tag{4}
$$
In (3)–(4) any smaller positive level than actual $L$ works too.
These estimates are finite and apply also at the prefix endpoint.

For each $0<\lambda\le h$ in a finite filtration let $T_H(\lambda)$
be the last time at which the live original mass is at least $\lambda$.
All levels occur at the prefix end, and the suffix live sets only
shrink. Summing the prefix triangle and integrating suffix levels gives
$$
 q_n=\int_0^h T_H(\lambda)\,d\lambda-h^2/2+h/(2n^2).
$$
For example a level surviving exactly $j$ suffix steps contributes
$j/n^2$ beyond the prefix end. In the limit comparisons below fixed
levels strictly below limiting $h$ are eventually available. Pass to
subsequences at their last states, with $a,h,x$ convergent. Use
$x_{0,n}=x_n$ or the lower prescribed fraction of $a_n$, whichever
is smaller, to obtain the limiting chord even at a closed bin boundary.
All nondegenerate chord expressions used below are continuous there.
The zero-radius lower endpoint uses the trivial $g_v\le a$. Extend
the level functions by zero above $h$ and apply reverse Fatou on
$[0,1/4]$ using the bound $1/2$. Individual endpoints do not affect
the integral.

## 4. Continuous cover by closed rational intervals

For $u\ge1$ write
$$
 E(u)=u/(1+u^2)^2,\qquad T(u)=(u^4-u^2+2u)/(2(1+u^2)^2).
$$
By [Gruslys–Letzter, Theorem 3](https://arxiv.org/abs/1605.00528)
and the [static calculation](../../e6-final/envelope/README.md),
$T_H(E(u))\le T(u)$ in the limit. Here $E$ decreases, $T$ increases,
and $\int_0^{1/4}T(E^{-1}(\lambda))\,d\lambda=1/48+\pi/128+1/32$.
The extra $1/32$ is the triangle under prefix time in the inverse
area identity. Above $h$ remove at least $(1/4)(1/4-h)$, since
$T\ge1/4$. This leaves the base score bound
$1/48+\pi/128-(1/4-h)^2/2$.

For a density interval $[h_-,h_+]$ use $h_+$ in this base and $h_-$
in (3)–(4). Divide $[0,a]$ into $n_x$ equal closed bins. Use the
left endpoint for $x_0$ and the right one in $x^2/2$ of (4).
Compute radical bounds $U_-,U_+$ at scale $S=10^{10}$ by integer
square root, clipped to $a$. Use $U_-$ in $c$, which enlarges it.
Use three time tests with $w=t,C=c$ and
$k=1/c,\min(a,b/(2t)),a$. A fourth takes
$$
 C=\max(1/a,2U_+/(b+2(a-U_+))),\quad
 w=\max(t,U_+-C(a-U_+)),\quad k=\min(1/C,b/(2w)).
$$
These parameters satisfy (1). All left radii are strictly below $a$.

Use $v$ equal subdivisions of $[1,2]$ and a strip
$[\lambda_-,\lambda_+]=[E(u_{j+1}),E(u_j)]$. The static time is at
least $T(u_j)$ there. Use the following two **disjoint** debits.

1. If $\lambda_+\le h_-$, discard radius bins failing (3) at
   $\lambda_-$. For each remaining bin use the minimum of the four
   times (4) at $\lambda_-$. Their maximum across bins is a valid
   upper $T'$ for every actual last time throughout the strip.
   Deduct its width times $(T(u_j)-T')_+$.
2. If $\lambda_-\ge h_+$, the strip is outside the integral.
   Deduct its width times $T(u_j)-1/4$ in addition to the base.

All other strips and $u>2$ retain the unmodified base. These are
integral bounds on the actual history, with no window sampling.
At scale $S$ round the right side of (3) and each intercept in
(4) up. Round $k,\lambda_-$ down before their subtracted product.
Round static times and strip widths down. Accumulate the debits in
units $S^{-3}$. Machin's formula with alternating 21 and 8 term
sums bounds $\pi$ above by $3.141592653589794$. Round the final upper
up in units $10^{-18}$. No further window or arithmetic correction
is due. The [checker](verify.py) uses $(n_x,v)=(400,500)$ with density
step $.001$ for the outer two values of $a$ in the table and
$(800,1000)$ with step $.0005$ for $2/3$. Every last interval ends
at $ab$. The [full replay](replay.log) lists every closed interval,
both debits and its resulting upper. Replay with
`python3 -BS verify.py` in this directory. No optimizer is called.

## Intersecting a row cap

For the ledger, keep only density intervals intersecting the chart
bin below its verified structural cap. On any such interval one
can also subtract its **inside** debit from the chart's old static
upper. Indeed the old comparison uses the density cap up to its
anchor and the static curve thereafter, so dominates the entire
integral of the minimum of the static curve and actual density
pointwise. The latter integral equals
$\int_0^h[T(E^{-1}(\lambda))-\lambda]\,d\lambda$ by the level
identity. Each inside debit was proved on part of precisely this
integral. No outside debit is taken from the older upper. Use the
smaller valid result on that interval, then the maximum over the
intervals. For rows 4–17 also allow the old low-density upper. The
[direct price proof](../STATIC.md) supplies the static curve used
here independently of the discrete comparison theorem.
