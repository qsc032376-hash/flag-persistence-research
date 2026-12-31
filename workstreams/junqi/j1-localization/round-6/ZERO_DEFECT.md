# H31. Independent root policies and the terminal original edge

**Status.** The unrestricted zero-defect implication is open. The
new tests here are necessary for global attainment. They use the
actual disjoint-comparison objective and one common history.

## 1. Conventions and a root replacement

Assume a globally maximizing binary triangle-free prefix. Use an
attaining deterministic order on a standard atomless extension by
[the support and sampling theorems](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md).
As in [Round V](../round-5/ZERO_DEFECT.md) the clock measures
unordered suffix mass. Its interval is $[0,S]$, where $h$ is original
unordered mass and $S=1/2-h$. Write $b_{xy}=0$ on originals and
$b_{xy}$ for the suffix rank otherwise. On originals set
$D_{xy}=\operatorname{ess\,inf}_z\max(b_{xz},b_{yz})$.
Let $\ell(t)$ be live mass and $d(t)=h-\ell(t)$. We use the proved
continuity and strict decrease of $\ell$ at global attainment.
All degrees are whole-space masses. Denote original neighbors by
$N_x$, degree by $f_x$, the last incident death by $T_x$, and the
two incident time measures by $\mu_x,\nu_x$ as in
[the three-set tests](VARIATION.md). The latter reference fixes
the definitions of $R_{xy},A_x,H_x,\Pi_{xy}$.

One can offer a new root a measurable independent neighborhood $A$,
a schedule $c(w)$ for all other contacts, and claimed death times
$g(v)$ for $v\in A$. Put $c=0$ on $A$. Require
$$
 \begin{aligned}
 D_{vw}&\le\max(c(v),c(w))&&\text{on old originals},\\
 g(v)&\le\max(c(w),b_{vw})&& v\in A
 \end{aligned}                                               \tag{1}
$$
almost everywhere, with all times in $[0,S]$. Every such policy
satisfies
$$
 J=h|A|+\int_A g(v)\,dv+\int_{A^c}\ell(c(w))\,dw\le4C.          \tag{2}
$$
Indeed adjoin a mass $\epsilon$ of copies of this policy, with
copy-copy edges last and none designated. Old original comparisons
remain valid by (1). Exactly one new label gives the three terms in
(2) multiplied by $\epsilon$, with original-original comparisons
counted once. Disjoint old event ranks and old deaths have no atoms,
so tied contact times of the new policy do not lose these credits.
The construction gives $(1+\epsilon)^4 C\ge C+\epsilon J$.
Sampling the extended vertex law and sorting by block priorities
justifies this comparison without any assumption that the copy
distribution is absolutely continuous relative to the old one.
Null triples in (1) stay null on the sampled old coordinates. With
several copies of the policy, a triangle using two copies needs
their mutual edge, installed at the end. Independent private ranks
can resolve ties inside contact blocks. All lower credits are on
four distinct sampled labels. Passing to the limit at zero proves (2).
For almost every actual root $x$, Fubini gives (1) with its own
data and vertex stationarity gives equality in (2).

## 2. A simultaneous delay constraint

Choose such an actual root $x$, write $A=N_x$, and use $g(v)=D_{xv}$.
An intrinsic upper deadline is
$$
 F_x(v)=\operatorname{ess\,inf}_{w\in A} b_{vw}.
$$
This bound comes from contacts already present at the end of the
prefix. Use $S$ on an empty fiber. For **any** measurable choice
$g\le p\le F_x$ of new deadlines on $A$, put
$$
 r(w)=\operatorname{ess\,sup}_{v\in A:\ b_{vw}<p(v)}p(v),
 \qquad w\notin A
$$
with zero on an empty fiber. Then
$$
 \int_A[p(v)-g(v)]\,dv\le
 \int_{A^c}\!\left[\ell(b_{xw})-\ell(\max(b_{xw},r(w)))\right]dw . \tag{3}
$$
Indeed delay each contact to the maximum on the right. This
preserves old original protection in (1) by monotonicity. It
ensures the new deadlines because any old pair strictly earlier
than a proposed deadline must be accompanied by a sufficiently
late contact. Use Fubini on the strict inequalities in the
essential bounds. The functions are measurable by integrating
rational superlevel tests. Now subtract the original root's equality
in (2). Each contact pays only for its latest requirement, even if
arbitrarily many spokes seek the same delay. At a strict violation
the new policy improves at first order.

For a common time $t$, use $p(v)=\max(g(v),\min(t,F_x(v)))$.
Even delaying all suffix contacts before $t$ to $t$ suffices.
Integrating over the roots, set
$d_F(t)=\tfrac12\int W_{xv}1_{\{F_x(v)\le t\}}\,dx\,dv$.
The result is
$$
 2\int_0^t d(s)\,ds\le t d(t)+\int_0^t d_F(s)\,ds .          \tag{4}
$$
Indeed the left side of (3) summed over roots is
$2\int_0^t(d-d_F)$ by layer cake. The delay cost is at most
$2\int_0^t[\ell(s)-\ell(t)]\,ds$. The factor two is the same on
both sides. This is a comparison of root variations, with no claim
that one can simultaneously delay both endpoints of every pair.

