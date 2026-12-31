# H27 · A common core and stopping times for a population of roots

These are **all-order** theorems for the normalized *designated* score.
They concern an actual colored prefix, with no inference about a general
Betti continuation measured from that prefix. A graphon statement applies
also on a common pullback, allowing a fractional coloring. All decimals
in hypotheses and upper bounds are exact rationals.

## All-order consequences

Write the space as a core $K=A\sqcup B$ of mass $c=1-e$ and exterior
$E$ of mass $e$. Use **whole-space** masses $a=|A|\le b=|B|$,
$z=ab$. The prefix is triangle-free, its restriction to $K$ is
bipartite on this cut with edge mass $H=z-D$, and row and column
omissions, relative to the opposite core side, are at most $k$. Thus
$\kappa=D/z\le k$. The exterior-to-core original degree at $w$ is
$d_w$, with mean $d$ on $E$. Unless specified, the exterior has
arbitrary internal originals. All suffixes, including interleaved
core, spoke and exterior-to-exterior installations, are allowed.

**Theorem A (mixed attachments).** Assume $a/c\in[.49,.50]$,
$\kappa\in[.055,.07]$ and $k=.07$. In any of the following five
closed ranges the displayed upper holds for $V_W$. The degree column
bounds $d_w/c$ almost everywhere. It need not be constant.

| mass at most | degree at most | upper | margin above this upper to $B_*$ exceeds |
|---:|---:|---:|---:|
| .005 | .510 | .043422662630200 | .000304631 |
| .010 | .400 | .043614212889696 | .000113081 |
| .020 | .275 | .043630492782169 | .000096801 |
| .030 | .230 | .043631558050179 | .000095736 |
| .047 | .200 | .043691910475637 | .000035383 |

There is no side constraint on the attachments. The .510 condition
is automatic. For an exterior root touching both sides, each neighboring
row misses all its column neighbors and vice versa, so $d_w\le kc$.
A root touching one side has $d_w\le b$. These assertions also follow
by Tonelli for weighted kernels. The last line includes nonbipartite
prefixes. For example, take a balanced core with a cyclic .06 omission
band, two exterior classes of equal mass, all originals between the
classes, and disjoint column neighborhoods of mass $.20c$ for each
class. The classes, one column in each neighborhood and a common
ordinary row give a five-cycle of positive density. No triangle exists.

**Theorem B (extreme rows, H24).** Set $a=.47-e$, $b=.53$,
$.011\le e\le.015$. There are no originals in $E$ or from $E$ to $A$.
Assume $0\le d_w\le.25$, $.20\le d\le.25$, $H=.2401-ed$, and
$$
 k_A\le k_0=\frac{D}{(a-.01)b},\qquad k_B\le .025.
$$
Then $V_W\le .043723294221442$. At $e=.0127$, $d=.225$ the upper
is $.043662447565681$. This includes the entire suggested cyclic-band
family from [Round IV](../round-4/FOCUS2_COMPLETE.md) because the
nonfull retained rows have omission $k_0$ and the retained column
omission is $D/z$. Those regular bands need no particular placement.
If exterior degrees vary, the displayed core caps must still be checked.
This is a parameter neighborhood in a structured family. It makes no
claim that a ball in an unrestricted graphon metric is contained in that
family, or that the family exhausts Focus 2.

## 1. Label accounting, shared witnesses and the limit convention

For a finite graph use masses $1/n$ per label, unordered pair masses
$1/n^2$ and $1/n^4$ per successful comparison (post-installation).
Complete the order if necessary. Put core originals first, then other
originals, preserving the entire suffix. The prefix contributes a
fixed triangular number by triangle-freeness. Decompose as in
[the induced comparison identity](../round-3/ATTACHMENT_DECOMPOSITION.md)
$$
 q=c^4Q_K-L+J_1+J_{\ge2}+o(1).
