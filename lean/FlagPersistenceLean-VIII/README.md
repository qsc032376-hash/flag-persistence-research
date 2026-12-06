# FlagPersistenceLean — Lean-I/II, Phase XCIV

**Status: source draft, not yet compiled.** The present execution environment
has no Lean, Lake, or Elan executable and cannot resolve github.com. No Lean
kernel result is asserted. All Python finite-model checks were executed here.
The matching Lean and Mathlib version is pinned to v4.24.0. The GitHub Actions
workflow is supplied but has not been run or pushed to a remote.

## Scope

The mathematical target in these files is the prefix-only original-edge
lifetime objective Q, not finite Betti persistence. Start with a triangle-free
prefix H. Each original edge is live until a triangle contains it. A suffix
inserts missing edges. Each time step counts all live original edges. The
connection between this objective and the full persistence conjecture is an
a separate dependency to audit in later modules.

The source uses predicate states E → Prop and a general original-edge index O.
Each death witness is either a singleton or a pair of suffix events. This avoids
committing to a concrete graph-edge encoding before establishing the core
exchange theorem. DeathWitness.lean supplies the graph-to-witness translation
for arbitrary leg maps and an explicit triangle-free hypothesis. The final
connection to Mathlib SimpleGraph and an actual complete permutation is not yet
implemented. The hypotheses are visible in the theorem signatures.

## Modules

- Basic.lean: monotonic death and antitonic life.
- DeathWitness.lean: equivalence between completed triangles and residual
  singleton/pair witnesses.
- Dominance.lean: local iff all-context dominance, live-set inclusion,
  sum-of-live-counts exchange over the affected time interval, and a new exact
  residual comparison criterion.
- Algebra.lean: four rational algebra lemmas. The path square identity is
  only the algebraic step of the Hessian repair; it is not a full differentiable
  calculus or Hessian certification. The cleared per-event deficit inequality
  is only the algebraic step of the uniform-lift error proof. The even quartic
  identity is the algebraic step of the second-variation argument.
- FlagPersistence.lean: imports and `#print axioms` for each of 11 theorem drafts.
- audit.py: independent finite check; standard library only.
- verification.txt: actual output, not a simulated Lean log.

## New exact residual-neighborhood criterion (mathematical proof)

Fix an inserted state S, a live original edge o, and remaining suffix events
f and g. Define K_o = {b : o is dead after S+b}. For an event f not in K_o,
define N_o(f) = {b outside K_o, f, g : o dies after S+f+b}.

The per-original-edge condition that f is no more destructive than g in every
context excluding f and g is equivalent to:

1. if g is in K_o, the condition holds;
2. if f is in K_o but g is not, it fails;
3. otherwise, N_o(f) is a subset of N_o(g).

Already-dead original edges impose no restrictions. If b is in K_o, inserting
b alone kills o, so the comparison of S+f+b and S+g+b is automatic by monotonicity.
For other b it is exactly the neighborhood inclusion. The two-edge witness
lemma then upgrades the singleton-context comparisons to all future contexts.
Necessity follows by testing the empty context and singleton contexts.

Thus the global dominance condition is the conjunction of these local tests
across all live original edges. Residual pair neighborhoods can be represented
by bitsets, and the comparison can be performed without evaluating all future
states. This is an exact test, not a global extremal bound or proof of the
existence of an improving clone. Its Lean source uses the equivalent residual
local-comparison formulation; the bitset implementation is Python only.

The independent audit enumerates all 1,024 families of size-one and size-two
witnesses on four suffix events. For each family and every inserted subset,
it checks every ordered remaining pair and every allowed future context. It
also checks transitivity and the score of every remaining permutation with the
less safe event first whenever dominance holds. The rational algebra test checks
the per-event deficit for all 0 <= m <= M <= 100 and M > 0. These are finite
model checks, not a proof of arbitrary size or a Lean kernel check.

## Build (network-enabled computer)

Install Elan following https://lean-lang.org/install/ if not installed.
Then from this directory run:

```sh
lake update
lake exe cache get
bash check.sh
python3 audit.py
```