## 3. Hall inequalities inside tied blocks

Fix almost any root $x$. Let $\tau$ be any common atom of
$\mu_x$ and $\nu_x$. Its time is positive since the unconditional suffix
birth measure has no atom at zero. Let $Y$ be the original neighbors dying
there, $Z$ the suffix contacts made there. Write $a=|Y|>0$ and
$c=|Z|>0$. For a measurable $B\subseteq Z$ define
$$
 N(B)=\{v\in Y:\ |\{w\in B:b_{vw}<\tau\}|>0\}.
$$
Then
$$
                       c|N(B)|\ \ge\ a|B|.                    \tag{5}
$$
In particular every finite partition of $Y$ and $Z$ admits a
fractional matching of their normalized masses, using only cells
of positive old incidence before $\tau$. For a union of contact
cells the total weight of its neighboring cells dominates the
normalized measure of $N(B)$, so this follows from the finite
max-flow min-cut criterion. There is no assertion of exact transport
on an arbitrary nonclosed measurable relation. The proportional
expansion test itself is measurable and has the indicated simultaneous
quantifier over all $B$ at each typical root.

### Why a quadratic variation is needed

A reordering inside one time atom leaves (2) unchanged. We compare
the *two-copy* coefficient with the diagonal price. Take a bounded
nonnegative density $u$ of integral one. Replace the old vertex
measure by $(1-\epsilon u)\,dx$ and add mass $\epsilon$ of exact
copies of $x$. Choose $\epsilon$ small enough for nonnegativity.
Keep all old labels and the actual root data. Copy-copy pairs are
suffix events at $T_x$, after all tied contacts there. Against an
old original they earn $\ell(T_x)$ in the zero-order old measure.
These edges cannot shorten a claimed spoke before its deadline.
At each common contact time order the copies by an independent
private rank, serving all contacts of a copy at that time together.
At the distinguished time $\tau$ instead serve the $B$ contacts of
all copies first, in copy order, and then the complementary contacts
of all copies, also in copy order. Break any remaining block ties
with fresh continuous labels. The old order, the incident times
of every copy and the actual old relation between all neighbors
are held fixed.

At ordinary times the protected two-copy comparisons give the
coefficient $H_x/2$ before this last change. The mixed original
prefix contributes $f_x^2/2$, the copy-copy events give
$\ell(T_x)/2$, and a spoke charged against a different copy's
contact contributes $A_x$. Strict comparisons survive by (1).
For equal times, the later of two copies in private order has
not yet started its tied contacts when the earlier one is served.
No old witness using an earlier contact of the later copy can arise
at exactly that fixed atom via an old suffix birth on positive
old pair mass, because the old suffix clock has no atoms.
There are only countably many tied times for the fixed root.
This gives at least the half-tie credit. Death concentrated at an
essential infimum with no actual earlier witness causes no problem
for this lower bound.

In the modified block put $a_B=|N(B)|$ and $c_B=|B|$. The tied
contribution in the cross role is now at least
$$
 a_B c_B/2+(a-a_B)c_B+(a-a_B)(c-c_B)/2 .
$$
For $Y\setminus N(B)$ there is no positive-measure old witness through
the first subblock. Equality of the old pair birth with $\tau$
has measure zero by the same clock argument. These spokes
survive all its events and at least the old half on the second
subblock. For $N(B)$ keep only half against the first subblock.
Thus the gain over $ac/2$ is at least $\Delta/2$ with
$\Delta=ac_B-ca_B$. No claim is made on comparisons with three
or four copies.

The all-old score polynomial has constant $C$, linear coefficient
$-4C$ and quadratic coefficient $\Pi[u,u]/2$. One-copy successes
give linear coefficient $4C$ and quadratic coefficient
$-\Pi[x,u]$ by expanding the three other label densities on the
old comparison kernel. For a fixed typical $x$ the old disjoint
comparisons needed there are still protected. In particular a
comparison at an old event meets a tied spoke deadline only on a
null set, and an old original with death equal to a fixed new contact
time has zero mass. For two copies replacing the remaining old
densities by one changes the coefficient by $O_u(\epsilon)$,
which vanishes in the second-order limit. These estimates are lower
bounds with the indicated coefficients. The total mass after
replacement is still one. Global maximality therefore implies
$$
             \Delta\le 2\Pi[x,u]-\Pi[u,u]-H_x.               \tag{6}
$$

### Vanishing of the replacement cost

Take increasing finite generating partitions as in the
[diagonal theorem](../round-5/PAIR_BOUND.md). For each $x$ let
$u_n$ be the uniform probability density on its cell. First take
the small-mass limit in (6) for that fixed cell. The right side
is nonnegative, either by using $B=\varnothing$ or by averaging
the positive semidefinite kernel on a point and its cell.
Its integral in $x$ equals the mean cell-square value of $\Pi$
minus $\int H_x\,dx$. By the exact diagonal limit and dominated
convergence this tends to zero. Hence on a common subsequence
the right side converges to zero almost everywhere. The cost
depends on the root and the cell alone. All policies above can be
tested at each fixed typical root, without taking any union of
null exceptions over the choices of $B$. This proves (5).
The order of limits matters since the cell density can diverge.

