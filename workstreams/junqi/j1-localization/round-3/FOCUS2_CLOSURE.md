# H17 and L17 · Focus 2 remains open

**New all-order tests.** Within the closed Focus range on $h,\sigma$,
write $e(r)=|\{f<r\}|$ for the lower tail of the **full original**
degree. Then
$$
 \begin{array}{c|c}
 \text{condition}& V_W\ \text{at most}\\ \hline
 e(.439)\le .00035 & .043719\\
 e(.4315)\le .00010 & .043726\\
 \text{small-contact cut below} & .043651 .
 \end{array}                                                     \tag{1}
$$
These tests use no bipartiteness assumption on the original graph.
They also hold on Focus 1 and 3 with the same density and defect
ranges. [H16](JOINT_ATTACHMENT.md) and [H19](ROW66_EXCLUSION.md)
give two other tests. None asserts a uniform gap on the entire row.

## Source and original restrictions

In [the ledger](../../e6-chain/ledger.csv) take focused ID 2, indices
$(15,16,0,0,0,0,0)$. Use the exact
[domain](../../e6-final/domain/README.md), in particular all of
§3 including C, J and E. The **one fixed** independent pivot
neighborhood has mass $p$, where $p$ is the limiting maximum degree.
On its complement the internal original mass is $I=h+D-z$ with
$z=p(1-p)$ and crossing $h-I$. With $x=\min(p,1-p)$,
$y=1-x$, the chart is
$$
 \begin{gathered}
 x\in[15/32,1/2],\ y\in[1/2,17/32],\quad
 D\in[0,1/64],\quad P=\kappa_{\rm chart}=0,\\
 L=.24007\le h\le H=.24013,\quad
 .007576368\le\sigma\le.007636368,\\
 0\le I\le\min(D/2,(1-p)D,(1-p)^2/4),\quad
 p\ge2h,\quad h-\sigma\le2ph,\quad f\le p\text{ a.e.}
 \end{gathered}
$$
These restrictions include the reflected orientation $p=y$.
Use a common pullback with pivot colors as in
[the earlier joint tests](../refinement/FOCUS_JOINT.md). All
tests proved on a larger region apply by restriction. In particular
a new retained cut below does not change $p,D$ or assume that its
colors agree with the pivot. Across all cuts and completions the
chart's $\kappa_{\rm chart}$ is unrelated to a relative omission.

First exclude $\Delta=2ph-h+\sigma\le.000048$ by G23 and
$R=V-(s_0-s)_+^2/[4a_*(1-a_*)]\le2\cdot10^{-8}$ by
[the previous target projection](../refinement/FOCUS_TILT.md),
where $s_0=h+a_*(1-a_*)-4a_*h$ and $s$ is actual prescribed edit.
The [attachment proof](JOINT_ATTACHMENT.md) further excludes
$A_f=\frac12\int f|f-(h-\sigma)/(2h)|\le.000112$.
Since $\Delta\ge A_f$, a remaining case must satisfy
$$
 p>\frac{h-\sigma+.000112}{2h}>.484328.
$$
The lower function increases with $h$ on this rectangle.
Also at least one relative pivot omission cap must exceed $.20$
by the [closed 20% test](ROW66_EXCLUSION.md).

## Degree extraction

Let $(r,E)$ be either of the first two rows of (1).
Delete exactly the labels counted by $e=e(r)$ and put $c=1-e$.
In the marked finite samples of [the representation theorem](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md)
keep the deletion mark, including its strict convention at $r$.
The resulting empirical masses and original degrees agree with the
bounds below up to vanishing errors, uniformly for incident counts
by conditional Hoeffding and the union bound as in
[G23](../refinement/FOCUS_INTRINSIC.md). The retained minimum degree
is at least $r-E>.4$ in whole units. It is therefore bipartite by
the shortest-odd-cycle argument there. Let $a\le 1/2$ be the normalized
smaller side and $h_C$ the edge mass in **whole** units.

First $h_C\ge h-re$. On the smaller side of mass $ca$ the original
degree sum is at least $h_C$, so by Cauchy against the centered
indicator,
$$
 h-re-2hca\le\sqrt{Vca(1-ca)}\le\sqrt{.0019592124}/2 .
$$
This forces $a>.4535$, since at $a\le.4535$ the left side is
at least $L(1-2\cdot .4535)-rE$. Also $L(2-E)>r$ gives
$$
 L\le h_C/c^2\le H/(1-E)^2 .
