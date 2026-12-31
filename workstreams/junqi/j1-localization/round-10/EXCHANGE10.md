# H52 · A matching shortage that supplies its own exchange

**PARTIAL.** We give a conditional dichotomy for the *remaining*
crossed matching of [H51](MATCH10.md). A lower certificate for
that matching can fail because of genuinely shared odd witnesses.
Below a specific threshold, however, failure of the **supremal**
matching itself produces a feasible strictly better history.
[The terminal version](EXCHANGE10_TERMINAL.md) also tests a family
of tilted matching problems. It can give a strict improvement even
when the ordinary fixed-rank matching is saturated.

The comparison is for binary designated histories on the standard
atomless space including common pullbacks. Pair measure is unordered.
Use the [R6 rank formulation](../round-6/DEATH_RANK_DUAL.md)
and [H48 root argument](../round-9/SWAP9.md). At global attainment
these apply to one deterministic maximizing presentation. The tests
also apply to a *trial guaranteed score*, with all improvements then
relative to that score only.

## 1. One chronology in two rank coordinates

Start with a triangle-free designation of mass $0<h\le1/4$.
Fix uniform original ranks $r\in[0,h]$, suffix event prices
$p\in[0,h]$ on $E$ (zero on originals), and
$r_{ij}\le\max(p_{ik},p_{jk})$ a.e. on triples with $ij$ original.
Write $q=h^2/2+\int_E(h-p)$ for the guarantee. All prices below
are on this same space. The full rank coordinate need not be
absolutely continuous as a function of chronological time.

On a measurable cut $A,B$, split the originals into crossed $G$
and monochromatic $M$, of masses $H,I$. Assume $H>0$. The
compressed coordinate is
$$
 \chi(t)=|\{g\in G:r_g\le t\}|,\qquad
 R_g=\chi(r_g)\ (g\in G),\qquad P_e=\chi(p_e).
$$
Thus $R$ is uniform on $[0,H]$. In H51 notation $P_e=d_G(b_e)$
a.e. at attainment. Let $l(s),u(s)$ be the left and right endpoints
of the closed level interval of $\chi$ at $s$. They are monotone
measurable. For a.e. $g\in G$,
$l(R_g)=u(R_g)=r_g$ because the nontrivial intervals are countable.
No endpoint assertion for the **events** follows or is needed.

For each $M$-original and third label select one eligible leg
of price at least its full rank, for instance the higher-priced
leg with measurable ties. Let $B_e$ denote the essential supremum of full ranks assigned
to event $e$ (zero on empty fibers). We have $B_e\le p_e$. Fubini on the
two orientations shows that keeping every price at least $B_e$
preserves all the $M$ requirements up to a null set. This guards
the maximum assigned deadline, independently of the number of
assignments to that event.

Use H51's crossed floors $a_e$ (from a crossed original with one
other original leg), so $a_e\le P_e$. Above them a conflict joins
two event slots $(e,s),(f,t)$ from a crossed original $g$ and its
two suffix legs, with $s,t<R_g$. Its measure is triple mass times
$ds\,dt$ on that relation. One leg is internal and one crossing.
The residual matching capacity is $w(e,s)\,de\,ds$, $0\le w\le1$,
as in [H46](../round-9/ODD9.md). We allow further restrictions of
that capacity. The signed calculations below do not require $w$
to be monotone. If H51 uses monotonicity for another bound, its
hypotheses still apply there.

Choose either parity of events (internal or crossing) as source.
On that parity select a measurable paid band
$$
 \mathcal D=\{(e,s):d_e<s<P_e\},\qquad
 \max(a_e,\chi(B_e))\le d_e\le P_e.
