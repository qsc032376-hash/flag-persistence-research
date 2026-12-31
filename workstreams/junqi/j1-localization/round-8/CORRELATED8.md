# H42 · Four correlated prefixes, arbitrary suffixes

**CLOSED-ALL on the four constructions. CLOSED-LOCAL on four
unrestricted cut balls.** Use asymptotic designated lifetime $q$
and its fixed-prefix envelope $V_W$. All kernels are triangle-free.
No condition of global attainment enters. The [second proof](COHORT8.md)
uses only one cohort deletion and also bounds nearby attachments.

## 1. Rectangles of parameters

Take a measurable test cut $A,B$, $a=|A|$, $b=1-a$, $z=ab$.
The unordered cross-original mass is $h_0=z(1-\kappa)$. Caps $k,l$
bound the relative cross omissions on $A,B$ respectively, a.e.
Let $\alpha=\min(a,b)$. Both orientations are included.

| Domain | $\alpha$ | $\kappa$ | $(k,l)$ | Internal originals | Upper on $V_W$ |
|---|---|---|---|---|---:|
| Narrow | $[.4996,.5]$ | $[.0394,.0398]$ | $(.5525,.045)$ | none | .043221058408697 |
| Broad | $[.497,.5]$ | $[.038,.0415]$ | $(.56,.045)$ | none | .043469104524523 |
| Extended | broad | broad | broad | arbitrary | .043584125298156 |

In particular the first upper is below the [certified lower](../../e6-final/BENCHMARK.md)
$.04372729422144104836$ by more than $.000506$.
All endpoints are included. The theorem does not require that the
test cut be the maximum-degree cut, nor any low-rank approximation.

### Proper cuts, including the large row cap

Use [R4 (5)–(6)](../round-4/SEVEN_REGION_CLOCKS.md), with the two
internal radii $s,t$ on the smaller and larger sides and common fill
clock $v$ equal to the fraction of original cross omissions filled.
Thus actual internal masses are $\alpha^2s^2/2,(1-\alpha)^2t^2/2$.
Write $\ell$ for live originals divided by $z$,
$W_d=1-\kappa-\ell$ and $E=\ell-(1-s)(1-t)$. The baseline is
$F(\alpha)-(z\kappa)^2/2$. Add $z$ times the integral of three rates
$$
 \alpha^2sE-H_{1-\alpha}(t)-J_s,\quad
 (1-\alpha)^2tE-H_\alpha(s)-J_t,\quad -z\kappa W_d .
$$
Here $H,J$ are the pooling and order debits of R4. The product
uses the actual joint curve, including simultaneous advances.

Use [the R7 ordinary-cap enclosure](../round-7/FOCUS7_CLOCK.md).
We supply properness directly. As checked in
[the R5 large-cap proof](../round-5/EXTREME_LOW_ROW.md), the strip
estimate is available at positive paying widths only under its
stated tests. The trim threshold is below one. Neither requires
$k<1/2$. For example the selected fraction $s$ of one side contains
at least $\max((1-k)s,s-\kappa)$ original units. Its live mass
is at most $kr$ with $r$ the retreat at opposite cap $l$.
Here align caps to the sides in the computation. Hence
$W_d\ge (1-k)s-kr,\ s-\kappa-kr,\ (1-2k)s$.
When the last slope is negative its separate lower is dominated
by zero. For the joint signed bound one minimizes
$(1-s)(1-t)+(1-2k)s$ at maximum $t$, then the cheaper endpoint
of $s$, accounting for the **negative** slope. The other side
uses precisely the transpose. All other strip and live bounds
are minima of available uppers as in R7. No within-side contacts
are assumed from missing-degree data.

The signed enclosure is checked with 400 subdivisions per radius
and 100 fill steps $v_j=1-(1-j/100)^2$. For the narrow rectangle
use $d=.0394$ as the computational lower for $\kappa$, for the
broad one use $d=.036$. If $m$ is the true lower endpoint and
$z_0$ the minimum product, retain the following score bound
for each actual history:
$$
 F_{\rm up}(\alpha_{\min})-(z_0m)^2/2+
 \max(z_0\Psi,\Psi/4)
 -z_0(m-d)\int zW_d\,dv .                                     \tag{1}
