# H36 · Late originals force a common bipartition

**Scope.** These are necessary conditions at a global maximum of
asymptotic **designated** lifetime. They also give sufficient tests
for a profitable one-root change. J1 and general exclusion of
nonbipartite prefixes remain open.

## Theorems

Use a binary triangle-free designation on an atomless probability
space, with deterministic suffix, unordered original mass $h$,
suffix clock $[0,S]$, $S=1/2-h$, and births $b=0$ on originals.
Use maximal original death times $D_{xy}$ and put
$d(t)=|\{D\le t\}|,\ \ell(t)=h-d(t)$ in unordered pair units.
Write $H_t$ for the graph of originals with $D>t$ and $J_t$ for
the installed graph. The [marked inputs](../round-6/PROOF_DEPENDENCIES.md)
give such an attaining presentation, allowing vertex extensions.
We use [the window and reconstruction theorems](../round-5/ZERO_DEFECT.md)
for the continuity and strict monotonicity of $d$ at global attainment,
and $d(t)\ge .538t$. We use [root replacement](../round-6/ZERO_DEFECT.md)
and [the benchmark](../../e6-final/BENCHMARK.md)
$C\ge B_*>B_-=.04372729422144104836$.
No density of the death law with respect to event time is assumed.

**A.** At a global maximizer, under each indicated density floor
the entire terminal set of originals of the tabulated unordered
mass has a proper measurable bipartition. Every later live graph
keeps that **same** coloring.

| $h$ at least | terminal mass $\lambda$ |
|---:|---:|
| .234 | .001 |
| .235 | .006 |
| .236 | .012 |
| .237 | .019 |
| .238 | .024 |
| .240 | .032 |
| .24007 | .0328 |
| .245 | .045 |
| .248 | .051 |

In particular the [three Focus charts](../refinement/FOCUS_JOINT.md)
have $h\ge.24007$. Under global attainment A applies with
$\lambda=.0328$ even to nonbipartite candidates. It does not assume
that either a planted cut or the maximum-degree cut is proper.

**B.** At arbitrary density the last .018 of death mass is free
of 5-cycles, the last .0075 is free of 7-cycles and the last
.001 is free of 9-cycles. At $h\le.21$ also the last .0001
is free of 11-cycles. The meaning is zero cycle density on the
corresponding live graph. The [odd-cycle proof](ODD7_CYCLES.md)
gives a stronger simultaneous random-cut assertion for almost every
live edge, a price for early contacts and conditional witness bounds
on the full death measure including its singular part.

**C.** Under A, even if the original graph is nonbipartite,
all the remaining conflicts of the death-rank problem after
fixing early prices admit one bipartite matching dual. See §5
for the exact residual problem and the necessary saturation.

All endpoints include equality. For tabulated terminal mass
$\lambda$ use the cut $\ell(t)=\lambda$, available since
$h\ge 2C$. The latter follows from $C\le h/2$. Smaller terminal
sets use the same partition of A. In the cycle tests one can
test the fixed cut for the stated mass.

## 1. One common clock and the response of a new root

Fix a cut $\tau$ with $\ell(\tau)=\lambda$. For almost every label
$x$, its own neighborhood $N_x$ is independent, and its contacts
and protected deadlines are $b_{xw}$ and $D_{xv}$, $v\in N_x$.
Write $U_x=\{w:b_{xw}\le\tau\}$, $m_x=|U_x|$ and let
$P_x(s)=|\{v\in N_x:D_{xv}>s\}|$. Suppress $x$ when fixed.
At a maximum the one-root value is
$$
 J_x=\int_0^S P_x(s)\,ds+\int\ell(b_{xw})\,dw=4C .            \tag{1}
$$
The second term includes the original credit $h|N_x|$.
Use $X(s)=|\{w\in U_x:b_{xw}\le s\}|$. Let $c(q)$ be
the increasing contact quantile on $U_x$ with mass rank
$0<q<m$. This includes a zero block and can have positive
ties. Then
$$
 J_x\le hm+\lambda(1-m)+\int_0^S P(s)\,ds-\int_0^m d(c(q))\,dq .
                                                                  \tag{2}