$$
Here $Q_K$ is the induced order's score normalized on $K$, $L$ counts
the successful induced comparisons lost in the full graph, and $J_i$
classifies disjoint comparisons by exterior labels. Repeated labels
cost at most $(\binom n3+\binom n2)/n^4$ in total. On a core step $f$,
for a core original $g$ alive on restriction, let $Z(g,f)$ be the
exterior labels seeing both ends by that step. Its charge is exactly
$1_{Z\ne\emptyset}$, split as $1/|Z|$ among these labels if desired.
In particular one cannot claim the full loss separately for two roots.

Here is also a measurable continuum version of the available debit.
In the conditional pair-mark model let $p_t(v,w)$ be the probability of
installation **before** time $t$ given the vertex marks. For a core
original $ij$ and core suffix installation $f$ at $t$ put
$$
 m_S(i,j,t)=\int_S p_t(i,w)p_t(j,w)\,dw,\qquad S=K,E.
$$
A lower debit $L_0$ integrates $1_{m_K=0<m_E}$ over such ordered
comparison roles (unordered pair measures, i.e. factor $1/4$ on ordered
vertices, and their original and suffix pair marks). Allocate it with
density $1_{m_K=0<m_E} p_t(i,w)p_t(j,w)/m_E$ on $E$, zero at $m_E=0$.
The functions are measurable by the pair kernel and Tonelli, the total
price per slot is at most one, and this measure on $E$ has mass $e$ before
weighting. Intersections of neighborhoods are taken on the original
vertex space. No independence of two roots' neighborhoods is used.

For precision, under marked sampling the expected finite $L$ has
liminf at least $L_0$. Conditional on the four vertices and the two
comparison marks, independent fresh vertices provide a witness in $E$
with probability tending to one where $m_E>0$. For the core, let $d_K(i,j)$ be the essential
infimum over an independent core vertex $w$ and its two incident
marks of the maximum birth of $iw,jw$. This is measurable by
rational sublevels. On $m_K=0$ one has $d_K(i,j)\ge t$. Equality
is null since the disjoint pair $f$ has an independent atomless
marginal time, and restricting the event to a core suffix pair
preserves this null property. For each other core label, **including
either endpoint of $f$**, its two incident births have maximum
at least $d_K(i,j)$ almost surely by Fubini before restricting to
the comparison event. Therefore all these possible witnesses require
a time strictly greater than $t$. This argument allows ties among
edges sharing an endpoint, in any tie resolution. The positive
exterior-witness test above uses strict earlier births.
Fatou gives the lower debit. We need no upper semicontinuity of $L$.
In Theorem A the final upper may therefore be reduced by $L_0$ on
each **fixed marked law**. Its uniform bound drops $L_0$. Theorem B
instead bounds $c^4Q_K-L$ **jointly** in one case and never deducts
$L_0$ on top of that bound.

The remaining arguments can all be made on the sampled finite order.
Use [marked representation and sampling, Theorem 1](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md)
with all vertex colors retained. Class sizes, densities and individual
class degrees have simultaneous $o(1)$ errors in probability, by
conditional independence, Hoeffding and a union bound. The marked
credit is bounded by the expected sampled credit up to $o(1)$, since
deleting witnesses cannot destroy a certified comparison. Thus it
suffices to bound the finite order uniformly, allowing parameters
converging to the closed hypotheses. All bounds below are continuous
at the limiting inputs or use closed alternatives at their boundaries.
Use the actual finite caps enlarged by $o(1)$ if needed. The retained
aspect never exceeds $1/2$ after naming the smaller retained side
(in A either orientation is allowed). All limiting caps used in the
core theorem are strictly below .10. Finite clock endpoints lie within
$o(1)$ of their stated limits. If a threshold is met exactly, the
before/after ranks differ by at most one insertion, and the proof
below gives the stated bound on either limiting face. These conventions
also cover deterministic finite sequences with converging parameters.
No separate finite-$n$ numerical gap is asserted here.

## 2. Disjoint multiple-exterior classes

