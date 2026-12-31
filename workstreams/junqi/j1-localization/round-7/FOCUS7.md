# H37 · Selective tail deletion and a mixed contact estimate

**PARTIAL.** The four L-ending Focus 2 signatures are still open.
There are four new uniform exclusions for global maxima and five
for arbitrary orders including [the directional tests](STOP7.md).
Sixteen binary examples check the boundaries
of the tests. All scores here concern the asymptotic **designated**
objective. The comparison with the unrestricted supremum $C$ is
separate from the comparison with the complete-split value $B_*$.

## 1. Tail tests for global maxima

Let $f$ be the full degree, $p$ an upper bound on $f$, and
$e_t=\mu\{f<t\}$. Assume a triangle-free prefix with
$$
 L=.24007\le h\le H=.24013,\qquad
 s_0=.007576368\le\sigma\le s_1=.007636368.
$$
Each of these closed sufficient tests implies $C-V_W>10^{-10}$.

| $p\le p_0$ | cutoff $t$ | $e_t\le E$ | infeasible by degree | infeasible by variance | signed grid leaves |
|---:|---:|---:|---:|---:|---:|
| .532 | .440 | .014 | 6 | 27 | 59 |
| .510 | .440 | .025 | 12 | 7 | 59 |
| .501 | .430 | .030 | 11 | 6 | 87 |
| .501 | .416 | .024 | 13 | 3 | 100 |

No pivot coloring is assumed. On the
[canonical Focus 2 chart](../round-5/FOCUS2_CLOSURE.md),
$p\le17/32<.532$ automatically. In particular both L0L and L1L
now require **more than 3 percent below .430**, and more than
2.4 percent below .416. This improves the
[prior](../round-6/FOCUS2.md) requirement of more than 2 percent
at or below .44. It also affects H0L and H1L. Above .510 we
double the old .007 threshold, so
$e_{.44}>.014$ is required. The
degree sets are nested and these requirements are
simultaneous. They must never be added. The theorem does not say
$V_W<B_*$ in these domains.

### Proof

Delete just the points below $t$ and write $e=e_t$, $c=1-e$,
$c_0=1-E$. The same argument allows a fraction of a degree atom
at $t$ in the deletion if $e\le E$ still holds. Let $I$ be unordered
original mass within the deletion, $H_K$ that within the retained set
$K$, $\lambda=H_K/c^2$. Use
$$
 v_-=H-4H^2-s_1\le V=h-4h^2-\sigma\le v_+=L-4L^2-s_0,\qquad
 \delta=\left[\frac{v_--(p_0-2L)(2H-t)}{p_0}\right]_+.
$$
Integrating $(t-f)(p_0-f)$ gives $V-(p_0-2h)(2h-t)$.
On $K$ the integrand is nonpositive. On the deleted set it is at
most $p_0(t-f)$. Thus, also when the bracket is nonpositive,
$$
 0\le I\le e^2/4,\quad
 H_K=h-\int_{K^c}f+I\ge L-te+\delta,\quad
 \lambda\ge L+\delta.
$$
The first upper is Mantel's bound. The last inequality follows from
$L(2-E)>t$. This uses the integrated deficit once.

The relative retained minimum degree is at least
$r=(t-E)/c_0>.4$. By the shortest odd cycle and colored sampling
argument in [R5](../round-5/LOW_TAILS.md) there is a retained
bipartition on a common pullback. In brief, a shortest odd cycle
in a triangle-free sample would have length at least five, with
each vertex meeting at most two of its members. This contradicts
minimum degree above two fifths. Conditional degree concentration
gives bipartite samples with probability tending to one, and a
colored limit gives the cut. Keep the deletion colors before
sampling, including the decision at atoms. Write $\alpha\le1/2$
for the relative smaller side, $z=\alpha(1-\alpha)$ and
$\kappa=1-\lambda/z$. Since $H_K\le p_0 c\alpha$,
$$
 \alpha\ge \frac{L-Et+\delta}{p_0 c_0},\qquad
 0\le\kappa\le 1-4(L+\delta).
 \tag{1}
$$
Here $(L-et+\delta)/(1-e)$ decreases with $e$.

On a closed cell $[a,A]\times[d,D]$ in $(\alpha,\kappa)$ put
$z_-=a(1-a),\ z_+=A(1-A)$. Necessarily
$$
 \lambda_-=\max(L+\delta,z_-(1-D))\le\lambda\le
 \lambda_+=\min(z_+(1-d),p_0 A/c_0),\quad
 c_0(1-A)(1-D)\le p_0 .
$$
For the last test bound the mean retained degree on the smaller
side in whole units. The verifier rejects only strict violations.

In all other cells put
$$
 b=[c_0^2(\lambda_--H)-E^2(1/4-L)]_+,\qquad
 j=[(1-A)\max(c_0^2\lambda_-,L-tE+\delta)-AH]_+.