$$
One uses the actual common clock. In particular $X$ freezes
after $\tau$.

All inequalities giving upper bounds for $J_x$ can also be used
on a single chronology before imposing (1), with their indicated
clock hypotheses. For example if a positive measure of actual
roots has a strict upper below $4q$ at attained score $q$,
replace some of these labels with copies of a better typical
root. In detail the actual marginal has mean $4q$. Reweight by
$1+\epsilon g$ for a bounded centered $g$ reducing weight on a
positive-measure low-marginal set and increasing weight on its
complement. On the four-label comparison integral the first
derivative is $\int gJ>0$. Triangle-freeness and the protected
comparisons are preserved by absolute continuity, so this is a
strict feasible improvement for small $\epsilon$. This argument
uses the [reweighting theorem](../round-6/VARIATION.md) and
requires no independent contact schedules at different roots.

## 2. The capacity of a truncated contact set

Fix any test partition $A,B$ of the original space, with no
restriction on internal originals. Put
$$
 z=\max(|U_x\cap A|,|U_x\cap B|),\qquad
 D_x=\int_{(U_x\cap A)\times(U_x\cap B)}(1-W).
$$
This is the original crossing omission **inside** the contact
set. Define
$$
 M=\min(m,z+D_x/z)
$$
and use zero when $z=0$. At every time,
$$
                 P(s)\le M-(X(s)-M)_+.                       \tag{3}
$$

Indeed consider the two masses $q_1,q_2$ of the counted contacts
at time $s$ and the two masses $p_1,p_2$ of the live spokes.
These spokes are among the counted contacts because they are
original. Every crossing incidence from a live spoke to a counted
contact must be missing originally. Otherwise a triangle would
already witness that spoke. Thus
$$
 D_x\ge p_1 q_2+p_2 q_1-p_1p_2,\qquad
 (X-P)^2/4\ge(q_1-p_1)(q_2-p_2)\ge q_1q_2-D_x.
$$
The common rectangle is counted once. Also $q_i\le z$ implies
$q_1q_2\ge z(X-z)$. If $X\le M$ use $P\le X$. For $X>M$
we have $M=z+D_x/z$, and
$X-P\ge 2\sqrt{z(X-M)}\ge2(X-M)$ since $X\le2z$.
This proves (3), including at jumps. Null witness triples can be
removed by Fubini before testing the inequalities in time.

There is a second interpretation. One can use as $M$ the largest
fractional independent mass of $W[U_x]$ in whole units. This is
the supremum of $\int_{U_x}w$ under $0\le w\le1$ and
$w_i+w_j\le1$ on almost every original in $U_x$. Put weight one
on the live spokes, half on the remaining counted contacts and
zero elsewhere. Thus $P+X\le2M$, which proves (3) with this
alternative $M$. The cubic improvement below uses the **first**
definition.

## 3. A strict contact debit

At any time $s$, put $u=S-s$ for the uninstalled pair mass.
Then
$$
 \ell(s)\le u,\qquad
 u-\ell(s)\ge\psi(u):=u-\tfrac14+
       ((\tfrac14-u)/2)^{2/3}\quad(0\le u\le1/4).              \tag{4}
$$
For a proof let $y$ be installed degree, $g$ live degree, and
$Y=\operatorname{ess\,sup} y$. At live endpoints the installed
degrees sum to at most one, so $\int g(2y-1)\le0$.
For $0<y\le Y$,
$$
 1-y-g+2g(2y-1)\ge(1/y-1)(y-g)\ge (1/Y-1)(y-g),