The checker rejects proof placeholders, custom axiom declarations and native
proof shortcuts in these source files, calls `lake build`, and prints theorem
axiom dependencies for review. Inspect lean-axioms.log after a successful run;
normal classical axioms from Lean/Mathlib are not themselves proof gaps.
The first build may reveal elaboration or tactic errors. Fix them rather than
adding placeholders. Do not claim verification until the build succeeds and
its printed dependencies have been reviewed. The Mathlib version was checked
against the upstream v4.24.0 lean-toolchain file. After `lake update`, commit
the generated lake-manifest.json to pin transitive dependencies.

The included .github/workflows/lean.yml uses the official lean-action to install
the pinned toolchain, obtain dependencies, build, and run the audits when the
project is placed in a GitHub repository. No repository has been created or
updated by this work.

## Audit of previous Phase 93 statement

The exact Phase 93 README already restricts negative definiteness to free
simplex coordinates x=(w0,...,w4), w5=1-sum(x). The earlier chat abbreviated
that to a negative full Hessian; the abbreviation is false for positive
quartic homogeneous G, since w^T Hess G w = 12 G(w) > 0. The correct target
is the projected Hessian T^T Hess G T, with columns e_i-e_5. This correction
concerns the chat formulation, not a demonstrated flaw in the Phase 93 interval
certificate. The certificate is not recompiled or formally checked here.

## Next mathematical targets (not implemented)

1. Compile and repair the first eleven theorem drafts with no placeholders.
2. Instantiate the leg maps for a finite undirected graph and formalize the
   exact filtration score as a sum over prefix sets of a permutation.
3. Prove dominance is a preorder formally and establish exact DP pruning.
4. Formalize the replication identity, including the same-edge and shared-endpoint
   terms, then the projected Hessian on the simplex.
5. Search for an improving joint schedule/weight move at a genuinely unrestricted
   optimum. The existing counterexamples to whole-block scheduling and to
   universal local ascent remain relevant; formalization does not settle them.

Neither the arbitrary-size selective symmetrization conjecture nor the global
extremal conjecture is solved. No new global numerical bound or coverage rate
is claimed.

# Lean-III continuation (Phase XCIV)

The original Lean-I/II sources are retained. The new modules Replication.lean
and FiniteBlock.lean contain ten theorem drafts (21 total). The replication
lemmas formalize the algebraic aggregation of pair counts, the second
difference, its nonnegativity, and a sufficient two-gain comparison. They do
not yet formalize the graph-to-count-category bijection. The block lemmas
formalize the adjacent exchange identity, local max bounds, the finite sum
bound, row monotonicity, and max subadditivity. They do not yet formalize the
construction of a sorted graph filtration. No Lean compiler is installed:
`build-attempt-III.txt` records the actual failed attempt (exit 127). All
new source is uncompiled, and the axioms audit remains pending.

## Exact multi-class integer replication

Fix a triangle-free base prefix with k>=3 positive-size classes and an order
of all missing interclass blocks. All internal edges are inserted last.
For a missing block ij, write a=w_i, b=w_j, A and B for the number of
original edges killed per newly activated vertex at the respective ends,
and L for the number of original edges surviving the entire block. All
quantities are integers, including A and B, which are sums of other class
sizes. These killed edge types and surviving edge types depend only on the
base order, not positive integer multiplicities. Every original edge dies
by the end of the interclass blocks.

The optimal extra score for the block equals

    I_Z(a,b;A,B) = sum_{i=0}^{a-1} sum_{j=0}^{b-1} max(A*i,B*j).

Proof: use the saturation and single-activation exchange argument from
Phase 89. An original edge killed during this block contributes exactly the
number of earlier events in this block. At a row activation with i rows and
j columns already active, the prior rectangle has ij edges, so the loss
contributes A*i*j to the score. At a column activation the contribution is
B*i*j. The initial edge contributes zero to the killed-edge score. For a
row activation labeled A*i (i=1,...,a-1), j equals one plus the number of
prior column activations; the analogous count holds for each column.
Therefore the sum equals A*choose(a,2)+B*choose(b,2) plus one term for
every pair of row and column labels. That term is the label of the later
activation. The ascending merged order attains the maximum for every pair
simultaneously, even for ties and zero labels. Including the axes in the
double sum yields exactly the stated formula. The term ab*L accounts for
edges not killed in the block. The prefix contributes h(h+1)/2, where h is
the original edge count. Thus the exact optimum within this fixed order is

    Q_Z(w) = h(h+1)/2 + sum_f (a_f*b_f*L_f + I_Z(a_f,b_f;A_f,B_f)).