In particular, a positive proportion of tied contacts cannot have
all their old blockers concentrated on a smaller proportion of the
dying spokes. At a tie where every contact sees every dying spoke
the obstruction disappears. The argument tests neither a sum of
independent one-root improvements nor an independent choice of
witness sets at successive times.

## 4. A nonlinear constraint from the two endpoints of a late original

The following test applies simultaneously to almost every original
of a global maximizer. It couples the two root payoffs using the
**same order** on two disjoint independent sets. Separate maximization
or a linear combination alone loses the curved part of the constraint.

Fix such an original $xy$ with neighborhoods $A=N_x,B=N_y$ of
masses $0<a\le b$. Both sets are independent, with null intersection.
Put $e=1-a-b$, $\lambda=\ell(D_{xy})$ and
$$
 U=(1-a^2-b^2)/2,\qquad
 M_x=aU+a^3/6=a(1-b^2)/2-a^3/3,\qquad
 M_y=b(1-a^2)/2-b^3/3.
$$
Then there must be some $p\in[0,e]$ for which the numbers
$$
 \begin{aligned}
 X &= \frac{4C-M_x-hp-(1-a-p)\lambda}{ab^2/2},\\
 Y &= \frac{4C-M_y-h(e-p)-(1-b-e+p)\lambda}{ba^2/2}
 \end{aligned}                                                  \tag{7}
$$
satisfy
$$
 X\le1,\qquad Y+\varphi(X_+)\le1,\qquad
 \varphi(v)=\min(\sqrt v,2v-v^2)\quad(0\le v\le1).            \tag{8}
$$
No maximum-degree pivot occurs in (7). The quantities $a,b$ are
the **degrees of the two endpoints of this particular edge**.

**Proof.** By the triangle constraint, until $D_{xy}$ the two
endpoints cannot have a common installed neighbor, modulo null sets.
Thus all additional contacts strictly before this time belong to
the complement of $A\cup B$ and the two contact subsets are disjoint.
Use $p$ for the mass of the first subset, and upper bound the other
by $e-p$. Their event rates are at most $h$, and all remaining
suffix contacts have rate at most $\lambda$. The $h$ term on
original contacts has total $ah$ or $bh$.

Let $u(t),v(t)$ be the square roots of the fractions of all pairs
within $A,B$ installed by time $t$, using the actual order after
the prefix. These are continuous nondecreasing paths from zero to
one. Let $P(t),Q(t)$ be the original spokes at $x,y$ still live,
in mass units. Every within-$A$ pair touches two neighbors of $x$
and kills both corresponding spokes unless already dead. More
precisely, by Fubini the current pairs within $A$ are supported on
the square of the dead-spoke labels there, hence
$$
           P(t)\le a(1-u(t)),\qquad Q(t)\le b(1-v(t)).
$$
These statements hold for the actual endpoints, even if conditional
spoke deaths have atoms. Use rational cuts and monotonicity or directly
integrate in time. There are $a^2u\,du$ and $b^2v\,dv$ units of these
two kinds of events. At the other $S-(a^2+b^2)/2$ suffix mass keep
the full upper $a,b$. Therefore the original-spoke parts of the two
root payoffs, including the prefix terms $ah,bh$, are bounded by
$$
 M_x+(ab^2/2)\,r,\qquad M_y+(ba^2/2)\,s,
 \qquad r=\int v^2\,du,\quad s=\int u^2\,dv.
$$
For example $\int (1-u)\,d(v^2)=\int v^2\,du$ by integration by
parts. The own-side integral is $a^3\int_0^1 u(1-u)\,du=a^3/6$.
The two stationarity equations (2) now give $X\le r,\ Y\le s$.
This compares two separately valid root equations. It does not
subtract any common original loss twice.

### Exact boundary of the two-clock moment comparison

All continuous nondecreasing paths as above satisfy
$$
                   s\le1-\min(\sqrt r,2r-r^2).             \tag{9}
$$
Every value of $r$ admits equality. For the proof, describe $v$
as a nondecreasing function of $u$ off the countably many vertical
segments. Integration against $du$ is unaffected by the choice at
jumps, since the paths are continuous in the original parameter.
Then $r=\int_0^1 v(u)^2\,du$ and
$1-s=\int_0^1 2u v(u)\,du$. Replacing on a null set, $v^2$ is
the distribution function of a probability on $[0,1]$ with mean
$m=1-r$. Jumps at zero and one are permitted.

For completeness every such probability is a mixture of laws of
at most two points with this same mean. Keep its atom at $m$.
On either side write $\alpha,\beta$ for the restrictions, and
$L=\int(m-x)\,d\alpha=\int(y-m)\,d\beta$. If $L>0$ use mixing
measure $(y-x)d\alpha(x)d\beta(y)/L$ and on each pair put masses
$(y-m)/(y-x),(m-x)/(y-x)$. Integrating the two components gives
the two restrictions. At $L=0$ the law is already a point mass.
Since the square root is concave, the minimum of $1-s$ is bounded
below by the minimum for two-point laws.