$$
since the difference in the first inequality is
$g(2y-1)^2/y$. The final inequality with $Y$ also holds at
$y=0$. Integration gives
$u-\ell\ge (1/Y-1)(1/2-u-\ell)\ge0$. The empty graph is direct.
An installed neighborhood is independent in the live graph.
Hence $Y\le 1/2+\sqrt{1/4-\ell}$ by the independent-set form
of Mantel. Indeed for an independent set of mass $p>1/2$ each
internal edge in the complement requires at least $p$ total
omission toward that set. A missing crossing incidence is used
with multiplicity at most $1-p$, so total edge mass is at most
$p(1-p)$. Apply this to typical neighborhoods and pass to the
essential supremum. Substituting the cap on $Y$ and putting
$z'=\sqrt{1/4-\ell}$ gives $2(z')^3\ge1/4-u$, proving (4).

We now claim
$$
 \boxed{\quad J_x\le M/2+\lambda(1-m)
               - .023 M^3\,1_{\{M\le .4\}} .\quad}            \tag{5}
$$
For the fractional independent variant omit the cubic.
By (3),
$\int (M-P)\,ds\ge\int_M^m(S-c(q))\,dq$.
Since $S-c+d(c)\ge h$ by (4), (2) implies (5) without the cubic.
In particular $M$ must be positive at a maximum for the cuts of A.

To prove the cubic assume $0<M\le.4$. Every pair of current live
spokes must be uninstalled. Thus $P\le\sqrt{2(S-s)}$.
For $0<q<M$, write $v=(M-q)^2/2$. The set of times with
$M-P(s)\ge q$ has length at least $v$. If $M+q<m$ it
also includes the interval from $c=c(M+q)$ to the end up to
null times, by (3). Hence its length is at least
$\max(v,u)$ with $u=S-c$. Layer cake can price the first
$m-M\le M$ levels against the corresponding excess contacts.
After the linear bound (5) without its cubic, the extra debit
at such a level is at least
$$
              \max(v,u)+d(c)-h=\max(v,u)-\ell(c).            \tag{6}
$$
At all other levels the extra debit is at least $v$. The
omitted term $\int_0^M d(c(q))\,dq$ is nonnegative.

When $M<m$, the installed mass $X(c)$ is at least $M+q$.
Among those contacts original crossing mass is at least
$z(X(c)-z)-D_x\ge zq\ge Mq/2$. Every such original has died
by $c$, using the root as a witness. For almost every root
this is valid on almost every old original by the **old**
triple inequalities, including when the contact clock has an
atom. Put $R=Mq/2$. Then $\ell(c)\le h-R\le1/4-R$.

For $u\le v$ equation (4) gives (6) at least $\psi(v)$,
since $1/4-((1/4-u)/2)^{2/3}$ increases with $u$. For $u\ge v$
it gives at least
$$
                 \min\{\psi(v),R-2R^{3/2}\}.
$$
Indeed on $[v,1/4]$ also use $u-1/4+R$.
This line meets the concave $\psi$ at $1/4-2R^{3/2}$.
Above that point use the increasing line, below it the minimum
of the concave function at the endpoints. If $u>1/4$ the
line alone suffices.

Here $R,v\le.08$. On that interval $\psi(v)\ge v/4$ by
concavity and the two endpoints, and $R-2R^{3/2}\ge2R/5$.
Consequently the extra debit is at least
$$
 M^3\int_0^1\min\{(1-w)^2/8,w/5\}\,dw\ \ge\ .023M^3 .
$$
Use $w/5$ through $.3$ and $6(1-w)^2/49$ thereafter as lower
bounds. This proves (5). Neither the live-spoke deadline nor
the contact cost in (6) is paid a second time.

## 4. A single coloring of the terminal graph

For the density row with terminal mass $\lambda$, take a positive
$m_0\in(.25,.4)$ such that
$$
 \lambda+(1/2-\lambda)m_0-.023m_0^3 < 4 B_- .
$$
The checker rounds the fixed-point iterations down to give
explicit choices. Since $m\ge M$ and the polynomial increases
up to .4, (1) and (5) require $M>m_0$ at almost every root,
for **any fixed** partition used in §2.

