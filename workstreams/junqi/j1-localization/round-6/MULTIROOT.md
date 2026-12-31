# M43 · Mixed attachments up to 44.5 percent of retained mass

**Theorem.** In a triangle-free designated prefix partition the vertices
into a core $K$ of mass $c=1-e$, and exterior $E$, $0\le e\le.0073$.
Allow arbitrary legal originals in $E$. In this note **divide by the
core mass** when describing the core and individual contacts to it.
Require a proper retained bipartition with sides $a\le b=1-a$,
$a\in[.48,.50]$. The relative mean crossing omission is in
$[.0235,.0318]$, with maximum relative row and column omissions at most
$23/140,19/140$, respectively. For almost every exterior root its
original degree $d$ into $K$, in core units, is at most $.445$, with
mean $\bar d\le.167$ for the normalized exterior measure. Then
$$
                         V_W\le .043654550558804 .
$$
The degree ceiling is considerably above the .16 used in
[R5, Theorem C](../round-5/MULTIROOT_ATTACHMENT.md). We use the
stronger mean hypothesis and a smaller mass range. The estimate
holds for **all** chronological suffixes.

## One contact rank and two internal clocks

Use the normalization and labels of [R5 §§1–3](../round-5/MULTIROOT_ATTACHMENT.md)
except for measuring each per-root allowance in units $c^3$.
The core score has scale $c^4$, and the one-exterior class has scale
$ec^3$. Comparisons on four distinct labels split according to their
exterior count. At core steps the true core score can only decrease
when exterior witnesses are restored. We discard this common loss
once, without assigning a separate copy to each root.

For an exterior vertex put all core originals before its original
contacts and retain the entire suffix. This is the **same** prefix
reordering for all roots. Write $P,Q$ for its installed contacts on
the two sides. Put $k=.17$, a common cap, $D=ab\kappa$ for retained
omission and $s=P+Q$. Core lives at contacts are bounded by
$\min(ab-D,ab-b(s-b)_+)$, since all originals in the contacted
rectangle are dead and $PQ\ge b(s-b)_+$. The integral over all
contact ranks is
$$
 ab(b+a/2)-bD-D^2/(2b)\le
 T_0=.25(1-.48/2)-.48\cdot.52\cdot.0235/2 .
$$
Stop on first exceeding rank $b+ka$. Then $P>ka,Q>kb$, so all
original spokes die by the core caps. At the stop let $x,y$ be the
radii of the installed internal masses $a^2x^2/2,b^2y^2/2$.
The selected-strip lemma gives live fraction at most
$$
 L(x,y)=(1-x)(1-y)+k[R_k(x)+R_k(y)] ,
$$
with the retreats of [M14 (3)](../round-4/BILATERAL_CONCENTRATION.md).
Subsequent lives cannot increase. Integrating the excess over this
last cap at ranks beyond $b+ka$ saves at least
$$
 Z=\frac{.48^2}{4}(1-k-L(x,y))_+^2.
$$
This is the contact part of the stopping inequality of R5.

On core suffix events the root can earn on its spokes for at most
$D+(a^2x^2+b^2y^2)/2$ installation mass. When $d>k$, it must touch
just one side originally. Indeed every one of its original row
neighbors misses every one of its original column neighbors, forcing
$d\le kb+ka$ if it has both. If all spokes meet the side of mass
$w$ and current radius $v$, the live spoke mass $m$ satisfies
$$
 w^2v^2\le w^2-2dm+m^2 .
$$
No installed pair joins a live endpoint to any original neighbor
of the root, and the forbidden ordered pairs include the diagonal.
Integrating $m\le d-\sqrt{(d^2-w^2(1-v^2))_+}$ against $w^2v\,dv$
up to the stopping radius saves at least
$$
 J(d)=\tfrac13[d^2-.52^2(1-\min(x,y)^2)]_+^{3/2}.
$$
For $d\le k$ put $J=0$ instead. This payment and $Z$ are on disjoint
comparison roles. All $x,y$ come from a single nested core history.
Restricting to time before the stop on one role and after on the
other does not permute any earlier events.

## Why only the average degree pays for the excess