Take atoms at $x=m-(1-p)w,\ y=m+pw$ with first mass $p$,
and write $k=\sqrt p$. Then $s=kx^2+(1-k)y^2$, convex in width $w$.
Its maximum for fixed $p$ occurs at zero width, $x=0$ or $y=1$.
Zero width gives $1-s=2r-r^2$. At $x=0$ we have $0\le k\le\sqrt r$
and $s=m^2/[(1-k)(1+k)^2]$. The denominator $1+k-k^2-k^3$ is
concave and its minimum is at an endpoint. At $y=1$ we have
$\sqrt r\le k\le1$ and $1-s=2r/k-r^2/k^3$. The derivative has the
sign of $3r-2k^2$ for $r>0$, so again the minimum is at an endpoint.
Together these give (9). The cases $r=0,1$ follow directly from
$v^2$ and one-point laws include any zero weight. A path with
$v=\sqrt r$ throughout the horizontal sweep, or with $v$ jumping
from zero to one at $u=1-r$, realizes the two boundary values.
This proves sharpness for the moment problem only. Since $\varphi$
is nondecreasing, (9) proves (8).

## 5. Uniform terminal exclusions and mass requirements

For each row of the following table, a globally maximizing
presentation has **no positive mass** of originals simultaneously
satisfying
$$
             a/(a+b)\ge r_0,\qquad e\le e_0,\qquad
             \ell(D_{xy})\le L_0 .                           \tag{10}
$$
In particular more than a null-set exclusion is obtained. The
last $L_0$ of original death mass must lie outside that row's
degree sector, since the death distribution is continuous and
$\ell$ is strictly decreasing. For $h\ge L_0$ this mass is exactly
$L_0$ when including the whole late interval. Every $h$ at global
attainment is above $.01$ by $C\le h/2$ and $C\ge B_*$. The rows
overlap and their mass requirements cannot simply be added.

| $r_0$ | $e_0$ | $L_0$ |
|---:|---:|---:|
|.437|.00025|.00009|
|.440|.002|.00019|
|.450|.009|.00015|
|.460|.015|.00040|
|.470|.020|.00090|
|.480|.028|.00050|
|.490|.035|.00030|
|.495|.038|.00030|
|.500|.040|.00050|
|.450|0|.00300|
|.460|0|.00500|
|.470|.010|.00380|
|.480|.020|.00270|
|.490|.030|.00160|
|.500|0|.01000|

These are exclusions for global attainment from terminal data,
not upper bounds for all orders. For example if **all** originals
of a prefix have smaller degree divided by degree sum at least
$.47$ and degree sum at least $.98$, the entire prefix is excluded
from global attainment. The same holds when the exceptions have
unordered mass strictly below $.0009$. No hypothesis of that form
is inferred merely from the mean density.

**Certificate.** Use [the rational lower bound](../../e6-final/BENCHMARK.md)
$B_-=.04372729422144104836<C$,
$h\le1/4$, $\lambda\le L_0$ in (7), which can only decrease the
two required numbers. Parameterize $p=we$ for $0\le w\le1$.
Extend $\varphi$ constantly as one above one. It is increasing
weakly and concave on the nonnegative half-line, since both
branches are concave on $[0,1]$ and the slope cannot increase at
one. On cells giving nonnegative lower bounds on $X,Y$ at both
endpoints $w=0,1$, it suffices to contradict (8) at these endpoints.
Indeed the lowered $X,Y$ are affine in $w$, so the sum of $Y$ and
the extended $\varphi(X)$ is concave. This check does not substitute
one value of $w$ on the whole interval.

The [exact verifier](variation6_terminal.py) starts from the whole
closed rectangle $[r_0,.5]\times[0,e_0]$ in smaller relative degree
and $e$. On $[l,r]\times[s,t]$ use
$$
 l(1-t)\le a\le r(1-s),\qquad
 (1-r)(1-t)\le b\le(1-l)(1-s).
$$
Both upper endpoints are at most $.563$. The formula for $M_x$
increases with $a$ and decreases with $b$, since
$1/2-3(.563)^2/2>0$. Transpose for $M_y$. Subtract the largest
allowed $p/4$ and $(1-a-p)L_0$ separately, and likewise at $y$.
Divide only nonnegative numerators by upper denominators. The
square root in $\varphi$ is rounded down by integer square root at
scale $10^{15}$. A failed test bisects the longer interval, retaining
the common face in both children. A depth failure raises an error.
The smallest certified leaf surplus in (8) over all 15 rows is at
least $1218873782/10^{15}$. It is a surplus in a necessary inequality,
not a score gap. Degenerate rows and both contact endpoints are
included. The [receipt](certificates/variation6_terminal.log) also
checks the tie improvement on four copies and (9) on 982 staircase
paths. The proof of (9) covers arbitrary continuous monotone paths,
independently of those finite controls.

## 6. A quantitative payment for each early residual contact