Choose the partition by a neighborhood of a typical vertex
whose original degree $p$ is sufficiently close to the essential
supremum $p_*$. The neighborhood is independent. Write $D$ for
the full crossing omission of this partition. The mass $I$ of
internal originals in its complement satisfies
$p(1-p)-D+2I\le (1-p)p_*$. Thus, with $b=\max(p,1-p)$,
$$
                 D\le 2b(1-b)-2h+(1-p)(p_*-p).              \tag{7}
$$
There is no assumption of an attained maximum degree.

Give each root the color of the side containing more of $U_x$,
resolving ties by a common convention. At almost every live
original $xy$ of $H_\tau$ the two sets $U_x,U_y$ are disjoint.
If the colors coincide, put $z_1=z_x,z_2=z_y$. Then
$$
 z_1+z_2\le b,\qquad z_i\ge m_0/2,\qquad
 D\ge D_x+D_y\ge\sum_i z_i(m_0-z_i)_+ .                     \tag{8}
$$
This is a joint charge. The two omitted rectangles are disjoint,
and the last inequalities use $M_i\le z_i+D_i/z_i$.
Replacing $z_i>m_0$ by $m_0$ preserves the lower estimate on
$D$. For $m_0\le b\le2m_0$ the minimum on
$[m_0/2,m_0]^2$ with sum at most $b$ has sum $b$, and an
endpoint value in one coordinate by concavity. Thus
$$
 D\ge
 \begin{cases}
 m_0^2/4+(b-m_0/2)(3m_0/2-b),& b\le3m_0/2,\\
 (b-m_0)(2m_0-b),&b\ge3m_0/2 .
 \end{cases}                                                \tag{9}
$$
The lower branch for large $b$ stays valid when $b>2m_0$
by nonpositivity. The first expression exceeds the second by
$m_0(3m_0/2-b)$ on its range.

Subtract (9) from $2b(1-b)$. If $m_0\le1/3$, the second
expression alone gives an upper by maximizing a concave
quadratic at $1-3m_0/2$. Otherwise the first branch gives an
increasing difference through $3m_0/2$ and the second a
decreasing difference thereafter. Indeed the derivative of the
first difference is $2-2b-2m_0>0$ before this junction since
$m_0<.4$. The resulting upper bounds are
$$
 q_0=\begin{cases}
 1-3m_0+17m_0^2/4,&m_0\le1/3,\\
 3m_0-19m_0^2/4,&m_0>1/3 .
 \end{cases}
$$
The [rational checks](odd7.py) give $2h>q_0$ already at each
tabulated floor. Choose $p$ so $p_*-p<2h-q_0$ before applying
the root bounds. This contradicts (7), proving A. In particular
all original edges monochromatic for this resulting cut must
die by the indicated time. Nothing shows the resulting cut is
a proper split of **earlier** originals.

## 5. A bipartite residual dual even on nonbipartite inputs

Use an actual globally attaining deterministic order and its
original death ranks $r_g=d(D_g)$, uniform in unordered mass.
For a row of A put $r_0=h-\lambda$. Color the entire vertex
space by §4. This coloring is proper on $\{r_g>r_0\}$.
Use the [fixed-rank price problem](../round-6/DEATH_RANK_DUAL.md).
An original of rank $r_{ij}$ requires
$r_{ij}\le\max(p_{ik},p_{jk})$ for almost every third label,
with original prices zero. Take the usual endpoint caps $t_e$
and common-neighbor floors $a_e$ on suffix events.

Choose preliminary prices $0\le p_e^0\le\min(t_e,r_0)$ meeting
all constraints of rank at most $r_0$. Set $l_e=\max(p_e^0,a_e)$.
Keep all prices at least $l$. Then the exact minimum total price
under this restriction, with infimum allowed, is
$$
                     \int l_e\,de+\mathcal M(l),             \tag{10}
