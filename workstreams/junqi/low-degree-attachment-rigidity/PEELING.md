# Removing the genuinely lossy roots

**PROVED — ANALYTICAL REDUCTION.** Fix $0<\tau<1/100$. For every triangle-free near-biclique prefix at the prescribed optimal aspect, the construction below leaves only exceptional vertices whose original neighborhoods on the smaller core side have a **fixed deficiency** and whose original neighborhoods on the larger side tend uniformly to zero. The retained core is genuinely bipartite and admits a fixed small bound on all its missing marginal degrees. The comparison accounts for the actual order and all adjacencies among excised vertices. It is independent of the ratio of exceptional mass to the ordinary core omissions.

Use unit whole-graph mass, $D=D_*$ the actual optimal-size edit, and $\Delta=D+n^{-1/2}$ in a finite graph. In a continuum law take $\Delta=D$. Write $z=\Omega(\sqrt{\Delta})$ for the [centered one-root modulus](LOW_DEGREE_DECOMPOSITION.md). Along $\Delta\to0$ take
$$
                    h=\max(\sqrt{\Delta},\sqrt z).
$$
It suffices that $h\to0,\ D=o(h),\ z=o(h)$. The computations below are along every such sequence, with $\tau$ fixed before the limit. Equivalently, their uniformity radii may depend on $\tau$.

## A core with a common marginal cap

Take a minimizing optimal-size cut $A,B$, $A$ smaller. Mark every vertex whose original missing opposite degree exceeds $\tau$. Its mass $m$ is at most $2D/\tau$, since every missing cross is counted twice in the degree sum. Retain first $A_0,B_0$, the unmarked vertices on each side. Each row of $A_0$ misses at most $\tau$ in $B_0$ and each column of $B_0$ misses at most $\tau$ in $A_0$. Both sides have mass greater than $.4$ for small $\Delta$. Two vertices on the same retained side share an original opposite neighbor, so these two classes are independent.

For every marked vertex, test its missing mass on each **original unmarked** class. If it misses at most $\tau$ on $B_0$, assign it to the retained smaller side. If it misses at most $\tau$ on $A_0$, assign it to the retained larger side. It cannot pass both tests. Indeed any neighbor it would have in $A_0$ has at least $|B_0|-\tau$ neighbors in $B_0$, and therefore has a common $B_0$ neighbor with the vertex, contradicting triangle-freeness. A pair of newly assigned vertices on the same side also shares a neighbor in the unmarked opposite class. The expanded classes $A_C,B_C$ consequently form an induced bipartite core $C$. Each vertex misses at most $\tau+m$ in its new opposite class. In core units this is at most $(\tau+m)/(1-m)\le2\tau$ eventually. Its aspect tends to $\alpha_*$ and its total omissions tend to zero. In particular a choice of small cap on the ordinary chronology can be built into this construction.

Write $E$ for the remaining marked vertices, of mass at most $m$. Every $v\in E$ misses **more than $\tau$ on each** of $A_C,B_C$, witnessed by the original unmarked subsets. This holds even when $v$ has positive original neighborhoods on both sides. Its two core-neighborhood masses have product at most the core cross-omission mass, by triangle-freeness. The separate statements proved here give cap $2\tau$ and margin $\tau$, not independently selectable bounds. A subsequent chronological lemma must allow these simultaneous values or justify any further trimming it needs.

## Peeling and reattachment

Let $T\subset E$ be the roots with $\deg_{B_C}(v)>h$ in whole-graph units. Write $t=|T|$ in those units, $J=H-T$, $U=1-t$. Its core is $C$ and its outstanding root set is $F=E\setminus T$. In $C$ units every root of $F$ has original degree at most $h/|C|=o(1)$ into $B_C$, and misses at least $\tau/|C|\ge\tau$ on $A_C$. In particular its total core degree is at most $|A_C|/|C|-\tau+o(1)$ in core units. There is no restriction on adjacencies in $F$ or between $F$ and $T$. Whenever $F$ is nonempty its mass still tends to zero.