$$
Indeed the computed upper on fill rate uses only $z_0d$ times
the nonnegative dead lower. One can keep the rest on actual dead
mass since $z\kappa\ge z_0d+z_0(m-d)$. The leading square uses
$m$, independently of this splitting. $\Psi$ is the terminal
value of the R7 potential. Each grid increment uses the largest
upper over all incident cells transverse to that edge. Thus the
trilinear interpolant dominates each rate by the corresponding
partial derivative in the cell, even for negative increments.
On a face an absolutely continuous coordinate fixed there has
zero derivative a.e. there. Integration along the actual clocks
proves (1), with no assumption that successive cell bounds are
realizable together. Use the marked limit passage of R4, including
uniform clock marginals, conditional pair marks and vanishing
finite normalization errors. The upper concerns limits. It does
not certify an exact finite-$n$ inequality without corrections.

The [two propagators](joint8.py) use outward integer rounding as
in R7, both orientations, and the decreasing complete profile
with its [interval certificate](../round-4/light_checks/profile.py).
The C++ copy in a temporary directory changes only the input check
on the two caps to $0<k,l\le14/25$. The R7 integer bounds on the
trim and strip prices and signed products still apply. The caps
remain below one, retreats are bounded by the upper radii, and
$|1-2k|,|1-2l|\le1$. The [second computation](certificates/joint8_full.log)
uses arbitrary integers, both affine endpoints, and another
implementation of incident-edge propagation. It shares elementary
price formulas with R4. All four potentials agree exactly. Read
the tape with radii and caps scaled by $400$, domains by $10^4$,
price scale $10^7$ and profile and final ceilings rounded up on
$10^{15}$. There is no additional window error.

### Allowing arbitrary internal originals

Write $w(i)$ for the relative cross omission of a row $i$.
No two typical columns can be adjacent since $l<1/2$. For almost
every internal row original $ij$ we have $w(i)+w(j)\ge1$ by
disjointness of their cross supports. Because both are at most
$k=.56$, their product is at least $k(1-k)$, by minimizing
$x(1-x)$ on $[1-k,k]$. Apply Mantel to the internal graph with
measure $w(i)\,di$. This is valid for weighted kernels by using
their support and normalizing the measure (zero total is trivial).
It gives, in whole units,
$$
       I\le I_0=\frac{(.503\cdot.0415)^2}{4k(1-k)}
$$
for the internal original mass since $\int_Aw=a\kappa$.

Demote those originals into the very first suffix positions,
keeping the whole subsequent history. The restored graph is
triangle-free throughout this initial interval. The cross
originals receive $h_0 I$ there and retain all their old
subsequent lives. The prefix credit difference left is $I^2/2$.
The old internal originals earned at most $I(1/2-h_0-I)$ in
the old suffix. Hence add at most
$I(1/2-h_0)-I^2/2$ to (1). Use $h_0\ge .497\cdot.503(1-.0415)$
and then $I_0$ by monotonicity of the resulting quadratic on
$[0,I_0]$. The [receipt](certificates/joint8.log) gives the third
line. This demotion can be done on marked laws with a fresh
uniform order on the demoted pairs. Equivalently the suffix of
cross-only originals allows this entire initial block in finite
samples. The second calculation charges no new external labels.

## 2. The four actual prefixes

Use the [R7 Correlated construction](../round-7/FOCUS7_WITNESSES.md),
with $p=.4999$ or $.5001$, $b=p$ or $b=p+.0002$.
Cohorts $X,Y$ on $A$ have masses $x=.0115,\ y=.0229$ and degrees
$d_X=.225,\ d_Y=.280$. Take $z'= .002,\ w=.065,\ q_0=.4405$
and $h_0=.2401$. The ordinary and special column degrees are
$$
 f_+=h_0/b+z'(1-q_0/b),\qquad f_-=f_+-z'(b-q_0)/w .
$$
The [application reader](correlated8.py) checks masses, degree
squares, pivot bit and caps. In every case
$$
 \alpha\ge.4996,\quad .03959<\kappa<.03961,\quad
 1-d_X/b<.551,\quad 1-f_-/a<.043 .
