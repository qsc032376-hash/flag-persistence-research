# What would finish J1

We seek a uniform annulus gap for the optimized **designated** envelope
$V_W$ at every positive prescribed edit distance $s$. In the
[marked compactification](PROOF_DEPENDENCIES.md) it suffices to
classify all global maximizers, including any ties. A genuinely
fractional designation loses strictly upon saturation. For a binary
maximizer with positive density, $\sigma=0$ gives a complete bipartite
graph on the full space. The biclique profile then forces the optimal
split. It remains to rule out a binary maximizer with $s>0$.

## A sufficient comparison with no insertion times

On a standard atomless extension take an attaining uniform ranking $r$
of the original edges in [the rank theorem](DEATH_RANK_DUAL.md).
Each vertex has last incident rank $T_i$. Sort vertices by $T_i$
and split ties by uniform keys, giving ranks $v_i$. For a nonedge
$e=ij$ put $t_e=\max(T_i,T_j)$ and take $a_e$ to be the essential
supremum of ranks of the two spokes to a common original neighbor,
zero on the empty set. Use unordered pair masses. Put
$$
 L=\int_{e\notin W}\int_{g\in W}
  \big(1_{\max_{i\in e}v_i<\min_{j\in g}v_j}-1_{t_e<r_g}\big)\,dg\,de.
$$
The supply consists of slots $(e,u)$ with $a_e<u<t_e$. Two slots
on $ik,jk$ conflict when $ij$ is original and both values are below
$r_{ij}$. Use triple measure times the two slot coordinates. Let
$\Gamma$ be the maximum available independent mass, understood
as a supremum. Put
$$
 J(s)=\min_{0\le z\le1}\big\{.000272z(2-z)
    -\tfrac12 F''(\alpha_*) (s-.284z)_+^2\big\}.
$$

**Open sufficient lemma.** For each binary globally maximizing
designation with $s>0$, some minimizing death ranking and a choice
of tie keys satisfy $\Gamma<L+J(s)$.

Indeed $V_W=Q_{\rm v}-L+\Gamma$ at that ranking and
$Q_{\rm v}\le B_*-J(s)$ by [ranked stability](SHARP_RANKED.md).
This would contradict $C\ge B_*$. A stronger sufficient statement
is existence of a minimizing ranking with $a_e=t_e$ almost everywhere.
At global attainment this is precisely the structural clean-history
route. Without global attainment [that route fails](COUNTEREXAMPLES.md).
The lemma is a target for a bound on a specific incidence problem.
The identity defining the incidence problem is **not** itself a
strict comparison.

## More focused alternatives

1. **Proper incomplete splits.** The signed correction in the
   completed split comparison is an ordinary bipartite Hall
   deficiency $\delta$. It suffices to price it below
   $D^2/2+H_r+L_r+B_*-F(a)$ in [§3](DEATH_RANK_DUAL.md).
   A different sufficient certificate at a minimizing rank is
   failure of [the augmented matching test](RESERVE.md).
   Global attainment requires this matching test for every minimizing
   rank. Ordinary matching alone does not give the augmented result.
2. **Nonbipartite candidates.** The slot conflicts can contain odd
   cycles. Tests on an actual maximizer include the lower bounds on
   premature contacts in [§3](SIGNED_TIME.md), the
   [cutoff imbalance](RECONSTRUCTION.md), and the common
   [terminal endpoint constraints](ZERO_DEFECT.md). It would suffice
   to force a positive mass of late edges in a forbidden sector, or
   one improving admissible root policy. Current degree averages do
   not force this. Pointwise diagonal slot tests lose information
   even on a bipartite five-interval input.
3. **Focus 2.** The remaining global candidates belong to
   H0L, H1L, L0L or L1L under the extra restrictions of
   [§5](FOCUS2.md). In the last two one needs a low-degree tail
   above .020. In the first two it can be much smaller. A theorem
   on the mean of attachments conditional on the retained split
   and actual contact times would extend the present tests.
   The [witnesses](FOCUS_REALIZATIONS.md) for the old signatures
   are not witnesses for the new remainder.

Closing only these Focus branches would not imply the general
lemma. The E6, edit-box and Focus parameterizations overlap, and
none of the counts in [Results](RESULTS.md) proves exhaustiveness
of all possible maximizing histories on its own.