Let $I$ be unordered original mass within $E$. For four distinct
vertices at most one credit comes from each perfect matching containing
an original. Subtract two from this count on an original star with
three leaves, since the first leaf pair kills the other two opportunities.
This is the [four-label cap](../round-4/FOUR_LABEL.md).
With $f_E(v),f_K(v)$ denoting exterior and core original degrees on
$v\in K$, it gives
$$
\begin{aligned}
J_{\ge2}\le{}&
 \tfrac{e^2}{2}(H+2cd-d^2)-\int_K f_K f_E^2
       +(c^2/2-H) I\\
 &+e^3d/2-\tfrac13\int_K f_E^3+ec I+e^4/12+o(1).             \tag{1}
\end{aligned}
$$
For two exterior labels, the pairing of the exterior pair with the
core pair gives $e^2 H/2+(c^2/2-H)I$. The other two matchings have
independent disjoint pair indicators with mean $d/c$, giving
$e^2(2cd-d^2)/2$. There are two possible core star centers before
division by $2!2!$. For three exterior labels sum incidences of
originals in the three matchings (an upper bound on their union
indicators), subtract twice the core star and divide by $3!$.
Four exterior labels give at most two successes per four-set. Indeed,
three matching representatives would intersect pairwise, hence form
a triangle or a star. Repeated vertices cost $o(1)$.

Use $I\le e^2/4$ by Mantel,
$\int_K f_K f_E^2\ge(1-k)a(ed)^2/c$ and
$\int_K f_E^3\ge(ed)^3/c^2$ by Jensen. In B, $I=0$,
$f_E$ on the core is supported on $B$, and the two denominators
improve to $b,b^2$. There is then no four-exterior success, so the
last $e^4/12$ is removed.

## 3. A stopping rank coupling the core and the spokes

Fix an exterior vertex $w$. Its contribution to $J_1$ per unit
exterior mass has exactly two sources. At installations $wv$, $v\in K$,
count live core originals. On core suffix steps count live original
spokes from $w$. Prefix comparisons between the two classes are
already in the first source. Let $P,Q$ be current installed contact
masses of this same vertex in $A,B$, respectively, and $s=P+Q$.
All original incidences in its contacted rectangle are dead. Thus the
live core mass at a contact is bounded by
$$
 T(s)=\min\{H,z-b(s-b)_+\}.
$$
Indeed at fixed $s>b$, $PQ$ is minimized at an endpoint,
and $b(s-b)\le a(s-a)$. Integrate with respect to contact rank to get
$$
 T_* = z(b+a/2)-bD-D^2/(2b).                                  \tag{2}
$$
In a finite order, post-contact counts obey the right-endpoint bound
of this nonincreasing function. Partial rank intervals cost $o(1)$.

Stop just as $s>b+ka$. Both $P>ka$ and $Q>kb$ hold, the latter
since $b+ka-a\ge kb$. All original spokes die by this contact by
the core caps. Use $x,y$ for the actual core internal radii at the stop,
so the installed internal masses are $a^2x^2/2,b^2y^2/2$.
Before the stop the total spoke credit is at most
$d_w[D+(a^2x^2+b^2y^2)/2]$. This includes every possible core fill.

At the stop the remaining live core mass is at most $zL(x,y)$ where
$$
 L=(1-x)(1-y)+k[R_k(x)+R_k(y)].
$$
Use [the selected-strip lemma (3)](../round-4/BILATERAL_CONCENTRATION.md).
Select the highest $x$ fraction by internal degree in $A$ and $y$ in
$B$. Their internal degrees are positive and the selected fractions
at relative degree at most $k$ have masses at most $R_k(x),R_k(y)$.
Stronger labels have no lives and other selected labels have live
relative degree at most $k$. The remaining rectangle costs $(1-x)(1-y)$.
The checker uses the weaker bound
$$
 R_k(x)\le
 \begin{cases}
 \min(x,\sqrt{2k}),& x^2\le2k-k^2,\\
 x-k-\sqrt{x^2-2k+k^2},&x^2>2k-k^2.
 \end{cases}
$$
In particular $R_k\le\sqrt{2k}$. The second branch decreases.
After stopping, the actual survivors can only decrease. Integrating
the excess of $T(s)$ over $zL$ on $s>b+ka$ saves
$a^2b(1-k-L)_+^2/2$. We obtain the per-root bound
$$
 T_*+d_w[D+(a^2 x^2+b^2 y^2)/2]-a^2 b(1-k-L)_+^2/2.             \tag{3}
