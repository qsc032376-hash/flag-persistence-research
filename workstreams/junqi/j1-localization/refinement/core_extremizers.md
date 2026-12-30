# L02 · Tightness tests for removal

All proportions are in whole-graph units. The score condition
here is liminf at least $B_*$ for designated prefixes. The first
three tests fall short independently of the suffix.

1. Take a complete $.3,.7$ biclique, with integer rounding.
   At every requested constant cutoff the larger side has eligible
   vertices. Delete these until neither side is eligible. The
   retained fraction tends to $.3/m$, since the larger side's
   degree stays at $.3$ and the smaller side still has relative
   degree approaching $1-m>m$. Its initial density is $.21$.
   The restricted profile $F(.3)<B_*$ by strict split loss.
2. In an equal five-cycle blow-up on multiples of five every
   degree is $.4$, so nothing is deleted and $r=1$. The terminal
   graph is nonbipartite. The fixed $4/11$ score obstruction
   excludes the benchmark. This shows why the retention inequality
   alone is insufficient.
3. Fix a requested $m$ and start with a balanced complete bipartite
   graph on $\lfloor n\sqrt{(.1997-m/2)/(.25-m/2)}\rfloor$
   vertices. For the staged test instead use
   $\lfloor n\sqrt{152106156168203/495000000000000}\rfloor$.
   Attach one label at a time, alternating sides to keep balance.
   At new size $j$ use exactly $\lfloor m(j/n)j\rfloor$ neighbors
   from the opposite side among the earlier labels, using the
   constant or staged cutoff respectively. There are enough for
   all large $n$. Choose, for example, the earliest available
   labels on that side. The resulting graph is bipartite and
   typically very nonuniform. Reverse admission is a legal deletion
   order and stops at the balanced seed. Its mass attains the
   respective density-only lower bound in the limit because every
   deletion charge errs by less than one edge and the seed saturates
   Mantel asymptotically. The original density tends to $.1997$,
   whose closed low-density score upper is strictly below $B_*$.
   Thus this tests tightness of the counting relaxation only.
4. As a positive control, use complete splits tending to
   $\alpha_*,1-\alpha_*$. No vertex is eligible. The optimal
   complete-bipartite order approaches $B_*$ and retains all
   vertices. Other suffixes need not attain this score.

Inputs are the [staged calculation](CORE_OPTIMIZATION.md),
[fixed-threshold exclusion](../contacts/CORE.md),
[split loss](../../effective-local-radius/SPLIT_CURVATURE.md)
and [restricted construction](../../BIPARTITE_OPTIMUM.md).