$$
On a band $a\in[\alpha,\beta]$ it follows that
$$
 1-\frac{H}{(1-E)^2\alpha(1-\alpha)}
 \le\kappa=1-\frac{h_C}{c^2a(1-a)}
 \le1-\frac{L}{\beta(1-\beta)}.
$$
The smaller-side and larger-side relative omission caps are at most
$1-(r-E)/(1-\alpha)$ and $1-(r-E)/\beta$, respectively. These bounds
overestimate denominators using $c\le1$. They have strict slack
against the following closed inputs. The first four and last four
clock tuples refer to the respective thresholds, written as
$(n,F_0,nk,nl)$.

| $10^4a$ | $10^4\kappa$ | $.439$ | $.4315$ |
|---|---|---|---|
|4535–4585|303–332|160,55,32,7|200,76,43,12|
|4585–4650|319–351|120,38,23,7|160,58,33,12|
|4650–4770|332–378|120,36,22,10|140,44,28,14|
|4770–5000|360–400|100,28,17,13|120,36,22,17|

## Chronological certificate

Use the state bounds and integer directions of
[H14](../refinement/THREE_CLOCK.md) with the following two changes.

1. For rate $s\ge 2k$ the [H19 strip proof](CONSISTENT_CLOCKS.md)
   allows the coefficient $[1-x(1-2k/s)/l]_+$ on all current
   holes since $(m-t)_+\le m(1-t/l)_+$ for $m\le l$.
   The zero-price test remains available. For $k<s<2k$ use
   $(\theta+1/\theta)/2$, $\theta=s/k-1$, by the
   [directional strip proof](../refinement/asymmetric_caps.md).
   Take the transpose on the second side. The code uses lower
   radii and lower available $s$, rounding prices up. At the switch
   the new price is one. At zero price the exact availability
   inequality is tested. Unavailable options are skipped.
2. Place fill nodes at $u_j=1-(F_0-j)^2/F_0^2$, so the remaining
   mass upper at the start of the cell is
   $\kappa_{\rm up}(F_0-j)^2/F_0^2$. Multiply the signed fill
   contribution by the positive width $[2(F_0-j)-1]/F_0^2$.
   The scale for all increments becomes
   $48 n^4 G^3 S F_0^2$ with $G=10^4,S=10^7$ as in H14.
   Interpolate linearly in **actual $u$**, holding other
   coordinates fixed, and likewise in each of $x,y$.

In particular [the script](focus2_certificate.py) keeps the
older unsigned and signed excess bounds of H14 with the new
strip prices. It does not require any extra tail input from H19.
On each grid edge it takes the maximum signed upper increment of
the incident cells. The largest predecessor rule forces each edge
difference to dominate this maximum even for negative increments.
On a cell each partial derivative is a convex combination of the
four corresponding edge slopes, as each uses the same step width.
Tangential derivatives suffice on level sets. Integrating the
result along the absolutely continuous clocks therefore permits
simultaneous advances, idle clocks and all crossings of cell faces.
The original internal pairs, their active unions, and the filled
cross pairs belong to one history throughout. No feasibility of a
trajectory assembled from cellwise maxima is required.

The [exact transcript](focus2_certificate.log) gives retained
losses from $B_*$ exceeding $.0000648,.0000174$ respectively after
including split loss, quadratic holes and the signed potential.
For either loss $\lambda$, the full bound is at most
$$
 (1-E)^4(B_+-\lambda)+[1-(1-E)^4]/12,\qquad
 B_+=.04372729422144104837.
$$
This uses two successes per four-set touching the deleted labels,
and monotonicity in the deleted mass since $B_+<1/12$. The sample
self and overlap corrections vanish. There is no remaining window
or numerical error. At an aspect seam take a subsequence on either
side of the seam, retaining the actual side order in every sample.

## A separate small-contact test

Remove $f<.10$. Require mass $e\le.006$, original mass to the
retained labels $\nu\le.0002$, and some retained cut with both
relative omissions at most $.10$ and normalized smaller side
$a\ge.467$. These are conditions on the original prefix alone.
By [tail accounting](TAIL_CONTACT.md), which works for any
deleted set once the retained caps hold, the score is at most
$$
 c^4 U+.19246ec^3+.28\nu+e^2/2,\qquad
 U=B_+-.2116(.467-.432585)^2.