$$
Every pair $(x,y)$ used comes from the same nested core trajectory.
Even if optimization over this pair is relaxed separately afterward,
(1), the induced loss and the core score are paid only once.
The two sources in (3) have disjoint roles. Exterior-to-exterior
suffix events or originals may cause earlier deaths, and their own
credits are included only in (1).

## 4. Theorem A certificate

In this paragraph use core units ($c=1$ in the local formulas).
Put $a_0=.49$, $A=.50$, $B=.51$, $k=.07$, $D_0=.49\cdot.51\cdot.055$,
$H_0=.25-D_0$. From [directional contact caps](../refinement/asymmetric_caps.md)
and [split curvature](../../effective-local-radius/SPLIT_CURVATURE.md)
the normalized retained upper is
$$
 U=B_+-.2116(a_0-.432585)^2-D_0^2/2-D_0^3/(6A^2),
 \qquad B_+=.04372729422144104837.
$$
Use $B_-=.04372729422144104836<B_*$. The function
$ab(b+a/2)$ is at most $.25\cdot.755$. The checker proves on the
**whole square**
$$
 .20[k/4+(A^2x^2+B^2y^2)/2]-a_0^2 A(1-k-L)_+^2/2\le.0039.
$$
Thus at normalized degree cap $d_0$ in the table use
$$
 W=.25\cdot.755-A D_0-D_0^2/(2B)+.0039+
     (d_0-.20)[k/4+(A^2+B^2)/2].
$$
Bound (1) in the same units using
$$
 M_2=(H_0+2d_0-[1+2a_0(1-k)]d_0^2)/2+(.5-H_0)/4,\qquad
 M_3=(3d_0-2d_0^3)/6+1/4 .
$$
The net coefficient of $H$ is positive. The degree polynomials are
increasing up to $d_0$ as checked. Restoring whole-space units,
$$
 V_W\le c^4U+ec^3W+e^2c^2M_2+e^3cM_3+e^4/12.
$$
The checker lower bounds the derivative in $e$ on each closed range
by keeping $(W-4U)c^3$ at the right endpoint and replacing each
remaining monomial by its negative part with $c=1$ and maximal $e$.
Thus evaluation at the mass endpoint suffices. At $e=0$ use the core
bound directly.

## 5. Theorem B, contact and spoke bounds

Return to whole-space units. Use $k=.025$ on **both** sides,
$k_0=D/[(a-.01)b]\le k$, and constants
$$
 A_0=.455,\ A_1=.459,\quad
 d_0=.25,\quad p=.35,\quad X=.07,\quad Y=.13,\quad G=.225.
$$
Here $A_0\le a\le A_1$ and $\sqrt{2k}\le G$. Replace (2) by the
stronger contact rate and its integral
$$
 T'(s)=H-(1-k_0)b(s-b)_+,\qquad T'_* = Hc-(1-k_0)a^2b/2 .
$$
Indeed the original mass in the contacted rectangle is at least
$P(Q-k_0b)$. At $s=b+ar$, $0\le r\le1$, the minimum over $ar\le P\le a$
is $(1-k_0)zr$, since $(1-k_0)b\ge a$ and the quadratic is concave.
In particular $T'(b+ar)/z\ge(1-k)(1-r)$ because $\kappa\le k_0$.

Now stop on the first $P>ka$. The root has spokes only into $B$, all
dead by this stop. One can equivalently stop earlier at the first
contact with a full row, if earlier, as in [the full-row lemma](FULL_ROWS.md).
In either case the rank just before stopping is at most $b+ka$.
Let $x,y$ be the two radii at this stop. Using the post-stop bound $zL$
of Section 3 gives a debit of at least
$$
 a^2b(1-k)g^2/2,\qquad g=(1-k-L/(1-k))_+ .                       \tag{4}
$$
Indeed the positive excess on the rank variable $r\ge k$ dominates
$z(1-k)(g-(r-k))_+$. No missing edge is charged for having been
used by a different root. We are counting only the actual live core
rate at the distinct contacts of this root.