On the whole state square we have, uniformly in $0\le d\le .445$,
$$
 d[.008+(.25x^2+.52^2 y^2)/2]-Z-J(d)\ \le\ .13d .              \tag{1}
$$
Here $D<.008$. To verify (1) use the seven consecutive degree
intervals with endpoints
$0,.17,.28,.32,.36,.39,.42,.445$. For $d>0$ on $[l,r]$ divide
by $d$ and lower bound $(Z+J)/d$ by $(Z+J_l)/r$ using the radical
at $l$ (zero on the first interval). The second interval uses
the one-sided estimate only for $d>.17$. Equality belongs to the
first. At zero the assertion is direct.
[The checker](focus6.py) uses the closed four-child subdivision
of [attachment5.py](../round-5/attachment5.py). Upper radii give
the positive part and lower radii the new radical. The retreat
upper on cells meeting the first branch is the lesser of the upper
radius and an upper bound on $\sqrt{2k}$. On cells wholly on the
second branch it uses the decreasing left-end value. Each
subtracted square root is rounded down at scale $10^{15}$.
The [receipt](certificates/focus6.log) gives every degree interval
and the continuous coverage counts. No order enumeration is used.

Hence the one-exterior allowance is $ec^3 W$ with
$W=T_0+.13\cdot.167$. For two or more exterior labels apply [R5
(1)](../round-5/MULTIROOT_ATTACHMENT.md) on these disjoint classes.
As in its Theorem C, drop the star savings and negative squared
degree term and retain the duplicate-original correction. With
exterior internal mass at most $e^2/4$, the remaining coefficients
are $P=.1875+.167$, $R=.25+.167/2$ and $1/12$. For the retained
upper $U$ use [the signed comparison](FOCUS2.md#1-shared-signed-clock-certificate)
at $n=140,F=42$ with ordinary caps equal to the maxima and no high
sets. The last signed receipt gives $U\le .043398286838506$. Thus
$$
 V_W\le c^4U+ec^3W+e^2c^2P+e^3cR+e^4/12 .
$$
The script checks a positive derivative in $e$ by retaining the
first term $(W-4U)c^3$ at the right endpoint, and bounding each
other monomial below by its nonpositive coefficient part times
the upper power of $e$ and $c=1$. This gives the claimed upper.

For finite samples the contact integrals are decreasing right sums
and the two counts of forbidden pairs remain valid. Intersecting
labels cost $o(1)$ in score units. Mark the colors first, and apply
[R5 §1](../round-5/MULTIROOT_ATTACHMENT.md) with conditional degree
concentration and one marked core subsequence. The strict slack of
the common .17 cap over the two individual caps guarantees the
one-sided alternative even for sampled roots just above .17.
The $o(1)$ degree errors at .445 and the radius boundaries vanish by
continuity of the displayed bounds on each applicable closed piece.
The case $e=0$ needs only the retained estimate.

## How the hypotheses follow on a full set of signatures

Assume [the common Focus moments](FOCUS2.md), $p\le p_0=.501$,
$E=\{f\le t\}$ where $t=.44$, and $e\le.0073$. The retained cut
exists by the same minimum-degree argument, since
$(t-.0073)/.9927>.4$. On the retained labels
$(t-f)(p_0-f)\le0$. On the exterior this integrand is at most
$p_0(t-f)$. Use $\mu=2h$ and
$V=h-4h^2-\sigma\ge H-4H^2-\sigma_1$ to obtain
$$
 \int_E f\le te-\delta,\qquad
 \delta=\frac{H-4H^2-\sigma_1-(p_0-2L)(2H-t)}{p_0}>.002 .
$$
This follows by integrating the quadratic and using
$V-(p_0-\mu)(\mu-t)$ for the full integral. It excludes $e=0$.
Thus $\bar d\le(te-\delta)/(ec)<.167$, since this ratio increases
up to $.0073$ on its nonnegative range. Each $d\le t/c<.445$.

The whole-space retained edge mass is at least $L-te+\delta$, so
$a\ge (L-te+\delta)/(p_0c)>.48$ by the maximum degree on the smaller
side. This lower ratio decreases with $e$. The retained density
is at least $L+\delta$ because $L(2-e)>t$, and at most $H/c^2$.
Use $ab\in[.48\cdot.52,.25]$ to get the two relative mean bounds.
Finally $(t-e)/c$ bounds the retained relative minimum degree below.
Its value at $.0073$ is above both
$.52(1-23/140)$ and $.50(1-19/140)$. This verifies the directional
caps. All scalar implications are checked on the closed endpoints.

## Two larger exterior populations

**Theorem.** The same conclusion of strict all-order exclusion
holds on both rows below. Keep all the original triangle-free
and coloring conventions. Use the maximum relative retained
omissions $.12$ on rows and $.05$ on columns. Impose no mean
attachment hypothesis.

|$e$ at most|$a$|$\kappa$|maximum $d$|$V_W$ at most|
|---|---|---|---|---|
|.025|[.488,.5]|[.013,.018]|.230|.043715346561081|
|.047|[.498,.5]|[.025,.040]|.208|.043710503191852|

These domains complement the small-tail estimate. Both permit
higher exterior degree and larger omission maxima than R5 Theorem C,
under different aspect and mean omission conditions. The first
allows both pivot orientations and both internal-mass signs in
Focus 2, as witnessed [below](FOCUS_REALIZATIONS.md#four-larger-tail-realizations).
For nonvacuity of the second at its mass endpoint, take a balanced
retained biclique with a cyclic omission band of relative width
$.03$. Split the exterior into equal independent classes, joining
them completely. Give them disjoint column neighborhoods each
of size $.208$ in core units. This graph is triangle-free and has
five-cycles, by selecting both classes, a neighbor of each and
a common retained row. Its membership in any Focus chart is
unnecessary.

**Proof.** Denote the lower aspect bound by $a_0$, put
$b_0=1-a_0$, and let $m,n$ be the two endpoints of the mean
omission interval. Reuse the stopping argument with $k=.12$.
The contact saving now uses coefficient $a_0^2/4$. In the radical
use $b_0$ in place of $.52$. For a degree band $[l,r]$ this
bounds the excess over $T_*$ by
$$
 r[n/4+(.25x^2+b_0^2 y^2)/2]
 -a_0^2 (1-k-L)_+^2/4
 -\tfrac13[l^2-b_0^2(1-\min(x,y)^2)]_+^{3/2}.
$$
The first band starts at zero and all later bands begin above
$k$. The [rational subdivision](attachment6.py) bounds this
expression throughout the state square by $\eta=.0102$ on
the bands with endpoints $0,.205,.217,.225,.23$ in the first
case and by $\eta=.0036$ on $0,.19,.20,.205,.208$ in the second.
Use
$$
 W=.25(1-a_0/2)-a_0 b_0 m/2+\eta .
$$
The signed comparison with radius resolution 100 and fill
resolution 30 gives the two retained ceilings
$.043059982076200$ and $.042803417591103$. At the closed endpoint
$k=.12$ apply the finite stopping argument with caps enlarged by
vanishing errors, then pass to the stated limit. The one-sided
threshold is strictly below the left endpoints of all bands with
a positive radical.

In the multiple-label coefficient retain both the duplicate
original and core-star savings of R5 (1). With $d_0$ the
individual upper and $\bar d$ the mean into the core, the two-label
coefficient satisfies
$$
 P\le .1875+\bar d-[.5+a_0(1-k)]\bar d^2
 \le .1875+d_0-[.5+a_0(1-k)]d_0^2 .
$$
Indeed the normalized retained edge mass is at most $1/4$,
the internal exterior mass at most $e^2/4$, and the minimum
retained degree at least $a_0(1-k)$ in retained units. Apply
Jensen to the squared exterior degree on the retained vertices.
The polynomial is increasing through $d_0$. Use $R=.25+d_0/2$
and the same $1/12$ as before. The [receipt](certificates/attachment6.log)
uses the same derivative check in $e$, including the one-sided
case $e=0$ by the retained estimate. Thus the bound holds for
positive masses throughout, without requiring the two exterior
classes in the nonvacuity example.