$$
Setting $d_e=P_e$ omits an event. The requests go to **unpaid**
slots $P_f<t<H$ of the other parity, with the actual conflict
measure. Let $N(X)$ be the positive-density support of its second
marginal restricted to source set $X$. Use ordinary slot volume for
$|\cdot|$ and capacity for $|\cdot|_w$. By measurable bipartite
duality, the supremal directed matching mass is
$$
 m(\mathcal D)=|\mathcal D|_w-
 \sup_{X\subset\mathcal D}\big(|X|_w-|N(X)|_w\big).           \tag{1}
$$
Indeed the cover leaving $X$ out pays its complement and $N(X)$.
Zero-capacity slots can be covered for free. This uses
[H51](MATCH10.md) or R6 §4 with the weighted marginals
and the original conflict null sets. With a smaller subproblem
one must keep **all** unpaid requests of the opposite parity
unless their deadlines have separately been guarded.

## 2. Constructing the improving direction

It suffices in (1) to take top intervals $X_e=(x_e,P_e)$.
Expand each positive-length fiber down to its essential infimum
and up to $P_e$, and take $x_e=P_e$ on the other fibers.
This preserves $N(X)$ up to null sets, since
$|X_e\cap(0,R_g)|>0$ is unchanged. The source weight can only
increase. Essential extrema and supports here are measurable by
rational level tests.

For such an $X$, put $Y=N(X)$. Its fibers are
$(P_f,y_f)$ where $y_f$ is the larger of $P_f$ and the essential
supremum of $R_g$ over incident conflicts with $x_e<P_e$ and
$x_e<R_g$. This follows by testing the projected density on each
horizontal level, or by Fubini and rational level tests.

Make **one** change of prices with the old full ranking fixed.

* On lowered events $x_e<P_e$ use $p'_e=u(x_e)$.
* On raised events $y_f>P_f$ use $p'_f=l(y_f)$.
* Leave every other price, including original prices, fixed.

The right inverse at a lowering keeps $p'_e\ge B_e$. Crossed
one-event constraints remain true by $x_e\ge a_e$. In a
two-event constraint, if a newly lowered leg falls strictly
below $R_g$ in compressed units, its partner now reaches $R_g$
by construction of $Y$. The ranks lift by
$l(R_g)=r_g$ a.e. on crossed originals. Thus every constraint
holds simultaneously. Sorting the new prices with private tie
keys gives the rank guarantee even if this creates price atoms.

Define $x=|X|,\ y=|Y|$. Let $\xi$ and $\eta$ be the *additional*
full-rank lengths on lowering and raising, respectively:
$$
 \xi=\int_{x_e<P_e}(p_e-u(x_e))\,de-x,\qquad
 \eta=\int_{y_f>P_f}(l(y_f)-p_f)\,df-y .
$$
These are nonnegative masses of comparisons against $M$ by
Fubini, even at flat parts of $\chi$. Write $\eta_{AA},\eta_{BB}$
for the split by the original's two endpoints, and similarly
for $\xi$. The old score minus the new guarantee is exactly
$$
 L=y+\eta-x-\xi
   = |Y|_{1-w}+\eta-|X|_{1-w}-\xi-
                     (|X|_w-|Y|_w).                          \tag{2}
$$
Here $|Z|_{1-w}=|Z|-|Z|_w$. The partitions use each pair of an
original and a disjoint event once. Choosing the endpoints of the two level intervals in these
directions minimizes the additional full-rank movement.