### Shared core alternative

Use the **same global order** for the following two cases.

* Early. Some exterior vertex attains contact rank at least $b+pa$
  before the core $B$ radius reaches $Y$. Then
  $c^4Q_K-L$ is at most the usual core upper **minus .000040**,
  proved below. Apply (4) to every root without any extra tail debit.
* Late. For every root, at every rank $s=b+ar$, $r\ge p$, the
  actual $B$ radius $v$ is at least $Y$. Select the highest $Y$
  fraction of columns by internal degree there. Their live mass in
  units of $z$ is at most $kR_k(v)\le kG$, by containment in the top
  $v$ fraction. In the rest, all contacted row-column pairs are
  unavailable. The mass of such pairs is at least $P(Q-bY)$, which
  is at least $z(1-Y)r$ by the same endpoint test since $(1-Y)b\ge a$.
  Thus the live rate divided by $z$ is at most $(1-Y)(1-r)+kG$.
  Integrate its gap below $T'(s)/z$ on $r\in[p,1]$.
  On the disjoint interval $[k,p]$ retain at least the truncated
  triangle with base $\min(g,p-k)$ from (4). The resulting debit is
  at least $a^2b\,C/2$, where
  $$
  C=\max\Big\{(1-k)g^2,\quad
       (1-k)\min(g,p-k)^2+(Y-k)(1-p-kG/(Y-k))_+^2\Big\}.         \tag{5}
  $$
  In the early case set $C=(1-k)g^2$. Taking a maximum prevents
  reusing any contact interval.

The early test is made **once**, with one global core loss. A root of
very small mass can force this case in finite samples. The proof uses
the uniform upper on either outcome and needs no convergence of this
test as a functional of a graphon.

### Proof of the early core debit

Use [the clock identity (2)–(3)](../contacts/CONTACT.md) and
[the .10 contact proof](../refinement/asymmetric_caps.md) on the
retained core. In whole-space units, with
$dT=a^2x\,dx+b^2y\,dy$, the order excess is
$z\int[\ell-(1-x)(1-y)]\,dT$ before inversion, split and fill
payments. Here $\ell$ is the fraction of the original rectangle
alive in the **full order**, sampled at core events. This change
measures $c^4Q_K-L$ directly. All live upper bounds and lower bounds
on dead mass in the contact proof persist under removal of more
survivors. The core prefix term is unchanged. The contact proof gives
the usual upper
$$
 c^4F(a/c)-D^2/2-D^3/(6a^2)+o(1).
$$
Two pieces of slack are available separately.

1. Inversions between ranks $x\in[.03,X]$ and $y\in[Y,.75]$
   with the $x$ rank first are unused. To check the allocation,
   the initial cubic uses only first ranks through $\kappa\le.025$,
   and the two reserved lagging rectangles use first ranks at least
   $.75$. The remaining local inversion terms in that proof also
   only claim first ranks above $.75$ (the $R_A,R_B$ tests).
   Split losses are separate terms. So if the chosen early contact
   has $x\ge X$, this entire rectangle is inverted and the unused
   loss is at least
   $$
      A_0 b(X-.03)(.75-Y)\,3(b^2-A_1^2)/16>.000040 .
   $$
2. Beyond the initial segment $\max(x,y)\le\kappa$, any negative
   internal excess can be kept. Indeed every later upper on the excess
   is a sum of nonnegative rate, split and inversion allocations, or
   the nonnegative lagging allowance. One may first bound the positive
   part by the same allocations and then subtract the negative part.
   If the chosen contact has $x<X$, its live fraction from then on
   is at most $1-(1-k)p$. At additional internal mass $t$ the actual
   radii satisfy by Cauchy
   $$
      x+y\le Z(t)=
      \sqrt{(A_1^2 X^2+b^2Y^2+2t)(A_0^{-2}+b^{-2})}.
   $$
   This follows by starting at $x<X$, $y<Y$ and measuring both clocks
   along the same future path. The next $.0069$ internal mass exists
   for all sufficiently large samples by capacity. At $t\ge.0003$
   the initial segment has ended because
   $(A_1^2+b^2)k^2/2<.0003$. The unused negative part is at least
   $$
     A_0 b\int_{.0003}^{.0069}((1-k)p-Z(t))_+\,dt>.000040 .
   $$
   The checker uses right-endpoint rectangles of width $.0001$ and
   an upper square root. Under finite interpolation, the post-state
   $\ell$ is bounded by the same loss all along each internal step.
   The rank cutoffs have vanishing endpoint errors.

