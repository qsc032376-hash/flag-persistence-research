# M50 · Closure audit at the Round VI boundary

Parent [PR 25](https://github.com/qsc032376-hash/flag-persistence-research/pull/25)
at 750a8506cbd45e25c5bf18d7b9d405768274080f.
See [M30](../round-5/PROOF_DEPENDENCIES.md) for the inherited audit.
VERIFIED means the indicated implication was checked mathematically
with the named inputs. External results are named separately.
Replayed arithmetic certifies scalar or finite statements. No entry
denotes Lean acceptance or an independent editorial decision.

## Dependency register

| Step | Status | Input and scope |
|---|---|---|
| A | CONDITIONAL | Standard representation of dissociated exchangeable arrays and graphon sampling and identification, as imported in [the marked reduction](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md) |
| B | VERIFIED | A gives marked attainment and finite approximation, including a prescribed original cut limit |
| C | VERIFIED | B and the conditional support construction give binary extremizers and an attaining deterministic presentation for each binary prefix |
| D | VERIFIED | C and [R5 §§1–3](../round-5/ZERO_DEFECT.md) give atomless aggregate deaths at a binary optimum, strict decrease and the obstruction equality at a global optimum |
| E | VERIFIED | C–D give the [death-rank formula](DEATH_RANK_DUAL.md), with standard weak-star compactness and finite-dimensional separation for its matching interpretation and [the joint reserve test](RESERVE.md) |
| F | VERIFIED | [Biclique optimization](../../BIPARTITE_OPTIMUM.md) and [curvature](../../effective-local-radius/SPLIT_CURVATURE.md) give the unique split and $B_*$ |
| G | CONDITIONAL | [Jin at the strict threshold](../contacts/CORE.md), used only for the minimum-degree alternative in [ranked stability](SHARP_RANKED.md) and claims invoking that argument |
| H | VERIFIED | F and G, the ranked root estimate and telescoping removal give $J(s)$ for any ranked graphon |
| I | VERIFIED | A–C, vertex sampling and the [tie-corrected diagonal](../round-5/PAIR_BOUND.md) give necessary [variation tests](VARIATION.md) and [root policies](ZERO_DEFECT.md) |
| J | OPEN | Every globally attaining binary prefix has a minimizing death ranking with saturated common-neighbor floors, or satisfies the sufficient comparison in [the frontier](J1_FRONTIER_ROUND6.md) |
| K | VERIFIED | For a binary maximizer zero one-edge defect implies a spanning biclique, hence by F the optimal split and $C=B_*$ |
| L | CONDITIONAL | B–K and prescribed-edit continuity would give uniform separation on every closed annulus, pending J or a direct zero-defect proof |
| M | VERIFIED | At fixed limiting **full free graph**, the optimized all-fields comparison uses [transfer](../../TRANSFER.md) and [reverse construction](../../REVERSE_TRANSFER.md) |
| N | INVALID | Using the upper for any smaller designation on an arbitrary Betti continuation, by the [double star](../../BETTI_BRIDGE.md) |
| O | INVALID | Reconstructing an optimal clean order for every fixed prefix, by [strict separation](COUNTEREXAMPLES.md) |
| P | INVALID | Replacing all pair-time consistency by independently chosen slices in E, by [the continuous five-interval example](DEATH_RANK_DUAL.md) |

## Checks on the main arrows

**B.** Include a discrete original flag, birth and credited death in
the compact mark space, with a common original threshold. In the
full clock use uniform birth, death at least birth, equality off the
designation, and the three triangle inequalities bounding death by
the maximum of all three births. The designation is triangle-free.
Allow weak birth inequalities on each side of the threshold.
The uniform marginal resolves threshold ties. Consistency, symmetry,
these closed restrictions and disjoint-sample independence pass to a
diagonal subsequence. Finite sampling without replacement introduces
only a vanishing collision error. The objective is the continuous
expectation of flag times lifetime divided by four. Birth marks alone
would not retain disappearing witnesses.

In the other direction sort a finite sample. Strict successes of
disjoint pairs survive since a conflicting earlier witness would violate
a sampled triple. The independent event rank is uniform and the number
of ordered pairs of undirected edges on four different labels is
$(n)_4/4$. Overlaps cost $O(n^3)$ comparisons, and the variance of
normalized counts tends to zero by disjoint independence. Original
pattern counts converge by the same argument, giving the specified
cut limit. This supplies realization at the level of envelopes. It
does not assert continuity of the actual score on every converging
sequence.

**C–E.** The conditional support argument uses independence on
the three distinct pair coins given vertex types. A closed triple
restriction holds on their support product almost everywhere.
Replace the prefix by its positive support $S$, still triangle-free,
and advance complement births to their conditional infima, breaking
ties on an atomless extension. For an old successful disjoint event
outside the support, a positive-measure earlier witness would contradict
that product constraint. In ordered units $\tau=\int W,m=\int S$,
the old prefix and internal fills supply at most
$\tau^2/2+\tau(m-\tau)$ in fourfold units, replaced by $m^2/2$.
Thus $V_W\le V_S-(m-\tau)^2/8$. In particular for each binary
$W$ the construction at an attaining law yields an attaining
deterministic order on a pullback. For an original its maximal tag
is the essential witness infimum on the suffix clock, where old
births are zero and a full-clock suffix birth $u$ becomes
$(u-\tau)/2$. This order is the input to D. A random private
ordering within a window earns at least the fraction $1/6$ on its
at-risk mass, excluding death atoms. Adjacent windows propagate a
plateau to the start, where cut reconstruction contradicts it at
a global maximum. A strict slack in the obstruction formula on a
positive subrectangle of independent endpoint classes permits an
advance with no old loss. These are the specific R5 inputs in D.
In E an arbitrary trial ranking gives guaranteed credit, and only
attainment plus the continuous death distribution reverses that
inequality. No differentiability of this distribution is assumed.

**F–J.** For complete bicliques the clique capacity envelope and
its realizations reduce optimization to merging the two expansion
sequences with their initial pooled blocks. This establishes $F$
and supplies ranked schedules. The strict aspect estimate used here
is the quotient bound in the split proof. The $4/11$ graph theorem
in G is invoked after sampling with a strictly larger minimum
degree. No statement at equality in that theorem is needed.
A root-normalized degree bound in H does not imply that same bound
for arbitrary-order root credits. The variation tests in I are
computed with the actual conditional contact and death laws, keeping
half of common time atoms in the diagonal price. The derivative of
the aggregate death measure prices only its absolutely continuous
part in [the local tests](VARIATION_LOCAL.md).
[The window argument](SINGULAR_CLOCK.md) uses D and the perturbation
proof of (5) there. It obtains different inequalities on the whole
measure by taking common weak-star limits, including on singular times. Neither these
requirements nor the three-set Hessian test proves J.

**K–L.** In a triangle-free sample the one-edge probability is
$6(h-\int f^2)$. At positive density and zero defect almost every
original has disjoint neighborhoods covering the space. Take one
typical such edge. Its two independent neighborhoods partition the
vertices, and typical endpoints have no incidence to a positive
measure of isolates by Fubini. Thus degrees are positive almost
everywhere. For almost every edge the same cover property forces
both endpoints to see the entire opposite part, giving completeness.
The empty graph has value zero. Since $C\ge B_*$, F identifies the
split. Conversely, the proposed J would imply zero defect via H
and E, and zero defect at every maximizer implies J by the complete
schedules. Proving the scalar supremum equality alone need not prove
this characterization.

At target size $\alpha_*$, edit equals $h+\alpha_*(1-\alpha_*)$
minus twice the best target crossing mass. On a coupling, discrepancy
varies by at most $5/2$ times the rectangle cut norm, also for
fractional selections by layer cake. Pulling back both ways and
taking infima gives continuity. Zero distance gives cut equivalence
to the target by the edit couplings. Thus the nonempty marked
annulus $s\ge\rho>0$ is compact and would have a maximum strictly
below $B_*$ if every maximizer had zero defect. Conversely all
such gaps force the characterization. This checks the quantifiers,
including the need to exclude ties at positive edit.

**M–N.** Free edges may be stably moved to the front. The rank
comparison with representative blow-ups applies to that full free
graph uniformly over fields. In the reverse direction helper vertices
force later insertions to produce triangles without prematurely
witnessing adjacent original types. The helper fraction and normalized
rank errors vanish in the growing-template limit. These two optimized
envelopes do not transfer restrictions on a particular chronological
order. No new bound in this round requires a Betti reduction.

## Independent numerical branches

* [History price](E6_PRICE.md) uses [the edge price](../../e6-chain/EDGE_PRICE.md),
  [ordinary logarithmic supports](../../e6-chain/levels/README.md) and
  [the earlier small-density range](../round-4/DEGREE_HISTORY.md).
  The ordinary rows use $c_{ij}=1$ so the ordinary proof needs only
  $a_j\ge2/7$. The $1/3$ condition in Levels belongs to its different
  late-row support. During review the interpolation sign was corrected
  to $p=A+C/H$, convex. The proof and final script bound it above by
  the chord. No sign change in a test margin was needed.
* [E6 and first overlay](GLOBAL_RECERTIFICATION.md) use this bound and
  [three-label pricing](../round-5/INDEPENDENT_PRICING.md). The
  [endpoint dual](ENDPOINT_DUAL.md) uses those results and F. Its
  algebraic checks are independent of a linear programming solver.
  Completeness of the *original outer cover* remains conditional on
  the inherited localization inputs. Each new sufficient domain is
  proved on its stated inputs without assuming that cover is sharp.
* [Focus tests](FOCUS2.md) use R5's [low-tail](../round-5/LOW_TAILS.md),
  [signed clock](../round-5/EXTREME_LOW_ROW.md),
  [multi-root](../round-5/MULTIROOT_ATTACHMENT.md) and
  [deletion](../round-5/UNIFORM_DELETION.md) arguments with the
  [original cell proof](../round-4/SEVEN_REGION_CLOCKS.md).
  The retained coloring is an extra mark, with all clocks running
  on one history. The numerical grids bound continuous cells only
  through those analytical comparison results.
* [Replay](replay.py) reruns the eight R5 entry points and all R6
  readers, including negative controls. It checks endpoints, arithmetic
  and ledgers. It cannot check the continuous proofs or the external
  representation and graph theorems.