Let $J(g,e)=1_{p'_e<r_g}-1_{p_e<r_g}$ with original $g$ and
suffix event $e$. Define $Z=\sup_U|\int(k_U-2)J|$, where $k_U$
counts the four labels in $U$. For an old globally stationary
root marginal the following gives an explicit improvement test:
$$
                       L < Z^2/3.                             \tag{3}
$$
Negative $L$ already suffices without stationarity. For $L\ge0$
let $R$ be the sum of the four one-root marginals of $J$, with
unordered pair normalization. Then $\int R=-4L$ and
$Z=\int |R|/2$, attained at $U=\{R>0\}$ with
$\int_U R=Z-2L$. Use density $1+t1_U$ with $t=2Z/3$ and
renormalize. Before normalization the new guaranteed polynomial
is at least $q-L+t(4q|U|+Z-2L)$, using stationarity of the old
guarantee and positivity of the higher coefficients of the new
one. Thus its excess over $q(1+t|U|)^4$ is at least
$$
                  tZ-(1+2t)L-q(6t^2+4t^3+t^4)>0
$$
by (3), $q\le3/32$ and $Z\le 2h(1/2-h)\le1/8$, as in H48. Explicitly $t\le1/12$ and
$(2/3-(3/32)(4/9)(6+4/12+1/144))/(1+2/12)>1/3$.
Sampling after this bounded density change preserves the strict
comparisons and all triple constraints. If the old marginal
is nonconstant, reweighting the old order in a positive centered
derivative direction already improves it. The moves in (2)–(3)
are available independently of any hypothesized matching or
stationarity inequality.

## 3. A lower bound for the remaining matching, or an exchange

Compute $Y_*=N(\mathcal D)$ and $\eta_*,\eta_{*,AA},\eta_{*,BB}$
by using all of $\mathcal D$ in (2). This uses only incidence
supports, ranks and old prices. They dominate the respective
quantities for every $X$. Put
$$
 F=|Y_*|_{1-w}+\eta_*.
$$
For internal source write $\mathcal D_{AA},\mathcal D_{BB}$ for
its two parts and put
$$
 K=\min(2|\mathcal D_{BB}|+\eta_{*,AA},
        2|\mathcal D_{AA}|+\eta_{*,BB}).
$$
For crossing source use $K=F$. Let $D(F,K)$ be the nonnegative
solution of
$$
                   D+(D-K)_+^2/3=F .                         \tag{4}
$$
It is unique by strict monotonicity. For a rational upper on
$D$ one only needs a rational supersolution.

**Directed reserve theorem.** At unrestricted attainment,
$$
          m(\mathcal D)\ \ge\ (|\mathcal D|_w-D(F,K))_+.      \tag{5}
$$
If the actual matching supremum violates (5), one of the
constructed moves strictly improves the old guaranteed score.
At a fixed-prefix optimum alone the same argument gives (5)
with the weaker $D=F$ for both parities and improves within
the prefix on violation.

To prove this, set $\delta=|X|_w-|Y|_w\ge0$ for a trial top set
in (1). From (2) the fixed-price loss satisfies
$L\le F-\delta-\xi$. For internal source, test $U=A$ in $Z$.
Against crossed originals the signed color integral is
$|X_{AA}|-|X_{BB}|$ since raised crossing events contribute zero.
Lowered events against $M$ contribute at worst $-2\xi$,
and the raised events against $M$ contribute at worst
$-\eta_{*,AA}$ since a $BB$ original gives a nonnegative term.
Transposing the colors and using $x\ge\delta$ yields
$$
                  Z\ge(\delta-K-2\xi)_+ .
$$
Consequently, unless (3) holds,
$$
 F\ge\delta+\xi+(\delta-K-2\xi)_+^2/3
   \ge\delta+(\delta-K)_+^2/3.
$$
The last expression is the minimum over $\xi\ge0$ because
$\delta\le h(1/2-h)\le1/16$. The crossing-source bound follows
from $L\ge0$. If (5) fails, (1) supplies a top set with strict
violation of this scalar condition. Attainment of a matching or
an extremizing Hall set is unnecessary. This proves the theorem.

## 4. Interface with H51 and the terminal coloring

Use (5) for one internal source and one crossing source if
desired, with the **same** guards and capacity. Their sum
bounds the H51 matching supremum below. One family matches
paid internal to unpaid crossing slots, the other paid crossing
to unpaid internal slots. All four endpoint classes are
disjoint. This does not assert simultaneous validity of two
different improving exchanges. If the sum bound fails, select
one deficient direction. Additional lower bounds on the
same capacity must be combined by a maximum, unless specific
disjoint allocations have been proved.

**Why a raw score-threshold dichotomy needs further input.**
Under the hypotheses of H46, let $T_0$ be the right side of [H46 (6)](../round-9/ODD9.md)
before subtracting matching mass, and write
$P_w=\int_E\int_{a_e}^{P_e} w(e,s)\,ds\,de$. For any actual
history satisfying those estimates,
$$
           m_w\le P_w,\qquad T_0\ge q+P_w.                    \tag{6}
$$
The first inequality uses the actual cover. For the second,
retain the actual above-floor $w$ payment in the proof of
H46 instead of bounding it below by a matching. Thus for a
hypothetical actual competitor at $q\ge B_*$,
$T_0-B_->P_w\ge m_w$. The raw shortage against the rational
threshold is **automatic** at such a competitor. This observation
does not limit the use of independent structural bounds before
the existence of that history has been established.

The distinction matters even for a complete biclique at its
optimal split and optimal activation. At the proper cut with
$M=\varnothing$ and $w=1$ all prices are forced by their floors,
$T_0=B_*$ and $m_w=P_w=0$. The rational threshold has a positive
shortfall but there is no improving order or vertex reweighting
within this complete-biclique model. This uses only the
[restricted theorem](../../BIPARTITE_OPTIMUM.md).
It makes no claim about unrestricted attainment.

Equation (5) instead gives a concrete dichotomy at the threshold
computed **before solving** the directed matching problem. Either
the H51 matching can supply at least the stated sum as a supremum,
or a strict exchange exists. A signature can also be excluded by
an independent upper on matching capacity smaller than this sum.
Bridging the gap to an unrestricted score exclusion needs more than
the identity for the paid volume.

For example, when the H51 load is supported entirely on paid
slots, $|Y_*|_{1-w}=0$. The remaining fee $\eta_*$ need not
vanish, since raising a formerly early event can cross a
monochromatic rank interval even for a late demand. It is at
most $\int_M D_g\,dg$ at a realizing history since the extra
lost comparisons were all old successes. For the two directions
the raised-event sets are disjoint, hence this last upper
can be used **once in total**. The paid-only load is available in [H51 §4](MATCH10.md)
for $\theta=1$ under its capacity condition. The [terminal test](EXCHANGE10_TERMINAL.md)
eliminates the fee by imposing additional floors. It strengthens
ordinary terminal saturation with a color-sensitive family of
constraints.

The [shortened Hall comparison](../round-8/HOLES8_BOUNDARY.md)
fails even at minimizing ranks. The directed deficits here use
old paid to old unpaid slots and account for their actual
cost of moving. They are not the unconstrained internal
advance of the full split comparison. The [late pentagon](../round-7/ODD7.md)
still prevents assuming a terminal coloring for every suffix.
No result here authorizes using the designated upper on an
arbitrary Betti continuation.

## 5. Exact regressions

Run `python3 -BS exchange10.py` and compare with
[the stored output](certificates/exchange10.log). The two-component
switch uses exact algebraic arithmetic. The separate five-vertex
regressions use a cell analogue with integral slots $(j-1,j)$,
including both endpoints in a deadline test by $j\le R_g$. For
each suffix permutation take ranks by death time and then edge
label. Use the number dead at event insertion as the full event price.
For $C_5$ use all nontrivial cuts up to complementation. For
$K_{2,2}$ plus an isolate and $P_5$ use three specified cuts each.

With weights in $\{0,1,2,3\}/3$ the script compares top-set
deficiencies against an independent integer clone matching,
checks every moved triple and the signed costs including the
monochromatic lengths, and tests the internal color estimate.
There are 55,008 nonempty top switches including 11,574 with
additional monochromatic lengths. Dropping guards in the negative
control preserves the crossed constraints yet breaks at least
one other constraint in 4,728 directions. These counts test the
price algebra. Product slots in this discrete check include incident
pairs, so the counts are neither finite persistence values nor a
proof of the continuum claims.