For reattaching $T$ to $J$ use the cut
$$
                       A_J=A_C,\qquad B_J=B_C\cup F .
$$
This auxiliary choice need not minimize the score or edit. Its aspect in $J$ units is $\xi=|A_C|/U=\alpha_*+O_\tau(D+1/n)$. Its discrepancies are $O_\tau(D)$, including internal originals: relabeling or discarding marked vertices touches at most $O(m)$ pair mass and every nonmarked discrepancy already occurred on the initial cut. The quantity $1/|V(J)|$ in finite counts, the core edit and aspect error in $J$ units, and $t$ are all below $\sqrt{\Delta}$ eventually. Thus the centered comparison for reattachment uses remainder at most $z$, even if $T$ consists of a single vertex. This step uses the nearly-bipartite-core version of the comparison because $J$ may have internal originals. [Finite projection theorem](../second-order-rigidity/MINIMUM_TOTAL_DEGREE.md)

Every peeled root has larger-side degree (in $J$ units) between $h$ and $|B_J|/U-\tau/U$. The lower bound keeps its tested neighbors in $B_C$. The upper bound keeps its missing subset of $B_C$, irrespective of its possible neighbors in $F$. For small $\Delta$ the upper endpoint is at most $b_*-\tau/2$, so clipping at $b_*$ is immaterial. Its one-root loss is at least
$$
          \min\{h/100,(\tau/2)^3/6\}\ge h/100
$$
eventually. The first bound uses the certified linear lower bound for the polynomial branch of the one-root loss. Consequently for $t>0$
$$
 B_*-q(H)\ \ge\ U^4[B_*-q(J)]
      +B_*(6t^2-8t^3+3t^4)+tU^3(h/100-z)
 \ \ge\ U^4[B_*-q(J)]+th/400 .                                \tag{K1}
$$
For $t=0$ this is equality without the last term. Because $t\le2D/\tau=o(h)$, the last term dominates $t^2$ whenever $t>0$ along this sequence. No vertex is peeled by a static edit estimate: the gain comes from the root's observed missing and present larger-side neighborhoods in a chronology near the complete maximizing face.

## Exact handoff to the partial-root estimate

Let $D_J^*$ denote the optimal-size edit in $J$ units. One has
$$
                         D\le U^2 D_J^*+t .                       \tag{K2}
$$
Extend the minimizing cut of $J$ to the required size, assigning exactly $\lfloor\alpha_* n\rfloor-\lfloor\alpha_*|V(J)|\rfloor$ peeled vertices to the smaller side. All additional disagreements touch $T$. Conversely $D_J^*=O_\tau(D+1/n)$ by the displayed auxiliary cut and size correction. If a residual theorem proves $B_*-q(J)\ge c_\tau(D_J^*)^2$ uniformly here, then (K1)–(K2) imply
$$
                   B_*-q(H)\ge \tfrac12\min(c_\tau,1)D^2
$$
eventually, up to the propagated finite-size error of the residual theorem. Indeed $th/400\ge t^2$ eventually and $(U^2D_J^*+t)^2\le2[U^4(D_J^*)^2+t^2]$. It suffices as well to bound in $J$ units the sum of squared core omission mass, squared completed aspect error $(\xi-\alpha_*)^2$, and squared mass of $F$: completing the crossing core, assigning $F$ to the larger side, and correcting the size has cost at most the sum of those three unsquared quantities plus $1/|V(J)|$. For a qualitative residual theorem, $q(J)<B_*$ at positive $D_J^*$ and $q(J)\le B_*$ at $D_J^*=0$ likewise suffice. A peeled vertex gives strictness in (K1); if there are none, use the residual theorem directly. No ratio of mean core omissions to the squared mass of $F$ follows from this peeling step.