$$
A feasible cell must satisfy
$$
                 \frac{b^2}{Ec_0}+\frac{j^2}{z_+}\le v_+.       \tag{2}
$$
Indeed $\int_K(f-2h)=c^2(\lambda-h)+e^2h-I$. If $b>0$ then
$\lambda_->H$, so this integral is at least $b$. The full degree
integral on the smaller retained side $S$ is at least $H_K$,
while $\int_K f=h+H_K-I$. Thus if $j>0$ then
$\int_S f-\alpha\int_K f\ge j$. Use the orthogonal mean-zero
vectors $1_K-c$ and $1_S-\alpha1_K$ of squared norms $ec\le Ec_0$
and $cz\le z_+$. At $e=0$ the first term is zero. This sharpens
[R6 (1)](../round-6/FOCUS2.md) for a density interval without
spending the same variance twice.

For each surviving cell use the [signed upper](FOCUS7_CLOCK.md)
with retained relative omission caps at least
$$
              k=1-r/(1-a),\qquad l=1-r/A .
$$
They are rounded upward and, if necessary, raised to cover the
whole input mean interval. This gives a normalized upper
$U<B_-$ on **every** retained history, where
$B_-=.04372729422144104836<B_*$. All three gate types and the
exact rational data are in [the leaf table](certificates/focus7_cells.csv).

Now take total exterior multiplier $u=1.001$. In the marked
vertex reweighting of [R5](../round-5/UNIFORM_DELETION.md),
the term with zero exterior labels is at most $c^4 U$. With
$P=h-H_K$ the contributions on pairs of disjoint originals supply
at least $u(u-1)P^2/2$ beyond linear extrapolation. Indeed if $M$
is the mixed original mass, $(H_K+uM+u^2 I)^2/2$ is their
polynomial, and the $j\ge2$ terms with multipliers $u^j-u$
give at least that bonus. Other credits on $j\ge2$ labels have
nonnegative excess as well. Thus
$$
 C-V_W\ \ge\
 \frac{[u-(1+(u-1)e)^4]B_--(u-1)c^4 U}{u}
       +(u-1)[L-c^2\lambda_+]_+^2/2 .                         \tag{3}
$$
Here the bracket on $B_-$ is positive through $E$. At $e=0$
the direct retained bound is stronger. To check (3) uniformly,
multiply its right side by $u/(u-1)$ and differentiate in $e$.
An upper on the derivative is
$$
 -4 B_-(1-c^3)+2u c\lambda_+ [L-c^2\lambda_+]_+\le 0
$$
by $1-c^3\ge3ec$, $\lambda_+\in[L,1/4]$,
$[L-c^2\lambda_+]_+\le 2Le$ and $12B_->uL$.
The squared positive part is differentiable at zero.
Consequently a single exact substitution $e=E$ per cell suffices.
The [log](certificates/focus7.log) gives all four minimum gaps.
No positive ansatz about a maximizing history entered this proof.


## 2. Two sufficient tests for every order

For **any** deletion of mass $e$ let $c=1-e$, require a retained
proper bipartition with normalized smaller side $\alpha$ and
relative mean omission $\kappa$. Relative caps in the table
are measured on retained rows and columns. Let $d$ denote a
deleted vertex's original degree into the retained graph,
**divided by $c$**. No condition is imposed on legal originals
within the deletion.

| Test | $e\le$ | $\alpha$ | $\kappa$ | row and column caps | $V_W\le$ |
|---|---:|---:|---:|---:|---:|
| Mixed | .025 | [.488,.500] | [.013,.018] | .12, .05 | .043703109008460 |
| Sparse | .010 | [.495,.500] | [.030,.035] | $80/208,9/208$ | .043643569839529 |

Mixed requires $d\le.375$ and **at most one eighth of the
deletion** above $.21$. Sparse requires only mean
$\bar d\le.14$ for the normalized deletion. These requirements
are vacuous at $e=0$. They relax the [.23 individual ceiling
in the first large-tail profile](../round-6/MULTIROOT.md) or
allow much larger retained row omissions, on distinct domains.

### Proof

Use the actual core chronology. Retain all labels at all times,
partition successful four-label comparisons by number of exterior
labels and move the retained originals first in the prefix.
Reordering originals preserves their total credit by triangle-freeness.
In the zero-exterior class drop shared losses from exterior witnesses
once, giving $c^4 U$. For exactly one exterior label, divide mass
by $ec^3$ and average over its conditional law. For a root meeting
installed masses $P,Q$ on the retained sides, put $s=P+Q$,
$z=\alpha(1-\alpha)$, $D=z\kappa$ and $\beta=1-\alpha$.
All core originals in that contacted rectangle are dead.
At contact events their remaining mass is bounded by
$\min(z-D,z-\beta(s-\beta)_+)$ since $PQ\ge\beta(s-\beta)_+$.
Integration from rank zero to one gives, for table lower
endpoints $a,m$,
$$
 z(\beta+\alpha/2)-\beta D-D^2/(2\beta)
 \le T=(1-a/2)/4-a(1-a)m/2 .
