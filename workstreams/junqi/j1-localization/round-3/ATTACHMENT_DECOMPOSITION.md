# H16, L11–L12 · A partition of the score

Use a finite simple graph with a triangle-free designated original set $H$.
All original edges precede all other pairs. At the step inserting $d$,
the tested edge $g$ earns one if it is an original already present and
in no triangle **after** this step. Include $d=g$. Divide by $n^4$.
A complete order suffices for upper bounds since appending steps never
lowers the total. None of the attachment statements identifies this
score with an arbitrary Betti continuation.

Fix **one** partition $C,E$ into retained and external labels with masses
$c,e$ relative to $n$. Restriction to $C$ keeps the induced order.
Let $K_d$ be the set of original core edges alive in this restriction
after a core step $d$. For each $z\in E$ let $P_z(d)$ be its contacts
in $C$ by that step, including original contacts. Write $[P]^2$ for
the unordered pairs in $P$. In count units put
$$
 L_d=\left|K_d\cap\bigcup_{z\in E}[P_z(d)]^2\right|.
$$
A successful wholly retained comparison in the full order always
succeeds in the restriction. The displayed union is exactly the set
that succeeds there and fails in the full order, since a new witness
must lie outside. Thus
$$
 q=c^4Q_C+J-L,\qquad
 c^4Q_C=n^{-4}\sum_{d\subset C}|K_d|,\qquad
 L=n^{-4}\sum_{d\subset C}L_d .
$$
Use zero for an empty core. Here $J$ counts full successes where at
least one label is external, in the same normalization. This is an
exact equality even with label repetitions. If $e=0$ then $J=L=0$.

Partition $J$ first by the number $r=1,2,3,4$ of **distinct** external
labels in $g\cup d$, next by the number $i=0,1,2$ of external endpoints
of $g$, then by the number $j=0,1,2$ of external endpoints of $d$,
then by $d\in H$ or $d\notin H$. These four indices give disjoint and
exhaustive cells. In particular an external original earning at an
external insertion is counted only once. At $r=1$, $z$ the unique
external label, the possible $(i,j)$ are

* $(0,1)$, a core original earning on a contact of $z$,
* $(1,0)$, an original spoke of $z$ earning on a core step,
* $(1,1)$, a spoke earning on a contact of the same $z$.

Original-prefix steps contribute exactly $|H|(|H|+1)/2$ in total.
For estimates one may put the retained originals first, leaving their
relative order and **all suffix steps** intact. This preserves $Q_C,J,L$
separately. In fact no prefix step creates a triangle, the core-only
prefix total is fixed, and the full post-prefix graph is unchanged.
This justifies counting prefix contributions to the first two cells
in the first cell alone after rearrangement.

For asymptotic estimates retain comparisons on four distinct labels.
There are at most $\binom n3+\binom n2$ additional successes in total.
On any triple only the second edge can credit another edge of that
triple. The third edge closes it. These errors need not be paid in
the exact recursion of [H16](JOINT_ATTACHMENT.md) for $r=1$.

All continuous assertions about marked limits here use the sampling
direction of [graph-limit reduction, Theorem 1](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md).
Retain vertex marks for the indicated classes. Conditional independence
and bounded disjoint-comparison averages give finite realizations with
score at least the admissible marked value up to vanishing error,
and with converging class masses and fixed subgraph frequencies.
In using an upper bound on the total, no convergence of separate
positive and negative witness counts is required. In using an upper
bound on $J-L$ alone for a limit of finite histories, take a common
subsequence for the full and restricted scores and the structural data.
One should not subtract a lower sampling bound for a retained score
from a lower sampling bound for the full score.