The two-clock test can be strengthened when
$a,b\ge.4$ and $e\le.05$. In its relaxed form with the substitutions
$C\mapsto B_-$, $h\mapsto1/4$, $\lambda\mapsto L_0$,
replace the two coefficients of $p,e-p$ in the root credits by
$$
                1/4-.15a^2,\qquad 1/4-.15b^2               \tag{11}
$$
respectively, assuming $L_0\le.01$. The following additional
exclusions have the **same** interpretation as (10). They extend
the range of uncovered mass at the expense of the certified late
interval in some rows.

| $r_0$ | $e_0$ | $L_0$ |
|---:|---:|---:|
|.437|.00050|.00002|
|.440|.00300|.00004|
|.450|.01100|.00015|
|.460|.01950|.00012|
|.470|.02800|.00008|
|.480|.03600|.00008|
|.490|.04300|.00018|
|.495|.04700|.00012|
|.500|.05000|.00015|

Here is the shared accounting proof. Fix the actual early contacts
$E_x\subseteq(A\cup B)^c$ of $x$ strictly before $D_{xy}$.
Those of $y$ are disjoint. Write $P(t)=\mu_x((t,S])$,
$P^-(t)=\mu_x([t,S])$. We keep three disjoint sources of slack
in the first root equation.

* The event rate at the contact with $w\in E_x$ at time
  $\tau=b_{xw}$ is $\ell(\tau)$ in place of $h$. By the
  [every-cut reconstruction](../round-5/ZERO_DEFECT.md)
  the saving is $d(\tau)\ge.538\tau$.
* On suffix events in $A\times E_x$ the bound in §4 used the
  full spoke rate $a$. The total saving there is at least
  $\int_{E_x}P(b_{xw})^2/2\,dw$.
* On the $A$ internal clock retain the single nonnegative slack
  $G=\int[a-\sqrt{2z_A(t)}-P(t)]\,dz_A(t)$,
  where $z_A=a^2u^2/2$ is the installed unordered pair mass
  inside $A$. The two-clock comparison does not spend this slack
  elsewhere.

For the second claim let $J(t)$ be the cumulative suffix events in
$A\times E_x$, of total mass $n=J(S)$. This clock is continuous
because it is dominated by the full suffix clock. In particular
original pairs in the rectangle are excluded from $n$. If $v\in A$
has $D_{xv}\ge t$ and $w\in E_x$ has $b_{xw}<t$, then $b_{vw}\ge t$
on almost every such pair by the triangle constraint at $x$.
Thus, for $t>0$, the still uninstalled suffix mass satisfies
$$
 n-J(t)\ge P^-(t)|\{w\in E_x:b_{xw}<t\}| .
$$
The event time equality in $J$ is null for this fixed rectangle,
and the pairwise triangle condition gives the same comparison at
all $t$ simultaneously. Tonelli now gives the available saving
$$
 \begin{aligned}
 an-\int P(t)\,dJ(t)
 &=\int [n-J(t)]\,d\mu_x(t)\\
 &\ge\int_{E_x}\int_{t>b_{xw}} P^-(t)\,d\mu_x(t)\,dw
 \ \ge\ \int_{E_x}P(b_{xw})^2/2\,dw.
 \end{aligned}
$$
The last step counts ordered pairs of remaining death times in one
weak order, including ties. This is a single integral over actual
slots. A previously dead spoke is not billed for the same slot by
two different exterior labels.

For the last claim fix an early contact time $\tau$ and let
$w_0=a-P(\tau)$, $z=\sqrt{2\tau}$. At later internal events
$P(t)\le P(\tau)$, and $z_A(\tau)\le\tau$. Thus
$$
 G\ge\int_{\tau}^{\max(\tau,w_0^2/2)}
               (w_0-\sqrt{2s})\,ds
   = (w_0-z)_+^2(w_0+2z)/6.                                  \tag{12}
$$
If $e>0$, allocate **only** $G/e$ per unit early contact mass.
Its integral costs at most $G$ because $|E_x|\le e$. The case
$e=0$ needs no allocation. The savings per contact are therefore
at least
$$
 .269z^2+P(\tau)^2/2+(w_0-z)_+^2(w_0+2z)/(6e).
$$
Divide by $a^2$ and put $v=z/a,\ i=P(\tau)/a,\ r=(1-i-v)_+$.
Since $a/e\ge8$, the result is at least
$$
              .269v^2+i^2/2+(4/3)r^3+4r^2v.                 \tag{13}
$$
This exceeds $.15$ uniformly. For $v\ge.4$ combine the first two
squares to give at least $k(1-r)^2$ with
$k=.269\cdot.5/(.269+.5)$, then add $1.6r^2$.
The minimum $1.6k/(1.6+k)$ exceeds $.15$.
For $.2\le v\le.4$, $i+r\ge1-v$ gives
$.269v^2+m(1-v)^2$ where $m=.8\cdot.5/(.8+.5)$.
The minimum over this interval is at $.4$ and exceeds $.15$.
For $v\le.2$ and $r\le.8$ use $i\ge.8-r$ and the tangent
$(4/3)r^3\ge4r/9-8/81$ at $r=1/3$.
The quadratic minimum is
$.8(4/9)-(4/9)^2/2-8/81>.15$.
For $r>.8$ the cubic alone suffices.