This is a formula for the fixed interclass-block family, not an unrestricted
suffix optimum. Restricting mass transfers to strictly positive integers
ensures the death-type lists remain unchanged. Zero-size classes require
recomputing them, and two remaining classes require separate treatment of
internal edges. The integer transfer experiment searches all positive-size
two-class reallocations at fixed pair total, for randomly chosen base
orders; it makes no claim that any arbitrary near-extremal order improves.

## Improved finite rounding estimate

The continuous optimal extra is I_R(a,b;A,B) = integral over [0,a]x[0,b]
of max(A*x,B*y). This follows by elementary integration (equivalently the
Phase 92 path formula). Let J=I_R(1,1;A,B). For each unit cell with lower
corner (i,j), monotonicity gives max(A*i,B*j) <= max(A*(i+s),B*(j+t)).
Subadditivity of max gives the upper bound max(A*i,B*j)+max(A*s,B*t).
Integrating and summing the cells proves

    0 <= I_R-I_Z <= ab*J <= ab*(A+B)/2.

In the last step integrate max(A*s,B*t)<=A*s+B*t. For the whole lift with
N=sum w_i, h original edges, and P(w) the unnormalized continuous block
score (prefix h^2/2), this gives

    0 <= P+h/2-Q_Z <= sum_f a_f*b_f*J_f <= N*h/2.

Indeed a*b*(A+B) = b*(a*A)+a*(b*B) <= N*(a*A+b*B).
Every original edge dies exactly once, so the sum of a*A+b*B is h.
Consequently Q_Z >= P-(N-1)h/2. Since h<=N^2/4 by Mantel, the finite
normalized score is at least P/N^4-(N-1)/(8*N^2). This improves the
previous conservative 1/N error estimate for this block construction.
It is a lower approximation guarantee, not a new upper bound on C.

## Independent verification executed in this turn

Run `python3 audit_III.py` (standard library only). It uses subset DP
independent of the explicit sum, exact rational integral comparisons,
actual expanded graph triangle checks, and aggregate clone-count tests.
See verification-III.txt for counts and integer_transfers.csv for all 600
random templates, fixed-order values, and best positive integer transfer.
Among 597 templates admitting nontrivial transfers, 474 improve; the
other 123 do not improve under this particular restricted search. No
claim of a universal improving direction follows. The original global
constant bounds and XCIV/XCV open status are unchanged. No external review
or GitHub update has occurred.

## Lean-IV continuation
See [README-IV.md](README-IV.md) for the new exact order-DP, exchange theorem, neighborhood certificate and refinement experiment.

## Lean-V

See `README-V.md` for the new weight-preserving quantitative refinement and adaptive sampling bounds. Run `python refinement.py` and `python allocation.py` to reproduce exact arithmetic checks. The project now contains 35 named Lean theorem drafts; the compiler is unavailable and `lake build` has not succeeded. The global conjecture remains open.

## Lean-VI continuation

See [README-VI.md](README-VI.md) for nested temporal capacity, multi-stage weighted conflict graphs, and the snapshot error theorem. The new source contains six uncompiled arithmetic lemma drafts; no global extremal proof or kernel certification is claimed.

## Lean-VII continuation
See [README-VII.md](README-VII.md) for the exact full-target macro capacity lifting theorem, robust P5 incompatibility, dense weight witnesses, and general pair repair formula. Run `python macro_capacity.py` and `python dense_macro.py`; Lean remains uncompiled locally.

Lean-VIII: see README-VIII.md for C5 classification and fractional subchain packing. 50 draft theorems, 0 Lean kernel certifications.
