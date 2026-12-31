# H23 · What remains of the zero-defect theorem

**Status.** The zero-defect assertion for unrestricted maximizers
remains **OPEN**. [The deletion theorem](GLOBAL_VARIATIONAL_RIGIDITY.md)
rules out a specified class and a closed cut neighborhood of every
five-class realization for global attainment. For the fixed construction
use [the stronger arbitrary-order result](FIVE_CLASS_THEOREM.md).
Neither result assumes global zero defect.

## Audit of the reduction

Here $W$ is the original graphon of a triangle-free designated
prefix, $h=\int W/2$, $d(x)=\int W(x,y)\,dy$ and $\sigma=h-\int d^2$.
The following use of [the marked compactness and support theorems](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md)
requires the following hypotheses.

1. The state keeps the prefix indicator $p$, birth $b$ and credited
   death $D$ on every pair, and a common prefix threshold $\tau$.
   The birth marginal is uniform on $[0,1]$, $b\le D$, with equality
   off the prefix. Almost surely on each sampled triple there are at
   most two originals and $D_{ij}\le\max(b_{ij},b_{ik},b_{jk})$ for
   each pair. These are closed constraints, using the two closed
   threshold inequalities and atomlessness at $\tau$.
   Compactness is on consistent laws of all finite arrays with
   disjoint-sample independence. This independence is closed and
   holds in limits of finite orders by the vanishing probability of
   collisions. The dissociated exchangeable-array representation is
   the external input allowing vertex types and conditionally independent
   pair marks. The continuous objective is $\mathbb E[p(D-b)]/4$,
   equal to the probability of $p_{12}=1,\ b_{12}<b_{34}<D_{12}$
   divided by four. Prefix pattern convergence specifies graphon
   equivalence by the graphon convergence theorem.
2. Sorting a finite sample by births realizes at least the strict
   successes just counted. An earlier witness would violate a
   sampled triple inequality. The disjoint credit fraction and each
   induced prefix pattern concentrate by counting overlapping tuples.
   Thus the maximum on marked laws equals the asymptotic designated
   optimum $C$, with attainment also for each prescribed prefix
   envelope $V_W$ up to cut equivalence. With any bounded density of
   mean one on the vertex space, sampled null violations remain null
   and disjoint ordered comparisons of the old marks survive. This
   justifies the variational lower competitors even for a restriction
   with zero density outside its support. Vertex colors and their
   private uniform randomizers may be pulled back jointly by coupling
   representatives. No assumption of saturation after reweighting
   is needed.
3. To check binary reduction let $S=1_{W>0}$, $m=\int S$ and
   $\tau=\int W$. Nonnegativity gives triangle-free $S$. Advance
   complement pairs in order of the essential infimum of their
   conditional birth, breaking positive-area ties by an atomless key.
   The conditional triple inequalities hold on the product of the
   three closed conditional supports for almost all type triples, by
   conditional independence and closedness. Hence an original still
   credited at a complement event cannot have a positive-measure
   witness among pairs already advanced up to that event, including
   the whole support. The same complement order with all $S$ original
   therefore covers at least the original complement credits. This
   uses the essential-infimum death rule and the independent atomless
   event rank, as in Theorem 2 of the cited reduction. In units of
   four times the objective, old prefix and inside-support events
   together contribute at most $\tau^2/2+\tau(m-\tau)$, whereas
   designating $S$ gives $m^2/2$ there. Thus
   $V_W\le V_S-(m-\tau)^2/8$. Every globally maximizing prefix
   is binary, and an attaining binary prefix admits a deterministic
   order with uniform ranks by the same construction. This does not
   assert that every maximizing marked order is deterministic.
4. For prescribed mass $a_*$ the discrepancy of a candidate cut $A$
   is $h+a_*(1-a_*)-2\int_{A\times A^c}W$. On a common pullback its
   change is at most $5/2$ times the rectangle cut norm of the
   difference. Infimize over cuts on an atomless extension, then over
   couplings. The extension does not change the infimum since any
   pulled-back cut is represented by its conditional membership
   probability and a private randomizer. Thus $D_*$ is continuous and
   the marked domain $D_*\ge\rho$ is closed. Also $D_*=0$ implies
   cut equivalence to the target biclique by $L^1$ approximation.
   One needs no compactness claim for $D_*>0$.

## The remaining implication

In a binary triangle-free relation with $h>0$, $\sigma$ is one sixth
of the probability of a triple with exactly one original pair.
Equivalently $\sigma/h$ is the edge-average mass outside the disjoint
endpoint neighborhoods. At $\sigma=0$ choose an edge with neighborhoods
partitioning the space into two independent sets, using Fubini and
triangle-freeness. Almost every edge also has this covering property.
Its endpoints lie in opposite parts and each must see almost all of
the opposite part. The first partition guarantees positive degree
almost everywhere by choosing endpoints having null neighborhood
intersection with the set of zero-degree points. Hence the graphon
is a spanning complete biclique. The zero-density law has zero score.

Consequently, if every globally maximizing binary order had
$\sigma=0$, [the restricted optimum and uniqueness](../../BIPARTITE_OPTIMUM.md)
would force $C=B_*$ and $D_*=0$ at every maximizer. On any nonempty
closed annulus $D_*\ge\rho>0$ compact attainment would then yield
a strict gap from $B_*$. Conversely, those annular gaps force every
maximizer to have $D_*=0$ since $C\ge B_*$, hence zero defect.

The missing step is to exclude positive-defect maximizing binary
orders that pass the deletion and [joint root tests](ROOT_STATIONARITY.md).
The deletion test requires an upper on a specific induced subproblem
and enough retained mass. Existence of a large bipartite subgraph
alone does not supply the omission caps or the loss needed in (2)
of the deletion theorem. No sign of the fourth-order form follows
solely from positive defect. The variational tests are necessary
conditions and the argument does not turn failure to find a perturbation
into an upper bound. This audit concerns designated lifetime only.