This proves the first discount in (11). Apply the same reasoning
to the second root **in its own equation**. Neither discount uses
the mixed integrals $r,s$ of (9), so their nonlinear joint test is
still available. Both relaxed coefficients exceed $L_0$.
Enlarging the actual second early mass to $e-p$ therefore preserves
the upper bound, including if some of the complement is uncontacted
by both roots until $D_{xy}$. In the exact verifier use lower degree
endpoints in the squared discounts when computing the upper rates.
All other interval choices are as in §5. The last nine rows of the
[receipt](certificates/variation6_terminal.log) have minimum certified
surplus at least $2779127401/10^{15}$ in (8).

These are constraints on one actual endpoint pair. They apply to
a late sequence by first taking the non-strict inequalities on a
full-measure set, then passing to convergent subsequences of $a,b,p$
with $\lambda\to0$ when the limiting degrees are positive. The
positive interval $L_0$ in each table avoids any reliance on
whether a latest pair exists.

## 7. A two-sided transport characterization of the star test

The one-root problem admits a sharper condition than testing one
deadline at a time. It combines advances and delays on a single
contact history and charges individual time intervals only once.
Keep the original neighbor set $A=N_x$ of a typical actual root
fixed and put $B=A^c$, $g(v)=D_{xv}$ on $A$, $b(w)=b_{xw}$ on $B$.

**Protection of old originals.** Assign each old original between
$A$ and $B$ to its endpoint in $B$. For an old original within $B$
assign it to a later endpoint in the order of $b$, using a fixed
measurable vertex ordering at ties. More generally use any measurable
assignment to an endpoint with $b\ge D$ for that original. The
old witness inequality guarantees at least one such endpoint.
Let $l(w)$ be the essential supremum of deadlines of old originals
assigned to $w$, zero on an empty fiber. Thus $l\le b$ almost
everywhere. A contact schedule $c\ge l$ on $B$ satisfies the first
part of (1) with contacts zero on $A$. Fix an assignment for this
section. The second part for new deadlines $p$ becomes
$$
 0\le p(v)\le F_x(v),\qquad
 p(v)\le\max(c(w),b_{vw})\quad\text{a.e. on }A\times B.       \tag{14}
$$
Here $F_x$ is defined in §2. This is a subproblem of all root policies,
with the old labels fixed. Each assertion below is about that same
subproblem.

**Time measures.** Use $dv\,ds$ on
$\mathcal Y=\{(v,s):v\in A,\ 0<s<F_x(v)\}$ and
$dw\,d d(t)$ on
$\mathcal Z=\{(w,t):w\in B,\ l(w)<t<S\}$, where $d d(t)$ denotes
the Stieltjes original death measure of the entire old history.
Both time measures have no atoms. Use subscripts $-$ and $+$ for
the parts below and above $s=g(v)$ and $t=b(w)$ respectively.
Use one incidence relation across the two time spaces:
$$
         (v,s)\sim(w,t)\quad\Longleftrightarrow\quad
                    \max(t,b_{vw})<s.                         \tag{15}
$$
For a measurable set $U$ on either side, $N(U)$ denotes the
opposite points with a positive measure of incident points in $U$.
These sets are measurable by Tonelli. Absolute value denotes the
corresponding measure.

**Theorem.** The actual policy maximizes (2) for this fixed assignment
and neighborhood if and only if **both** families hold:
$$
 \begin{aligned}
 |Y|&\le |N(Y)\cap\mathcal Z_+| &&(Y\subseteq\mathcal Y_+),\\
 |Z|&\le |N(Z)\cap\mathcal Y_-| &&(Z\subseteq\mathcal Z_-).
 \end{aligned}                                               \tag{16}
$$
At a global maximum they must hold for every admissible assignment.
For each pair of finite measurable partitions of the indicated supply
and demand spaces, one obtains feasible fractional matchings through
cells of positive incidence. The supplies in the two lines are
disjoint roles. Within each line the test on a union forces payment
out of the union of available slots. This does not presume the
existence of an exact coupling on an arbitrary measurable relation.
The test has no free multiplier depending on the unknown optimum.

*Necessity for delays.* Given $Y$, take $p(v)$ the larger of $g(v)$
and the essential supremum of the fiber $Y_v$ in $s$, using zero
when empty. Adopt the schedule from (3). The increased lifetime
is at least $|Y|$. At $t>b(w)$ the added payment interval is exactly
$N(Y)\cap\mathcal Z_+$ up to null sets. Indeed the new contact is
later than $t$ precisely if a positive mass of $v$ satisfies
$p(v)>\max(t,b_{vw})$. This cannot come from $g$ by old feasibility.
It is equivalent to the fiber having positive mass above
$\max(t,b_{vw})$ for a positive mass of $v$. Integrate first in
the fiber, then in $v$. The payment interval has the stated measure
by continuity of $\ell$. Optimality implies the first line.