We never add the two slack estimates. In particular the argument
does not price a premature death a second time through an induced
comparison loss.

### Spoke survival on the actual column clock

The spoke allowance before the stop on fills and $A$ steps is at most
$d_w D+d_0 a^2x^2/2$. To handle $B$ steps, write $v$ for current
column radius and $m$ for the remaining original spoke mass. No
installed column pair can join a live spoke endpoint to another
column already contacted by this root. Consequently if at least
$q$ column mass has been contacted and $q\ge m$, then
$$
 2qm-m^2\le b^2(1-v^2).
$$
This counts the forbidden ordered pairs within the column square
including the diagonal. In particular if the actual contact mass
is at least $q\ge d_0$, then $m\le\min(d_0,q-\sqrt{(q^2-b^2(1-v^2))_+})$.

Without an additional contact constraint, take $q=d_w$ and replace
the cap $d_0$ by $d_w$. Integrating against $b^2v\,dv$ from 0 to
$y$ gives
$$
 d_w b^2y^2/2-(d_w^2-b^2(1-y^2))_+^{3/2}/3.
$$
This integral is nondecreasing as a function of $d_w\le d_0\le b/2$.
On the positive radical branch the negative derivative term is at most
$d_0^2\le b^2/4$, and $b^2y^2/2\ge3b^2/8$. Thus one can use $d_0$
in the entire integral. Let $D_1(y)$ be the subtracted term at $d_0$.

If $y\ge j=.615$, use the contact level $q_0=.87b$. If this contact
mass has been reached by column radius $j$, retain the trivial
$d_0$ rate before $j$ and use the stronger $q_0$ cap thereafter.
Its integrated debit against $d_0 b^2y^2/2$ is
$$
 D_2(y)= (w-m_0)_+^2(2w+m_0)/6,\qquad
 m_0=q_0-d_0,\quad w=\sqrt{(q_0^2-b^2(1-y^2))_+}.
$$
Indeed $w\le m_0$ at $j$ by the checker, and the positive rate
loss integrates as $\int_{m_0}^w(u-m_0)u\,du$ when $w>m_0$.
If instead this level has not been reached by $j$, contact rank
there is at most $q_0+ka$ because the stop has not yet occurred.
On the ensuing rank interval $[q_0+ka,b]$ the baseline rate is
$H$ but the selected columns bound $\ell\le 1-j+kG$ holds throughout.
This supplies
$$
 D_3=(b-q_0-kA_1)A_0 b(j-k-kG)
$$
in addition to $D_1$. It uses ranks below $b$, disjoint from (4)–(5).
An equality at a stopping or crossing time is interpreted by actual
event order, with at most vanishing partial-slot errors. Overall use
$$
 D_s(y)=
 \begin{cases}
 D_1(y),&y<j,\\
 \max\{D_1(y),\min(D_2(y),D_1(y)+D_3)\},& y\ge j.
 \end{cases}
$$

## 6. Theorem B certificate and summation

For each root the two sources together are at most
$$
 T'_*+d_w D+
 \underbrace{a^2(d_0x^2-bC)/2+d_0 b^2y^2/2-D_s(y)}_{P(x,y)} .
$$
The checker proves $P\le.00135$ in the early case and $P\le-.00128$
in the late case. Since $.015(.00135+.00128)\le.000040$, a single
use of the common core loss makes the latter ceiling available
**after summation** in both cases. This is a restriction on the
joint permissible contact ranks of the population with that core.
It is stronger than discarding the time dependence of their common
induced history.