$$
where $\mathcal M$ is a **bipartite** matching supremum.
Use slots $l_e<u<t_e$ and the original triple incidence measure
times both slot coordinates, restricted to conflicts on originals
of rank $r_g>r_0$. Two slots conflict when their events are
the other two pairs of a triple with sole original $g$, and both
slot values are below $r_g$. Give each slot the sum modulo two
of its event endpoints' colors. Exactly one endpoint changes
along a conflict, between opposite colors. This works even
for low slots with a high opposing deadline. The matching uses
densities against this incidence measure with both marginal
densities at most one relative to slot volume.

In fact the early constraints are preserved by monotonicity.
The ordinary floor handles triangles containing two originals.
The remaining constraints give the cover cost by moving each
covered fiber to its bottom, exactly as in the proof of
[§2 and §4](../round-6/DEATH_RANK_DUAL.md).
Bipartite measurable matching duality applies because the conflict
marginals are absolutely continuous by Fubini. Taking the infimum
of (10) over preliminary prices gives the unrestricted fixed-rank
cost. One direction follows from feasible completion, the other
by clipping any feasible capped final prices at $r_0$. In
particular for $p_e^0=\min(r_0,d(b_e))$ the actual capped prices
$d(b_e)$ attain (10), since they already minimize total price.
Thus almost all their paid slots above $l$ must be saturated
in the following precise sense. In any sequence of matchings
approaching $\mathcal M$, the uncovered capacity on those paid
slots and the mass matched between two paid slots both tend to
zero. Their sum equals the paid cover mass minus matched mass,
by counting incident matched weight once or twice. This does
not require attainment of a matching.

The late dual leaves earlier conflicts and the entire choice
of original ranking to be optimized. One cannot add an independently
calculated early-dual upper to a late improvement at new,
incompatible preliminary prices.

## 6. Limits and a counterexample to changing the quantifier

The arguments are on a single deterministic limiting history.
All rooted inequalities are obtained by disintegration of the same
triple constraints. The measurable orientation uses integrals over
one fixed pair of sets. No new independent neighborhoods are chosen
at individual times. For an asymptotically globally maximizing
finite sequence the [marked reduction](../round-6/PROOF_DEPENDENCIES.md)
gives an attaining presentation, to which the restrictions apply.
The claim concerns that presentation. It makes no assertion about
every decoration of the limit or an exact finite minimum degree.
The cut can be tested on finite samples of the presentation by
keeping the colors and all labels. Null forbidden triples are
absent almost surely. Strict successes concentrate by the
disjoint-label argument. In particular the time integrals and
deadline ranks do not discard singular continuous death mass.

The global assumption cannot be dropped. Take a connected
triangle-free blow-up with biclique sides of mass .49 each and a
pentagon of five classes of mass .004 each. Add all edges from
pentagon class zero to the first biclique side. Its density is
$.24214$. Install all pairs within the two biclique sides first.
Every original incident with a biclique label dies by the end
of the block, while the entire pentagon survives. Its mass is
$.00008$. Thus even at high density the terminal live graph can
contain a pentagon in a legal history.

Use increasing maximum of two private vertex ranks in this block
and the same rule with fresh ranks on the remaining events.
On a biclique original the first death uses the earlier endpoint's
installation in the block. On a bridge original it uses the
activation on the first biclique side. A surviving cycle original
has no old witness and dies at the first of its endpoint activations
in the final block, using labels within the activating class.
All three assertions hold at almost every label by positive mass
of smaller private ranks within each class. Thus the aggregate
death clock is atomless and strictly increasing, including across
the block boundary. On the same prefix one can instead fill
within the five pentagon classes first, killing the entire cycle
and all bridges while preserving every biclique original.
The [finite mask controls](odd7.py) check these block cuts
independently of the continuous proof.

Neither A nor B rules out a maximizer in which odd cycles are
broken early. The next obstruction would be to prevent the
monochromatic original edges of §4 from all receiving early
deadlines while the protected terminal prices still saturate (10).
This requires a comparison coupling the early deadlines to the
common later completion, beyond the late coloring alone.
