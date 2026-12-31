# H34, H36 and H38 · A matching oracle for moving a block of deaths

In the setting of [H38 §§3–4](RANK7.md) take a descending window
of mass $m$ after $P$. Assume the **originals of this window**
are properly two-colored by a fixed cut. This holds throughout
a proper split, and on all windows in the common terminal
segment of [H36](ODD7.md) under its global hypotheses. For instance
at $h\ge.24007$ use any subwindow of the last .0328 original
mass, irrespective of earlier odd cycles.

At a joint optimum let the prices in the window have range
$(u,u+m)$, ignoring boundary levels. The upper end may be $h$.
The already covered events are $N(P)=\{p>u+m\}$ by H38.
For **any** measurable original subset $Y$ in the window do the
following on the old labeled graph, with no change to $p$.

1. For each $g\in Y$ and each third label list the eligible legs
   ($p_e\ge r_g$). Ignore a list containing an already covered
   event. Remaining lists have one or two entries in the new
   event set $Z=\{u<p<u+m\}$ up to null incidences.
2. Let $D_Y$ be the positive-density event support of singleton
   lists. Remove all lists hitting this set. Each remaining list
   is an edge between an internal and a crossing event in
   $Z\setminus D_Y$. Indeed the original crosses the cut.
3. Let $M_Y$ be the supremum mass of matching densities on this
   last incidence measure, with marginals bounded by the event
   measures. Put $A(Y)=|D_Y|+M_Y$.

This is a matching on **events**. It differs from the [slot
matching](ODD7.md) used to finish prices with fixed ranks.
Unions of incidence supports, including obligations at common
endpoints, are taken before charging them.

**Theorem.** With the coverage curve $b_P$ and weights $w$ of H38,
$$
 \int_Y w(x(g))\,dg\le A(Y),\qquad
 A(S_x^P)=b_P(x),\qquad
 \min_Y[A(Y)-t|Y|]=\min_{0\le x\le m}[b_P(x)-tx]\quad(t\ge0).
$$
Any minimizing $Y$ in the last identity can be moved stably to
the front of this window, retaining the optimum after repricing.
This also gives a class of exact tests for changes of $\Gamma$
by [H38 (7)](RANK7.md). We make no submodularity assumption
about $A$.

**Proof.** For any compatible assignment its event neighborhood
of $Y$ outside $N(P)$ contains $D_Y$ and covers almost all
remaining lists. Conversely include $D_Y$ and a minimum cover
of the last lists. This costs $A(Y)$ and exists by the
[measurable bipartite proof](../round-6/DEATH_RANK_DUAL.md),
as the incidence marginals are absolutely continuous relative
to event mass. For each ignored list choose an already covered
leg. For the others choose an eligible leg in this cover including
$D_Y$, resolving two choices in a fixed measurable order. Keep
the assignment outside $Y$. Hence $A(Y)$ equals the **minimum**
of $d_1(Y)$ over assignments. Now apply H38 (8) to this assignment.
All assignments have the same values on prefixes. H38 (5) for
each assignment thus proves the tilted equality. For a minimizing
set choose its own attaining assignment and apply the stable
exchange theorem to it. All reassigned constraints use the same
original price system before the single change of order. Neither
of the two matching costs can be added as an extra loss to the other.

## A finite negative control for adjacent swaps

Take originals $(01,02,03,14)$ and descending order as listed,
with ranks $4,3,2,1$. The cheapest prices in lexicographic nonedge
order are attained by $(4,4,4,3,0,0)$. At this trial rank all
three adjacent swaps, even after exact reoptimization of prices,
have cost at least 15, the old total. In the window after $01$
the successive additional coverage counts are $0,1,1,1$ including
the initial zero. The convex envelope has slope $1/3$. Yet $14$
by itself adds **nothing**. Its three obligations can all go
to events already covered by $01$. Moving it just after $01$
lowers the price sum to 14. The [integer check](terminal7.py)
also verifies the direct cover formula on every subset of every
window of each optimal price and order pair on this input.

This is a finite test of a trial ranking. It does not claim the
old ranks are exact chronological deaths after sorting, or that
an adjacent local minimum of a graphon must behave in this way.