Combining (1) with the retained theorem gives
$$
\begin{aligned}
 V_W \le{}&
 c^4F(a/c)-D^2/2-D^3/(6a^2)\\
 &+e[.2401c-(1-k_0)a^2 b/2+dD-.00128]\\
 &+\tfrac{e^2}2[H-(1+2a(1-k)/b)d^2]
    +\tfrac{e^3}6[3d-2d^3/b^2].
\end{aligned}
$$
The term $-e^2 cd$ from $e Hc$ cancels the $+e^2cd$ of (1).
Use the split loss $.2116(a/c-.432585)^2$, strengthened to
$.2259(a/c-.432585)^2$ when $a/c\le.432584+1/32$ by the same
[certified curvature table](../../effective-local-radius/SPLIT_CURVATURE.md).
No extremality hypothesis is used.

### Replaying the continuous bounds

Run the adjacent attachment5.py with Python 3, assertions enabled
and the standard library only. Compare with
[the receipt](certificates/attachment5.log). All square roots used
as lower bounds are integer floors at scale $10^{15}$. An upper
root adds one unit. The state tests bisect both coordinates of a
closed rectangle and check all four children unless a bound on the
whole parent passes. Use lower radii for the unselected rectangle,
upper radii or $\sqrt{2k}$ for the retreat, with the decreasing
second branch available only when the whole interval is on it.
This bounds $L$ above. For $P$, choose the larger endpoint value in
$a^2$ after bounding its coefficient above. The remaining column
term $d_0b^2y^2/2-D_s(y)$ is bounded on a cell by the upper radius
value with lower radical debits, using only $D_1$ when the lower
radius is below $j$. This is valid because each underlying integrated
survival ceiling is nondecreasing (the derivative is the nonnegative
surviving rate), and maxima and minima preserve this property on
the interval where each option applies.

The last bisection runs on $(e,d)$ with closed faces. Here
$D=.009-e(b-d)$ and $k_0$ decrease with $e$ and increase with $d$,
the former derivative of $k_0$ having sign
$.009-(b-d)(.47-.01)<0$. Also $a/c$ decreases with $e$. Each
unsigned factor of a positive term is bounded above and each
subtraction below, with signs checked where terms are grouped.
The fixed point is evaluated separately. The script stops with
an error at any unresolved depth cutoff. There is no interpolation
from a grid of orders and no use of numerical evidence as a proof
of the analytic state inequalities.

## 7. Theorem C, a mixed-attachment exclusion across all three Focus charts

Keep all original pivot constraints on their original coloring.
Assume just the common Focus moments
$$
 L=.24007\le h\le H_+=.24013,\qquad
 .007576368\le\sigma\le .007636368 .
$$
Suppose some deletion of mass $0\le e\le .047$ leaves a bipartite
core with **both** relative omission caps at most $.099$, and each
exterior vertex has original degree at most $.16c$ into the core.
The deleted vertices may have arbitrary legal internal originals.
There is no assumption on the retained split. Then for every order
$$
 V_W\le .043714114722951<B_*-.000013.
$$
In particular, the degree assumption is automatic if all exterior
vertices touch both sides of that core, by the observation in
Theorem A. The retained cut need not agree with the pivot.

### One variance budget and the retained orientation

Let $\alpha=a/c$, $d_0=.16$. The average **full** degree $g$ on $E$
is at most $g_+=d_0c+e/2$, by Mantel on the exterior. Take $g=0$
for $e=0$. Between $E$ and $K$ the variance cost is
$e(2h-g)^2/c$. Within $K$, the degree sum on $A$ is at least
$h-eg$ (all core originals go between the sides). Its difference
from the conditional-mean prediction is therefore at least
$h(1-2\alpha)-(1-\alpha)eg$. The test using the centered indicator
of $A$ within $K$ is orthogonal to the between-class test. Thus
$$
 h-4h^2-\sigma
 \ \ge\ \frac{e}{c}(2h-g)^2+
 \frac{[h(1-2\alpha)-(1-\alpha)eg]_+^2}{c\alpha(1-\alpha)}.