$$
Indeed $h_C\ge h-\nu-e^2/4$, hence $c^2/2-h_C<.28$
using $1-c^2\ge e$ and $e\le1$. Including the quadratic remainder, the
bound at fixed $\nu$ increases with $e$, since the derivative
is at least $c^3(.19246-4U)+ec^2(1-3\cdot.19246)>0$.
Substitution gives (1). This accounting allows internal originals
outside the retained set and does not share a discount with any
alternative test.

## A directional test on the entire Focus 2 aspect range

If the relative omission caps on the pivot cut are $(.36,.04)$
in **either** orientation, then $V_W\le B_*-.000045$.
Indeed both caps are below half, so all originals cross. Thus
$\kappa=1-h/[x(1-x)]$. With $n=100,F_0=46$ and $(nk,nl)$ either
$(36,4)$ or $(4,36)$, apply the same continuous potential on
the following closed bands. The script checks the mean intervals
over the chart intersection and both orientations. In particular
the first upper endpoint rounds to 376, since at $.476$ the
upper mean is **above** $.0375$.

| $10^4x$ | $10^4\kappa$ |
|---|---|
|4687–4760|357–376|
|4760–4850|367–390|
|4850–5000|385–398|

The smallest certified loss in trillionths across these six
calculations is $45377926$. This projection retains the actual
history. Applying a cap after changing the original cut without
recomputing its parameters would not give this test.

## Actual constructions and what is left

The [ledger](focus2_remaining.csv) uses first-matching rows.
It records the precise complement of **these tests** on the chart.
For a realized check, take column mass $b$ and several row groups.
Give each group of prescribed degree $d$ a circular band to the
columns of width $d/b$ in relative units. Then each column has
the same degree $v$. There are no other originals except for the
indicated separate equal five-cycle blocks. Finite cyclic subdivisions
and proportional blow-ups realize all rational data, including
the maximizing group.

* For the first degree test use five extra blocks of mass $10^{-7}$
  each, row mass $.458$, remaining column mass, and two row degrees
  $.531,.44$. Choose the unique group sizes making $h=.2401$,
  including the cycle. The result is nonbipartite.
* For the small-contact test and for the directional test take
  $b=.53$, full row group $.01$, low row group of mass $t$ and degree
  $d$, remaining rows of degree $(.2401-.01b-td)/(.47-.01-t)$.
  Use $(t,d)=(.0044,.02)$ and $(.04,.3544)$ respectively.
  In the latter example the lower rows miss more than $.20$ of
  the columns, and columns miss less than $.04$ of the rows.

In each case the highest row degree $p$ is the maximum, hence
$D=p(1-p-v)$. The checker bounds crossing at prescribed size by
$\min_\theta[a_+\theta+\int(f-\theta)_+]$ over attained degree
levels, $a_+=.432585$, which bounds every target side degree sum.
It checks strict $R$ and $A_f$ inequalities.

**A remaining case.** In the complete rectangle on masses $.47,.53$
take a full row group $.01$ and low row and column groups $X,Y$
each of mass $t=.022$. Let the remaining row and column groups
be $U,V$ of masses $r,s'$ respectively. Remove biregular bands
of total mass $td$ on each of $X\times V,U\times Y$, $d=.17$,
and of mass $.009-2td$ on $U\times V$. These all fit by the
checked capacities. The pivot sees all columns. The column degrees
need no longer be constant. The actual relative hole caps are
$d/.53$ and $d/.47$, exceeding $.32,.36$ respectively. The four
non-full classes have whole-space omission degrees $d,d,
(.009-td)/r, (.009-td)/s'$.
This gives $h=.2401,\ p=.53,\ D=.009$ and
$\sigma=423356591/55626000000$. The two lower groups have
degrees below $.4315$ and nobody is below $.10$. Thus the
small-contact cut would have to be spanning. A cut with $.10$
caps would have to be proper. Positive common neighbors of every
pair of rows force all rows on one side, and every column has
positive degree. This unique partition fails the caps.
The checker verifies $A_f>.000112$ and $R>2\cdot10^{-8}$ as well.

This is a surviving prefix, **not** an order attaining $B_*$.
The inherited $.044946420793777187$ remains an upper throughout
the chart. To close the row one still needs a comparison controlling
such simultaneous concentrations and the other surviving histories.