$$
Thus the narrow theorem applies, even for arbitrary proper
rearrangements with these degrees. Bit one in the pivot
chart does not imply improperness of this different split.

### Shared column contact and overlap

For the **broad** bound in (1), in column $j$ let $M_X,M_Y$ be
its actual original neighbor sets in the two cohorts and $Q_X,Q_Y$
the increasing installed sets, including originals. Let $P$ be
the currently installed subset of $X\times Y$ and $\rho=|P|/(xy)$.
Use the same $P$ for every column. With zero on empty denominators put
$$
 Z_{XY}=\int_B\left(
 \frac{|P\cap(M_X\times Q_Y)|}{|Q_Y|}
 +\frac{|P\cap(Q_X\times M_Y)|}{|Q_X|}\right)\,dj .
$$
Then $Z_{XY}\le zW_d$. Each $X$ original at $j$ pays at most
one unit since its numerator fiber lies in $Q_Y$. Positive charge
forces death by the triangle constraint. The other term pays
only on $Y$ originals. Use actual binary histories or conditional
product incidence integrals. No installed set can change on an
idle clock. Thus subtract at least $.000499982\int Z_{XY}\,dv$
from the broad ceiling by (1), integrating in real time against
the fill measure. This uses $z_0(.038-.036)$. The narrow ceiling
does not use this reserve.

For cyclic $N$ bins the row bins $i,j$ see the cyclic index
intervals ending there of respective lengths $Nd_X/b,Nd_Y/b$.
The common original column mass $I_{ij}$ is $b/N$ times their
intersection size. Its minimum, maximum and mean are
$d_X+d_Y-b\ge.0047,\ d_X,\ d_Xd_Y/b$. Indeed intervals can nest
or cover the circle and independent uniform starts give the mean.
The missing intersection has mass $b-d_X-d_Y+I_{ij}$. Taking
the same consecutive $N/10$ bins of both cohorts yields a union
of length $Nd_Y/b+N/10-1<N$, so the common missing rectangle has
row mass $(x+y)/10$ and column mass $.9b-d_Y+b/N>.169$.

Restrict both numerators to originals and enlarge denominators
to the whole cohorts. Then
$$
 Z_{XY}\ge (1/x+1/y)\int_P I_{ij}
 \ge(x+y)\max\{\rho(d_X+d_Y-b),\ d_Xd_Y/b-(1-\rho)d_X\}.
$$
At full contact the exact charge is $xd_X+yd_Y=.0089995$ since
every column has original neighbors in both groups. Full contact
need not precede fills. Raw witness counts give eight claims on
four originals already for two labels per group with full contact.
The [log](certificates/correlated8.log) includes 1296 finite tests.

## 3. Four closed balls with no degree or coloring assumption

Take any triangle-free limit at cut distance $\le 5\cdot10^{-8}$
from one of the four centers, using the rectangle norm. On a common
pullback get norm difference below $\epsilon=10^{-7}$. Use the
center's true cut. Delete rows with relative omissions above $.558$
and columns above $.044$ in the new kernel. Each deleted set against
the opposite side is one rectangle. The integral drop per vertex is
at least $.007b$ or $.001a$, respectively. Total removed mass is
therefore less than $\epsilon(1/.007+1/.001)/.4996<.00025=E_0$.

On renormalizing, each cap increases by a factor at most
$1/(1-E_0/.4996)$ and the smaller side is at least
$(.4996-E_0)/(1-E_0)$. Before renormalizing the remaining
cross product is between $z_1-E_0$ and $1/4$ with
$z_1=.4996\cdot.5004$. Remaining omission mass is between
$.03959z_1-\epsilon-E_0$ and $.03961/4+\epsilon$. Thus the
new relative omission and caps satisfy the extended rectangle.
The induced order on retained labels can only gain when witnesses
outside it are discarded. Each four-set involving a deleted label
earns at most two credits by [R4](../round-4/FOUR_LABEL.md).
With retained mass $c$, the overall bound is therefore
$$
           V_W\le c^4(.043585)+(1-c^4)/12
           \le .043624733430193 < B_* .
$$
Use $c\ge1-E_0$ and monotonicity. All inequalities survive
pullbacks, so no attainment of the infimum defining cut distance
is necessary. There is no edit-continuity assumption on $V_W$.
