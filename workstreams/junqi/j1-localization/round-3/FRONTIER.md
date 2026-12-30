# L20 · Remaining rigidity problem and a mixed fourth-order test

The overall problem remains open. [The prior reduction](../refinement/J1_REMAINING_FRONTIER.md)
allows a search for a **global** maximizer. This is different from
bounding every order on a particular chart. Here is one additional
necessary test and a precise smaller structural question.

## A joint test on two vertex directions

Let $T(f_1,f_2,f_3,f_4)$ integrate the product of four vertex
weights against the symmetrized successful disjoint-comparison
indicator divided by four. Use original marked births and credited
death tags, with strict straddling as in
[the marked representation](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md).
Write $Q=T(1,1,1,1)$. For any bounded density $w$ of integral one
bounded away from zero, $T(w,w,w,w)$ is achievable as a lower
bound by the same history after reweighting vertices. Equivalently,
sample from the weighted law and sort by old births. Null triple
violations stay null and all counted strict comparisons persist.
In particular a **global** attaining history satisfies
$T(w,w,w,w)\le Q$.

For bounded centered vertex functions $f,g$ write
$$
 B(f)=-6T(f,f,1,1),\quad D(f)=-T(f,f,f,f),\quad
 C(f,g)=12T(f,f,g,1).
$$
The [old root test](../../asymptotic-rigidity/STRUCTURAL_LEMMAS.md)
is $T(f,1,1,1)=0$ and $B(f)\ge0$ by varying $1+tf$ near zero.
In addition, for any $t>0,z\ge0$ with
$t\|f\|_\infty+z\|g\|_\infty<1$ one must have
$$
 |z t^2 C(f,g)+4z^3T(g,g,g,1)|
 \le t^2B(f)+z^2B(g)+t^4D(f)+z^4D(g)
                   -6t^2z^2T(f,f,g,g).                       \tag{1}
$$
Indeed average the two inequalities for $1\pm tf+zg$, expand
multilinearly and repeat at $-z$. The surviving odd part in $z$
is on the left. The right is the exact common even deficit.

**Flat directions.** If $B(f)=0$ then
$$
 T(f,f,f,1)=0,\qquad D(f)\ge0,\qquad
 C(f,g)^2\le4 B(g) D(f).                                     \tag{2}
$$
The first two follow from the one-variable expansion for both signs.
Put $z=\gamma t^2$ in (1), divide by $t^4$ and let $t$ decrease to
zero for each fixed $\gamma\ge0$. Then
$\gamma|C|\le D(f)+\gamma^2B(g)$ for every $\gamma$. This gives
(2) including the zero cases. Thus if also $D(f)=0$, the conditional
kernel obtained by integrating twice against $f$ and once against
$1$ vanishes almost everywhere. Its integral is zero by $B(f)=0$
and its centered projections vanish by (2).
More generally simultaneous tests in directions $g_i$ use a **single**
budget. With $A_{ij}=-6T(g_i,g_j,1,1)$ and $v_i=C(f,g_i)$,
$vv^\top\preceq4D(f)A$ by (2) for all linear combinations.
This is a constraint on the actual **credit** law, separate from
the degree Gram matrix. It requires no inverse or positive lower
bound on its eigenvalues.

## Smallest unresolved structural statement

Use the following binary-order formulation. On a probability
space take a symmetric measurable triangle-free original relation,
all original pairs first and a measurable symmetric ordering of
the rest with atomless pair ranks. Score each original at each later
event up to its first positive-measure triangle witness, in the
sense of [the deterministic functional](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md).
Normalize by one quarter on two ordered pairs. A global maximizer
attains the supremum over **all** such laws, including changes of
the original relation. The following single structural assertion
would suffice.

> **Open.** Every globally maximizing binary order has zero
> measure of triples inducing exactly one original edge.

The conclusion is about the prefix alone. One can restrict a
putative positive-triple maximizer to the [499 remaining outer
boxes](GLOBAL_RECERTIFICATION.md) with all inherited continuous
restrictions, and impose (1)–(2), [the projected deletion test](MULTI_PROJECTION.md)
and the score exclusions on their proper subdomains. This does
not assume that any row of the outer cover is realizable.

Indeed, for positive edge mass, almost every edge has disjoint
endpoint neighborhoods. The mean mass outside their union, under
the edge distribution, is $\sigma/h$. If it vanishes, take an
edge whose two neighborhoods partition almost everywhere into
independent classes. For almost every edge the same union property
forces both endpoints to see the entire opposite side, because
their neighborhoods lie in opposite classes. Vertices of degree
zero have zero mass by the partition through the first edge.
Thus the relation is a spanning biclique, whose maximum occurs
only at the prescribed split. The zero-edge law cannot maximize.
The support reduction at a global optimum is legitimate since
a positive mixed-pair deficit would give a strict prefix gain
on saturation. This reduction is not applied to an arbitrary
fixed $W$ or Focus row. If any positive-edit kernel achieved at
least $B_*$ then some global maximizer would have positive edit,
since the zero-edit envelope equals $B_*$. Finally the compact
marked laws attain a maximum on the **closed** edit annulus
$s\ge\rho$ whenever nonempty. Excluding positive-edit maximizers
would give a strictly positive gap there, without asserting that
an open complement is compact.

One possible concrete proof route is to force a violating pair
of directions in (1) from the two-sided hole concentrations left
by [Focus 2](FOCUS2_CLOSURE.md), or find an admissible improvement
of the history when that test passes. A separate route is to
strengthen the [independent path bound](JOINT_ATTACHMENT.md)
by retaining a joint state for early contacts of two roots.
The exact example there shows why one cannot simply require every
outside gain to have a distinct core death. No implication from
positive triple density alone to failure of (1) has been proved.