$$
The right side uses $0<\alpha\le1/2$, which is guaranteed since
$H\ge h-e(d_0c+e/4)>0$. In fact $H/c^2\ge L$ by
$d_0+.047/4<(2-.047)L$. Also $H/c^2\le H_+/c^2$.

On each closed mass interval $[t,T]=[i,i+1]/10000$,
$i=0,\ldots,469$, put
$$
 G_T=d_0(1-T)+T/2,\qquad
 V_r=.0019592124-\frac{t}{1-t}(2L-G_T)^2 .
$$
This is an upper on the variance available for the second term,
since $g_+$ increases in $e$ and $h-4h^2$ decreases in this density
range. If negative discard the interval. Otherwise
$$
 \alpha\ge A=\frac{L-TG_T-\sqrt{V_r}/2}{2L-TG_T},
 \qquad
 \frac{D}{c^2}\ge D_0=
 \left[A(1-A)-\frac{H_+}{(1-T)^2}\right]_+ .
$$
Indeed $c\alpha(1-\alpha)\le1/4$ and $TG_T$ is an
upper on $eg$. The script rounds the square root upwards and checks
$.453\le A\le .50$ throughout.

### Summation

Use $k=.10$ in Section 3 and the .10 theorem, with slack for
sampling. In retained units $D/c^2\le .25-L<.01$. The same closed
cell proof as for Theorem A verifies
$$
 d_0[.01+(.25x^2+.547^2y^2)/2]
 -\frac{.453^2}{4}(1-k-L(x,y))_+^2\le.005 ,
$$
where $L(x,y)$ is the live fraction upper of Section 3.
Consequently one may use
$$
 U=B_+-.2116(A-.432585)^2-D_0^2/2,\qquad
 W=.25(1-A/2)-D_0/2+.005.
$$
Apply (1), dropping its negative star and squared-degree terms but
keeping the duplicate-original correction $(c^2/2-H)I$. In core
units the combined coefficient of $e^2 c^2$ is then at most
$H/(4c^2)+1/8+d_0\le .1875+d_0$, and that of $e^3c$ at most
$.25+d_0/2$. Put $c_+=1-t$. The script uses
$$
 c_+^4 U+Tc_+^3 W+T^2 c_+^2(.1875+d_0)+T^3 c_+(.25+d_0/2)+T^4/12.
$$
The receipt records the maximum, including all nonnegative-variance
intervals and their endpoints. Sections 1–3 justify the same
finite-to-marked transfer. This conclusion is conditional on the
existence of the stated deletion. The 95.3 percent core retention
theorem alone gives neither of the two degree hypotheses.

### A nonbipartite realization in Focus 2

Take $e=.01$, $c=.99$, $a=.47c$, $b=.53c$, $d=.14c$,
$h=.2401$, and $H=h-ed-e^2/4$. Make the retained crossing
rectangle biregular with mass $H$ by a cyclic band after separate
rescaling to probability units. On two exterior classes of mass
$e/2$ put all edges between the classes. Attach each class to a
different column set of mass $d$ with the two sets disjoint. This
is triangle-free, and the two classes with one column from each
set and a common row induce a five-cycle on positive measure.
All data admit finite realizations along multiples of a common
denominator (partition both core sides into equal relative bins
and take consecutive cyclic bins in each row).

With $p=H/a$, $n=H/b$ the larger full degree is the row degree
$p=2411/4700$. The checker verifies
$$
 \sigma=h-ap^2-bn^2-2d[(n+e/2)^2-n^2]-e(d+e/2)^2
       =47344607541/6227500000000 .
$$
Take the original neighborhood of a maximum row as the canonical
independent pivot. It has mass $p$ in $(1/2,17/32)$. It misses at
most $b-p$ of the two attached column sets together, so the actual
pivot omission mass is at most
$$
 p(1-p)-pn-[2d-(b-p)]e/2=141871419/9366160000<1/64 .
$$
Thus the pivot has the Focus 2 indices and both required moment
intervals. The other [canonical conditions](../../e6-final/domain/README.md)
hold since this is the actual maximum-degree construction in
triangle-free graphs. This example only certifies nonemptiness,
not the coverage of the structural theorem or a converse.