$$

**Sparse.** The other one-root role earns on spokes during
core suffix events only. Its average is at most
$.14[1/2-a(1-a)(1-.035)]$. Add this to $T$ to obtain $W$.
For two to four exterior labels, each four-set earns at most
two credits by the [matching and star argument](../round-4/FOUR_LABEL.md).
Consequently
$$
 V_W\le c^4 U+ec^3 W+(1-c^4-4ec^3)/12 .
$$
Its derivative is $c^3(W-4U)+ec^2(1-3W)>0$. The
[clock check](FOCUS7_CLOCK.md) gives $U=.043154164258631$
as an upper. Substituting $e=.010$ gives the stated ceiling.
In particular this case needs no maximum on individual spokes.

**Mixed.** Use the stop at first crossing of rank
$\beta+k\alpha$ with $k=.12$, and let $x,y$ be the two actual
internal radii then. The [R6 contact and spoke argument](../round-6/MULTIROOT.md)
bounds the excess over $T$ by
$$
 d[.018/4+(.25x^2+.512^2y^2)/2]
 -\frac{.488^2}4(1-k-L(x,y))_+^2
 -\frac{[d^2-.512^2(1-\min(x,y)^2)]_+^{3/2}}3 .
$$
Here $L$ is the selected-strip live ceiling from R6 and **the
last subtraction is omitted for $d\le k$**. The first debit
uses contact events beyond the stop, the second is a forced
spoke loss during core suffix events. If $d>k$, a root must
have original neighbors on only one retained side by the two
caps and triangle-freeness. Otherwise only the first debit is
used. The actual stop can differ by root. No common premature
death cost has been deducted from the integrated root allowances.

The [checker](focus7_witness.py) covers the entire radius square
by closed dyadic cells for each of two degree partitions.
Upper endpoints price the positive term, lower degree and radii
give the last radical, and the live bound uses the R6 retreat
upper on the whole cell. In each partition the first band
discards the radical and later bands start above $k$.
These calculations give excess at most $.0059$ through $.21$,
and $.036$ through $.375$. Thus
$$
 W=T+(7\cdot .0059+.036)/8,\qquad
 \bar d\le d_0=(7\cdot.21+.375)/8=369/1600 .
$$
The [disjoint higher roles](../round-6/MULTIROOT.md#two-larger-exterior-populations)
use the duplicate-original correction and the star bound on
the retained labels. Jensen and monotonicity through $d_0$
give
$$
 V_W\le c^4 U+ec^3 W+
 e^2 c^2[.1875+d_0-(.5+.488(1-k))d_0^2]
 +e^3c(.25+d_0/2)+e^4/12 .
$$
The retained R6 signed computation is repeated in the script,
giving $U=.043059982076200$. The derivative in $e$ is positive
by the [exact log](certificates/focus7_witness.log), bounding
its constant positive coefficient times $c^3$ from below and
each other term by the negative part of its coefficient times
the endpoint power of $e$. Evaluate at $.025$.

Both proofs admit colored sampling on a common marked pullback as
in [R5 §1](../round-5/MULTIROOT_ATTACHMENT.md). Choose the deletion,
retained sides and degree bands **before** sampling. Individual
degrees concentrate to vanishing simultaneous error. At a stop
rank the two states differ by one event in a finite sample and
the integration bounds have continuous limits. Use the common
cap plus vanishing slack and keep the radical only on bands
strictly above .12. Intersecting-label terms vanish. The argument
also bounds the envelope of the designated prefix by retaining
these data on each pullback of the same original kernel.

## 3. Structural witnesses and remaining question

[The construction and gate audit](FOCUS7_WITNESSES.md) give four
examples for **each** of L0L, L1L, H0L and H1L. All sixteen meet
the named R6 structural remainder. Four have .021 low tail and
satisfy Mixed. Four have .040 low tail and satisfy Sparse by
deleting only .0052. The latter violate **every** small-tail
hypothesis of §1. This is why a threshold on all low degrees
alone would miss a new all-order application. Four have .037
low tail and fail the hypotheses of §§1–2 but are excluded by
[directional stopping](STOP7.md). The four Correlated examples
with .0344 low tail pass these additional structural screens.

For the global question take the [R6 §5 remainder](../round-6/FOCUS2.md)
including its R5 references, require $e_t>E$ in each applicable
row of §1 and exclude existence of either partition in §2
or any partition from [directional stopping](STOP7.md).
For the all-order question impose §2 and directional stopping on
its own R6 remainder.
These are explicit necessary tests, with no assertion that
maximizing orders exist on the retained domains. The constructions
do not certify feasibility of stationarity or simultaneous rank
optimality. In particular no Focus row has been closed here.

A next target is to control a .0344 exterior mass with two
correlated degree populations while retaining a smaller-side
fraction around .482. Deleting only one population leaves a
larger row cap than this round's directional proof permits.
