# From binary comparisons to weighted attachments and finite upper bounds

This note concerns designated originals only, in the convention of
[the transfer note](../../TRANSFER.md). It applies the score
inequalities of [H45](COMPLETION9.md) and [H44](HALL9.md)
beyond their binary proofs. The Hall quantities themselves retain
their binary hypotheses.

## Block lifting

For a triangle-free $n$-vertex prefix $H$, give each vertex an
independent part of measure $1/n$ and every old pair its whole
rectangle. Denote the resulting binary kernel by $W_H$. With
$h_n=|E(H)|/n^2$ we have
$$
 \frac{Q^*(H)}{n^4}-\frac{h_n}{2n^2}\le V_{W_H}.             \tag{1}
$$
Use any finite order. In a sequence of uniform blow-ups take the
pair blocks in this order, breaking ties within each block, and
leave pairs within parts until the end. Each prefix is
triangle-free. After any old suffix event at which an original
still lives, its entire rectangle survives the corresponding
block. A witness would project to an old witness, since within-part
pairs are still absent. This even counts comparisons whose old
pair labels meet. The prefix credit tends to $h_n^2/2$ and the
normalized suffix subtotal is at least the old one. The removed
term in (1) is exactly the difference between finite post-insertion
prefix credit and $h_n^2/2$. Use the [envelope characterization](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md)
and optimize the initial finite order.

Thus any proved upper in this round on $V_{W_H}$ gives the
corresponding finite upper with the displayed correction, whenever
the hypothesis holds on the step kernel. For example, internal
masses count no within-part original, and cuts given by whole
vertex parts use the original vertex proportions. This statement
does not transfer stationarity or Hall ranks from one model to
another.

## The exterior may be fractional

Take any triangle-free graphon with an actual complete induced
$A,B$ core as in H45, allowing weighted exterior originals.
Use integrated degrees for $d_z$ and weighted masses for $I,P,P_B$.
Then the H45 upper (1) and the order-free upper obtained from
(6) by omitting $J,L_0,\Xi,C_{EE}$ still hold. In the proper
case the H44 score upper and the two-sided score estimates (3)–(5)
also hold whenever their inputs apply. In particular the allowed
thin rectangle need not be spatially regular.

To prove the upper, sample a marked history as in the marked
reduction, including the cut on a common pullback. We may take
histories tending to $V_W$. With probability tending to one,
the three part proportions converge to the specified masses,
all exterior edge masses converge, and the disjoint comparisons
give the marked score up to a vanishing error. These follow from
independence on disjoint labels. The induced core is exact and the
sample is triangle-free almost surely. Exterior degrees to each
core part in units of $n$ are within $o(1)$ of their conditional
means simultaneously with high probability. Indeed, conditional
on one vertex type the other labels and pair draws give independent
bounded summands. Hoeffding's inequality and a union bound suffice
even with tolerance $n^{-1/4}$. Choose deterministic good samples.

Give each old vertex in a part of desired mass $m$ and size $N_m$
weight $m/N_m$. These probabilities differ from the uniform ones
by $o(1)$ in total variation, so every four-label subtotal changes
by $o(1)$ in absolute value, independently of the order. Use the
same block lift with these probabilities, approximating proportions
by clone counts tending to their desired ratios for each fixed
sample. Its binary kernel therefore admits score at least the
marked score minus $o(1)$. The three part masses now hold exactly.
Each exterior core degree satisfies its cap up to $o(1)$
uniformly. Remove excess spokes, deleting whole old pair blocks
until each offending exterior part meets its cap. Overshoot per
vertex is at most the largest core part weight, which tends to
zero. This changes total original mass by $o(1)$.

Move those discarded blocks just after the new prefix. The old
suffix sees exactly the same graph, all remaining originals survive
the discarded blocks, and the lost score is at most half the
discarded mass as in [R8](../round-8/HOLES8_REPAIR.md).
Apply (6) on this binary instance, dropping order-dependent terms,
then pass to the limit. In particular one should impose any extra
bound such as $P\le.025e$ only **after** passing to the limit.
No continuity of individual death times is needed.

For the H44 lower bound take samples of the original kernel with
the sets $A,E,B,Z$ marked. Their prefix laws converge to the given
one, and their part masses converge. The construction in H44 (3)
uses only containment of all spokes in $E\times Z$. Sorting by
the ideal complete activation order with independent ranks inside
the specified groups gives the same lower integral by disjoint
sampling. Taking the envelope proves the weighted lower bound.
The rank-specific consequences of the equality (2) in H44 are
still stated only for binary inputs.