*Necessity for advances.* Given $Z$, choose $c(w)$ to be the
essential infimum of $Z_w$ in the death measure, using $b(w)$ on
empty fibers. Thus $l\le c\le b$. Save at least $|Z|$ in contact
payment and shorten the original deadlines to
$$
 p(v)=\min\big(g(v),\ \operatorname{ess\,inf}_{w\in B}
                              \max(c(w),b_{vw})\big) .
$$
This is feasible by (14). For $s<g(v)$, shortening below $s$
requires a positive mass of $w$ with $c(w)<s$ and $b_{vw}<s$.
For almost every such pair the actual contact must satisfy $b(w)\ge s$
by old feasibility. Thus $Z_w$ has positive measure below $s$, and
the converse follows by the same fiber argument. The lost lifetime
is exactly $|N(Z)\cap\mathcal Y_-|$, giving the second line.

*Sufficiency, including simultaneous changes.* Given a competing
policy $(p,c)$ in (14) with $c\ge l$, write $Y'$ for the added
spoke intervals $g<s<p$, $Y''$ for the lost ones $p<s<g$,
$Z'$ for the new contact payments $b<t<c$, and $Z''$ for the saved
ones $c<t<b$. Feasibility forces
$$
 N(Y')\cap\mathcal Z_+\subseteq Z',\qquad
 N(Z'')\cap\mathcal Y_-\subseteq Y''
$$
modulo null sets. For example if $g<s<p$ and
$\max(t,b_{vw})<s$, then $c(w)\ge p(v)>t$.
Conversely $c(w)<t$ and that incidence imply $p(v)<s$.
Fubini removes exceptional pairs before forming the positive-measure
neighborhoods. Therefore $|Y'|\le |Z'|$ and $|Z''|\le|Y''|$ by
(16). The change in (2) is
$|Y'|+|Z''|-|Y''|-|Z'|\le0$. This proves the theorem.

Two consequences are useful. First, the increasing rearrangement
of each family of deadlines is unnecessary. For fixed proposed $p$
the earliest feasible contacts are
$$
 c_p(w)=\max\left(l(w),\
         \operatorname{ess\,sup}_{v\in A:\,b_{vw}<p(v)}p(v)\right).
$$
Thus $c_{p\vee q}=c_p\vee c_q$ and
$c_{p\wedge q}\le c_p\wedge c_q$. Since $\ell$ decreases, the utility
of these earliest schedules is supermodular in the deadlines.
The pointwise maximum and minimum of two optimal deadline profiles
are again optimal. Second, testing $Z=\{(w,t)\in\mathcal Z_-:t>r\}$
in (16) and using $s>t$ gives the causal restriction
$$
 \int_B[\ell(\max(l(w),r))-\ell(\max(b(w),r))]\,dw
       \le \int_A (g(v)-r)_+\,dv .
$$
All price beyond a given time must be justified by lifetime beyond
that time, even if contacts share many original endpoints.

The two lines of (16) by themselves need not optimize over changes
of the original neighbor set, or a reversal of the responsibility
on an old original that would require contacts different from the
actual ones. Section 3 additionally tests second-order improvements
on simultaneous contact atoms invisible to this atomless comparison.

[The local balance law](VARIATION_LOCAL.md) derives a second pair
of Hall inequalities at infinitesimal time scales, with explicit
treatment of a singular part of the death measure.

## 8. Dual formula allowing a different neighborhood or protection assignment

For **any** independent $A$ and measurable assignment of each old
original to one endpoint outside $A$, let $B,l,F$ be as in §7.
The floor $l$ may now be higher than the old contact times.
Retain the whole time spaces $\mathcal Y,\mathcal Z$ and incidence
relation (15). Define $m$ as the supremum of the total weight of
a nonnegative measurable **density** on this incidence relation
whose two marginal densities are bounded by one with respect to
the slot measures. We need no attainment by a density.

The maximum of the root functional over all policies for the
chosen $A$ and assignment is exactly
$$
             h+\int_A F-\int_B d(l)-m .                       \tag{17}
$$
In particular, at global attainment, **for every such choice**
$$
             m\ge h+\int_A F-\int_B d(l)-4C .                 \tag{18}
$$
For a typical actual $A=N_x$ and an assignment admitted in §7
there is equality. Every feasible policy (1) admits an assignment
by choosing an endpoint outside $A$ with $c\ge D$, breaking ties
measurably. Almost all old deadlines are positive, so such an
endpoint exists. Thus (18) over all choices is also sufficient
for absence of improvement by (1). The matchings in (18) can
vary with a proposed *competitor*. One cannot add the deficits
from different competitors.

**Proof.** A measurable cover consists of sets on the two sides
such that almost every incident pair meets a chosen set. A policy
$(p,c)$ satisfying (14) and $c\ge l$ covers the incidence relation
with the intervals $p(v)<s<F(v)$ and $l(w)<t<c(w)$. Its utility
equals the first three terms in (17) minus the measure of that
cover. Conversely for any cover let $p(v)$ be the essential
supremum of $s$ in the uncovered fiber at $v$ (zero if empty),
and $c(w)$ the essential infimum of $t$ in the uncovered fiber at
$w$ (use $S$ if empty). Were (14) violated on positive pair mass,
both uncovered fibers would have positive mass strictly on opposite
sides of some intermediate rational time above $b_{vw}$, on a
positive-measure set of those pairs. They would leave positive
incident mass uncovered. Thus the policy is feasible. Its cover
is contained in the original cover modulo null slots. This argument
also handles zero-width fibers, since then $F=0$ or $l=S$.
The infimum cover price is therefore the exact loss in (17).

Here are details of equality of that price with $m$ for a
measurable incidence relation $R$. For positive integer $k$
first allow densities bounded by $k1_R$. Their maximal mass
(as a supremum) equals
$$
 \inf_{0\le u,v\le1}\left(\int u+\int v+
                   k\iint_R(1-u-v)_+\right),                 \tag{19}
$$
where $u,v$ are functions on the respective slot spaces.
For a union of cells from two finite partitions this is finite
max-flow min-cut. Use source and sink capacities given by cell
masses and intermediate capacities $k$ times products of cell
masses on incidences. Flows lift to constant densities on cells
of positive measure. A cut sets $u=1$ on source arcs cut, $v=1$
on sink arcs cut. This pays exactly its capacity in (19).
Every feasible $u,v$ gives an upper on a flow by integration.
Approximate $R$ in product measure by such unions using generation
by rectangles. The two sides of (19) change by at most $k$ times
the measure of the symmetric difference, by restriction of a flow
on the left and direct comparison on the right.

Let $k$ tend to infinity. The suprema of masses tend to $m$ by
truncation. For near minimizers within $1/k$ extract weakly
convergent subsequences in the two $L^2$ spaces, which have finite
underlying measures. The interval bounds are weakly closed.
The integral of the positive part is weakly lower semicontinuous,
as it is a supremum of continuous affine functionals obtained
by inserting factors in $[0,1]$ on $R$. It tends to zero since
(19) is bounded. The limits therefore satisfy $u+v\ge1$ almost
everywhere on $R$ with total cost at most $m$. For uniform
$z\in(0,1)$ take the sets $u\ge z$ and $v\ge1-z$. They cover
$R$ up to null incidences and their expected cost equals the
fractional cost. Every cover costs at least $m$ by the marginal
bounds, so almost every threshold gives an optimal cover.
This proves (17), including existence of a maximizing policy for
the fixed assignment. The proof uses absolutely continuous prices
throughout. It avoids asserting existence of a matching supported
on a graph of zero product measure.

The [discrete controls](variation6.py) use two spoke labels, two
contacts and two unit intervals. The deadlines and contacts in the
control are integral. With intervals indexed by their right ends
$s,t$, a conflict occurs for $s>b_{vw}$ and $s\ge t$. The weak
inequality denotes overlap of slots with positive incidence, while
(15) uses a strict comparison of the actual times. Direct weighted
cover enumeration agrees with the best discrete schedule, and both
Hall tests hold jointly precisely for optima in all 34,673 feasible
policies across 1,296 data sets. This is an implementation check,
separate from the measurable proof.

## 9. Remaining endpoint alternatives

One can also constrain the high-degree side directly. For an
original with $b\ge1/2$ use only $X\le1$ from (7), with $p=e$,
to get
$$
  4C\le h(1-b)+a S-a^3/3+b\lambda
      \le (1-b)/2-(1-b)^3/3+b\lambda.                       \tag{20}
$$
Indeed $S\ge1/4$ and $0<a\le1-b\le1/2$, so the middle expression
is increasing in $a$. For $b\ge.611$, $\lambda\le.000049$ is
impossible. The last upper expression decreases with $b$ there and
at $.611$ it is at most
$.389/2-.389^3/3+.611\cdot.000049<4B_-$. Similarly
$b\ge.620$ forces $\lambda>.00516$. For almost every root of such
degree its last death satisfies the corresponding **weak** lower
bound on $\ell(T)$ by continuity and essential supremum.

Neither this bound nor the two-clock sectors force the desired
classification. For a concrete scalar check take
$h=.2401,\ a=.43,\ b=.52,\ e=.05,\ p=.025,\ \lambda=0$ and
trial value $C=.0437273$. Even replacing the early coefficients
in (7) by $h-.15a^2,h-.15b^2$, rational substitution gives
$0<X<.675$ and $0<Y<.102$. The path with $v=.83$ on the horizontal
sweep has $r=.6889$ and $s=.17$ and passes these two tests.
These numbers describe a relaxation, with no claim that the scalar
data extend to a single graph or meet (16)–(18).

What remains is to rule out positive one-edge triple mass in the
presence of these joint restrictions. In particular uncovered
labels at an original $xy$ can in principle furnish the early
contacts in (7). The argument does not force a typical late $xy$
with parameters in a forbidden sector. Nor does it prove that a
positive-measure defect yields an improving root policy or an
indefinite triple in [M41](VARIATION.md). All claims here concern
designated-prefix global attainment, without an implication for an
arbitrary continuation in the actual Betti problem.
