# A3.1 / A3.7 independent dependency audit: the fixed free-graph limit and marked envelope

Source: PR #40 head **4137a1fc5486cf01bda590045f4d826b36c94152**.
This is an independent dependency review, not another member's reciprocal
review. The pinned sources are
[A1.6](../../../../sicheng/paper-a/a1/A1_6.md),
[A2.7](../../../../sicheng/paper-a/a2/A2_7.md),
[GRAPH_LIMIT_REDUCTION](../../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md),
[TRANSFER](../../../TRANSFER.md),
[REVERSE_TRANSFER](../../../REVERSE_TRANSFER.md),
and the earlier [fractional audit](../A3_FRACTIONAL_AUDIT.md).
The binary local analytic comparison is separately assembled in
[A3_SYNTHESIS](../A3_SYNTHESIS.md).

**Verdict.** No substantive logical error found in A1.6 I, its
finite annulus/diagonal passage conditional on the sharp A3 input,
or A2.7's marked upper and chosen recovery, exact finite lift, and
fixed-support identity. The exact field-independent pivot is
spelled out below. The chosen recovering binary approximation
and actual prescribed-cut continuity are sufficient to transfer the
binary sharp local modulus to fractional graphons without weakening
its coefficient. This review accepts the explicitly imported
exchangeable-array representation, graphon compactness/identification
and common-coupling theorems as mathematical dependencies, not as
results of the finite replay.

No assertion of unrestricted \(C=B_*\), exact endpoint coefficient on
a fixed positive-radius ball, or a finite simultaneous shrinking-edit
rate is made. The full free graph (all edge births that create no
triangle) cannot be replaced by an arbitrary smaller designated
triangle-free prefix in A1.6 I. A2.7 by itself is about the latter
designated lifetime envelope.

## 1. A1.6 I upper: normal sorting and a genuinely field-independent minor

### 1.1 Stable normal sorting

Let \(G_i\) denote the installed graph, and let an edge be free
if at its birth it creates no triangle. All free edges together
form a triangle-free graph \(H_f\): in any putative triangle its
last edge is a triangle creator.

Consider two consecutive edges, the first a creator, the second
free in the original order. Swap them. The former free edge is
still free since it is inserted into a smaller graph. The creator
keeps its already existing witness, since its two witness legs
were installed before either edge. Every other free/creator
status is unchanged: the state after both insertions is identical.
This verifies preservation of the *full* free graph, not merely
of a chosen initial subset. Stable sorting of such adjacent
inversions yields the desired normal order.

The intermediate Betti number can only increase, on every
coefficient field. A free edge creates no new triangle or
higher clique containing it; it either reduces the number of
components by one or increases the graph cycle rank by one.
Thus it cannot lower \(\beta_1\). A creator connects already
connected endpoints, increasing graph cycle rank by one.
It adds at least one boundary column with coefficient \(+1\)
or \(-1\) at the new edge coordinate, where every older
triangle-boundary vector vanishes. Boundary rank therefore
increases by at least one, also in characteristic two.
Hence a creator cannot raise \(\beta_1\). The old intermediate
state follows a creator and the swapped state follows a free
edge from the same starting graph. All later states are
identical; the inequality of total persistence is uniform
over fields.

### 1.2 Outside-edge elimination with an integer unit minor

Fix one step after normal sorting, with inserted pair \(f\).
Choose \(S\) of size \(k-2\) containing both endpoints of \(f\),
where \(4\le k\le n\). Write \(a_i\) for the number of present
edges intersecting \(S\), and \(U_i\) for the number of present
original/free edges completely outside \(S\) having no common
neighbor in \(S\) at this step.

Project the full triangle-boundary columns to coordinates of
present edges completely outside \(S\). Partition these outside
rows as follows.

1. Each outside edge with a witness in \(S\) selects one
   triangle through such a witness. Its projected column
   has precisely one nonzero coordinate, \(\pm1\), on its
   own outside row.
2. For each remaining outside **suffix** edge select its
   actual birth triangle in the same normal order.
   Since this edge has no witness in \(S\) in the current
   (larger) graph, its birth witness must also be outside
   \(S\). The other two edges of the selected triangle
   were born strictly earlier.
3. The only unselected outside rows are the \(U_i\)
   original rows without a witness in \(S\).

All selected columns are distinct. Two columns of the first
kind have different unique outside rows; a triangle of the
second kind has no vertex in \(S\), so it cannot be a
first-kind column. Two selected birth triangles of the second
kind cannot coincide because the last edge of a triangle
has a unique birth index.

Order selected rows and their paired columns by putting the
first kind first (any internal order) and the second kind
in increasing actual birth order. The integer submatrix has
block form
\[
 \begin{pmatrix}
    D& *\\ 0&T
 \end{pmatrix},
\]
where \(D\) is diagonal with entries \(\pm1\), and \(T\)
is upper triangular with entries \(\pm1\) on the diagonal.
In the lower-right block, any other selected suffix row
of a chosen birth triangle has strictly earlier birth;
unselected rows have simply been omitted. First-kind
columns have zero lower-left block. The determinant is
\(\pm1\) including the empty minor convention. This gives
the same lower bound on rank over **every** coefficient
field without an independent rank computation in each field:
\[
 \operatorname{rank}\partial_2(G_i)
    \ge |E(G_i)\setminus\{\text{edges meeting }S\}|-U_i .
\]
Projecting rows cannot increase rank, so this is a lower
bound on the full triangle-boundary rank. By graph incidence
rank \(n-c(G_i)\),
\[
 \beta_1(G_i)
 \le a_i+U_i-n+c(G_i)\le n(k-2)+U_i .
 \tag{DA.1}
\]
Higher clique boundaries do not alter this \(H_1\) formula.
There is no assumption on torsion, arbitrary fields, or
actual survival of a suffix edge after its birth.

This is the elementary algebra behind A1.6's projected unit
columns, with the order of eliminating rows made explicit.
In particular, one does not need a triangle creator's
witness to be outside \(S\) when that edge was already
eliminated by a witness in \(S\).

### 1.3 Sampling identity and limit

For fixed \(f\) and earlier original \(e\) disjoint from \(f\),
the other \(k-4\) labels in \(S\) are drawn uniformly from
the \(n-2\) labels outside \(f\). The probability they
avoid both endpoints of \(e\) is exactly
\[
 \lambda=\frac{\binom{n-4}{k-4}}{\binom{n-2}{k-4}}
 =\frac{\binom{n-k+2}{2}}{\binom{n-2}{2}} .
\]
This also covers \(k=4\) and \(k=n\).
Conditional on avoidance, adding both endpoints of \(e\)
to \(S\) gives exactly a uniform \(k\)-sample \(T\) containing
the four labels of \(e,f\). The event of having no witness
in \(S\) is the survival of \(e\) just after \(f\) in the
induced order on \(T\), since the eligible third labels of
\(T\) are precisely \(S\). The induced restriction of the
normal order is an order through the triangle-free designated
prefix \(H_f[T]\), regardless of whether some induced suffix
edges become free. Every successful ordered disjoint pair
\((e,f)\) supplies a different credit in that order.

An unconditional uniform \(T\) includes the four fixed labels
with probability \(\binom{k}{4}/\binom{n}{4}\).
Taking expectations and summing (DA.1) over \(N=\binom n2\)
steps therefore gives precisely
\[
 P_{\mathbb F}(\pi)\le N n(k-2)+
       \lambda\frac{\binom n4}{\binom k4}
                  \mathbb E Q^*(H_f[T]).
 \tag{DA.2}
\]
Incident comparisons were not identified with disjoint ones:
they are simply unused in this upper after the outside-row
projection, and all actual successful disjoint comparisons
are bounded by the full induced designated score.

Take \(k=\lfloor\sqrt n\rfloor\) eventually at least four.
Then \(N n(k-2)/n^4\to0\) and
\(k^4\binom n4/(n^4\binom k4)\to1\); \(0\le\lambda\le1\).
For each fixed pattern of \(b\) vertices the empirical
injective induced frequency in \(H_f[T]\) has old expectation.
Two ordered tests can overlap in \(T\) with probability at
most \(b^2/k\); the independent tests on \(H_f\) can overlap
with probability at most \(b^2/n\). Conditional on
nonoverlap in either experiment the ordered distinct-label
law is the same. For bounded indicator pattern tests this
gives the variance bound used by A1.6.
The standard graphon compactness and identification by these
patterns imply cut convergence in probability when the old
free graphons tend to \(W\): outside a fixed cut ball,
finite pattern tests suffice by compactness.

A2.7 (1) implies a uniform upper \(V_W+\eta\) for normalized
\(Q^*\) of all sufficiently large triangle-free finite
graphs in a sufficiently small cut neighborhood of \(W\).
Otherwise one chooses a sequence of larger and closer
violators, contradicting (1). Apply this bound to the
random induced samples; outside that neighborhood use
the universal boundedness of the normalized score (for
example \(1/4\) suffices). The exceptional probability
goes to zero. Divide (DA.2) by \(n^4\) and let
\(\eta\downarrow0\). The entire estimate is independent
of the field, so it proves the claimed \(\limsup\sup_{\mathbb F}\)
upper, also along subsequences and for fields varying with
\(n\).

## 2. A1.6 I lower: the helper replay creates exactly the intended free graph up to vanishing mass

Choose a realizing sequence of finite templates through a
triangle-free designated graph \(H\) of order \(k\) and
original count \(h\), with actual designated score \(Q\).
A2.5 supplies these templates, not necessarily normal ones
or possessing \(H\) as their full free graph.

The reverse construction uses
\(L=k+\binom{k}{2}-h\) helper labels, independent among
themselves until the end, and ordinary clone classes of
minimum size \(m=\lfloor(n-L)/k\rfloor\ge1\).
Play all template original pair-blocks, then add one helper
incident to each ordinary class and one helper incident to
the union of the two classes of each missing template pair.
The helper neighborhoods are independent with respect to
the old ordinary prefix: within each class there are no
ordinary edges, and a missing pair has no ordinary edges
between its classes. Hence all original ordinary and
initial helper insertions are free.

Now replay the ordinary template suffix pair-blocks.
Each has its missing-pair helper as a shared witness,
including a template suffix edge that was free in the
original template. All within-class ordinary insertions
then have the corresponding single-class helper witness.
After all ordinary pairs are present, any as-yet missing
ordinary-helper edge has a witness at an original ordinary
neighbor of that helper (each helper has a nonempty
neighborhood). Last, every helper-helper insertion has a
shared ordinary witness after completion of all
ordinary-helper contacts. Thus every insertion following
the designated free block is a creator, and the order
really is normal with the specified full free graph.

No initially installed helper can witness an original
ordinary cross-edge: it is not adjacent to both endpoint
classes of a template original. Until the original
template ordinary suffix finishes, there are no
within-class ordinary pairs, so any ordinary triangle
projects to three distinct template classes and to a
template triangle present by the end of the current
pair-block. It follows that every positive original
template credit at a **strictly later** template edge
gives at least \(m^4\) actual live-original credits
against its pair-block. This holds even if the base
template pairs are incident; they still correspond to
distinct clone edge pairs, and the no-witness conclusion
is a statement about the actual graph state. The own
original birth block of each designated pair instead
gives at least \(m^2(m^2+1)/2\) credits on the chosen
\(m\) clones of each class, since the entire free-original
block is triangle-free. Contributions on other clone
edges and initial helpers may be dropped for the lower
bound. Summing gives live-original credits at least
\[
 m^4Q-\frac h2(m^4-m^2).
\]

At any insertion a live original edge is zero in every
triangle-boundary coordinate; the full boundary subspace
has dimension at most the number of nonlive-edge rows.
The graph-incidence rank is at most \(n-1\). Thus over
every field the Betti dimension is at least the
live-original count minus \(n-1\). Sum across all insertions:
\[
 P_{\mathbb F}(\pi_n)\ge
 m^4Q-\frac h2(m^4-m^2)-(n-1)N . \tag{DA.3}
\]
No hypothesis of designated-prefix Betti equality enters
this direct construction.

Choose the largest available size \(k\) of a realizing
increasing template sequence with \(k^3\le n\).
It tends to infinity as \(n\to\infty\), and
\(L=O(k^2)\), \(L/n=O(1/k)\),
\(0\le n-L-km<k\); hence \(km/n\to1\).
Couple the \(m\) selected clones per ordinary class to
the template graphon. On that coupled square of vertex
mass \(km/n\) the full free graph agrees exactly with
the template; arbitrary completion of the remaining
coupled mass costs at most \(1-(km/n)^2\) in ordered
\(L^1\), hence at most that in cut distance.
Template prefix convergence therefore passes to the
full free graph of \(\pi_n\).
After division by \(n^4\), the leading term in
(DA.3) tends to \(V_W\), the template correction
is \(O(k^2m^4/n^4)=O(k^{-2})\), and the incidence
correction is \(O(n^{-1})\). This lower holds on
one common sequence for every field. The forward
upper of §1 proves the requested uniform convergence
over fields. In particular this is equality of the
optimized limiting Betti envelope \(\mathcal P_{\mathbb F}(W)\)
with \(V_W\), not an equality for all extensions of a
fixed designated graph.

## 3. A2.7 marked-law audit

### 3.1 Upper, compactness and chosen recovery

Finite score \(Q_H(\pi)=\sum_{e\in H}(j_e-i_e)\) uses
the half-open lifetime: the birth contributes, while
the first triangle step does not. Hence with one
uniformly sampled unordered edge and birth/death
tags \(b=i_e/N,d=j_e/N\) on originals (and \(d=b\)
on others), its exact normalized score is
\((N/n^2)^2\mathbb E[p(d-b)]\).
No change from post-insertion convention is needed.

Diagonal extraction of the finite joint mark laws
in their compact mark space yields a consistent
exchangeable infinite array; independence on disjoint
sets follows because independently sampled finite label
sets collide with probability \(O(1/n)\).
In the imported Aldous–Hoover representation,
conditioning on the common global variable makes
disjoint copies of any determining block test independent
with the same conditional expectation. Dissociation
forces the variance of that expectation to vanish;
one freezes the global variable simultaneously for a
countable determining family. This retains the whole
finite joint marked law. Conditional on the vertex
types, different unordered pair marks are then independent.
These representation facts concern standard Borel
marks; no independence of incident pairs *without*
conditioning is asserted.

All feasibility inequalities on pairs/triples are
closed except for the threshold equality convention.
The closed implications \(p=1\Rightarrow b\le\tau\),
\(p=0\Rightarrow b\ge\tau\) become the desired strict
classification off \(b=\tau\), which is null because the
limiting birth law is uniform. Triangle-free designation
and the three closed triangle inequalities survive.
Independent conditional pair marks give
\(t(K_3,W)=0\), and the one-pair score
\(\frac14\mathbb E[p(d-b)]\) is continuous.
Prescribing the cut-equivalence class of \(W\) is a
closed condition on the marked laws by induced
prefix pattern identification; the set is nonempty
since one can sample designation with probability
\(W(x,y)\), assign uniform birth within its blocks,
and give originals the conservative tag \(\tau\).
The triangle-free support ensures each original-containing
triangle has a suffix edge. The compact-law maximum
\(V_W\) and upper semicontinuity invoked above therefore
follow, conditional on the stated standard representation
and graphon theorems.

For recovery sample independent vertex types and pair
marks from an attaining law and sort by birth. Every
sampled original comes before all suffix edges a.s.
and the sampled prefix is triangle-free. The comparison
\(p_e=1,\ b_e<b_f<d_e\) for two disjoint edges implies
survival of \(e\) even if a prospective witness uses an
endpoint of \(f\): all witness legs present by \(f\)
would have births at most \(b_f<d_e\), contrary to a
sampled triple constraint. Sorting any incident birth ties
does not affect this strict comparison.
For disjoint edges its probability is
\(\mathbb E[p(d-b)]=4V_W\) by independent disjoint
pairs and uniform birth. There are \((n)_4/4\)
ordered pairs of unordered disjoint edges. Two such
tests are independent unless their label sets overlap;
the number of potentially dependent pairs is \(O(n^7)\).
The normalized guaranteed count converges in probability
to \(V_W\). Finite pattern frequency variances similarly
vanish. The cut-convergence and count events therefore
have simultaneous positive probability for sufficiently
large \(n\) at each fixed tolerance.

Choose realizations at each sufficiently large size
with decreasing tolerances using fixed tolerance stages
and increasing size thresholds. The guaranteed count
lower implies \(\liminf Q_{H_n}(\pi_n)/n^4\ge V_W\).
The upper at the same cut limit already proved by
marked compactness gives
\[
 Q_{H_n}(\pi_n)/n^4\to V_W,\qquad
 Q^*(H_n)/n^4\to V_W .
\]
This produces *some* realizing prefixes, not recovery
for every sequence with the given limit. That distinction
is sufficient for both A1 reverse replay and the A3
fractional reduction. The additional independent
collision categories in A2.7 (5) are valid because
disjoint comparisons, original insertion credits and
pairs of distinct incident originals counted at their
later insertion are disjoint. The last expectation
uses \(\sum_v\binom{\deg_H(v)}2\), conditional
independence given the root type, and gives
\((n)_3\int f_W^2/2\). The insertion expectation is
\((n)_2\tau/2\). No arbitrary-field finite rate for
Betti is deduced from this designated finite estimate.

### 3.2 Exact finite lift and fractional passage

In the equal-block lift of a finite designated prefix,
an unordered distinct-class pair has ordered mass
\(\Delta=2/n^2\), and all repeated-class pairs together
have mass \(1/n\). Give each distinct-class pair its
own successive birth interval, internal repeated-class
pairs the final interval. For an original with finite
birth \(i_e\) and death \(j_e>i_e\), the conservative
tag \((j_e-1)\Delta\) is above the original birth
interval and no later than the maximum birth in every
triangle. With three distinct classes this follows
from the finite first-triangle index; with a repeated
class a within-class leg comes after all such tags.
Thus feasibility holds also on the repeated-type
positive-mass pairs. The expected conditional lifetime
is \((j_e-i_e-1/2)\Delta\); multiplying by
\(\Delta/4\) per class-pair gives exactly
\[
 V_{\rm lift}=\frac{Q_H(\pi)-h/2}{n^4}. \tag{DA.4}
\]
In particular there is no \(O(n^{-1})\) unspecified
sign in this lower for \(V_{W_H}\).

The A3 fractional argument
([FA.1–FA.4](../A3_FRACTIONAL_AUDIT.md)) is sound:
at prescribed mass \(\alpha_*\), on common pullbacks
the fixed-cut difference of edits has absolute value
at most \(2\|U-W\|_\square\) by its four rectangle
formula; this bound survives taking infima.
Cuts on enlarged fibers induce conditional membership
fractions which are realized by an independent
uniform coordinate on those fibers, permitted by
the common-extension convention. Thus prescribed
edit is genuinely cut-distance continuous.
For each fixed fractional \(W\), choose the realizing
finite prefixes just proved. Their binary equal-block
graphons converge to \(W\) in cut distance, so their
actual prescribed edits tend to that of \(W\).
By (DA.4) their optimized marked values have lower
limit at least \(V_W\); upper semicontinuity supplies
the other inequality. Therefore the *same* coefficient
and uniform small-radius binary upper transfer to every
fractional \(W\) in a slightly smaller neighborhood.
There is no need to control the binary positive support
radius or to sacrifice a mixed survival term.

More precisely, if a violating fractional sequence had
positive edits \(d_j\to0\), choose sufficiently late
binary approximants separately for each \(j\) with
edit error at most \(d_j^3\) and score error at most
\(d_j^3\). This is possible by the chosen realization
and (DA.4); the error need not be achieved at any
prespecified sample size. At the same positive binary
coefficient \(c\) the lower on the fractional deficit is
\(c(d_j-d_j^3)^2-d_j^3=(c-o(1))d_j^2\).
This contradicts any fixed coefficient violation.
The binary sequence for sharpness is itself fractional
admissible, so the sharp constant is unchanged.
Nothing in this passage assumes \(C=B_*\).

### 3.3 A2.7 (8)/(10) common-rank check

The separate support identity is also consistent.
The binary support \(S=1_{\{W>0\}}\) is triangle-free
because the nonnegative triangle integrand of \(W\)
is positive on precisely the support triangles.
For an arbitrary feasible marked law let \(a(x,y)\)
be its conditional minimum birth (essential
infimum). Conditional rules give \(W>0\) iff
\(a<\tau\) almost everywhere. The pair/triple inequalities
hold on each full product of the three conditional
closed supports for almost every triple of types:
failure of a closed inequality at support points
would give an open positive-probability violating
neighborhood, by conditional independence.
In particular for an original with \(d>b\), its
two other conditional minima must have maximum at
least \(d\) for a.e. third label.

Rank the unordered pair types in increasing order
of the conditional minimum, breaking its positive
mass ties on a common atomless realization by \(x+y\).
The latter has zero-area level lines, so conditional
tie CDFs are atomless; they fill exactly the
positive-mass rank intervals. The resulting symmetric
rank is uniform, and \(S\) is its initial segment
of mass \(s=\int S\). It is pointwise at least
the conditional minimum, because
\(\Pr(a<t)\ge\Pr(b<t)=t\). This is not a comparison
with an old realized birth, which can exceed the
new rank. Thus the new support blocker dominates
the old original tag \(d\) if \(d>b\), and also when
\(d=b\) since \(d<\tau\le s\le D_r\).
The comparison holds for almost every original mark
by the same triple Fubini argument.

Conversely at any actual support-first uniform rank,
sample designation with conditional probability \(W\);
fill the original birth interval \([0,\tau]\), unmarked
support interval \([\tau,s]\), and use the unchanged
rank outside the support. This gives a uniform marginal
clock. In any original-containing triple at least one
other pair lies outside the support, so the maximum
of the other two births equals the maximum of their
support ranks; the support blocker tag is feasible.
This realizes the value in (8) on that rank.
Applying the upper construction to an attaining
marked law proves both maximality and attainment
of (8). At a binary prefix one may simply use
the deterministic common rank; one does not thereby
show that all maximizers are deterministic.

Finally subtract common-rank scores in ordered units:
\[
 \mathcal V_S(r)-\mathcal V_W(r)
  =\tfrac14\left[\int(S-W)(D_r-s)+(s-\tau)^2/2\right].
\]
Adding the support regret and the original conditional
tag debit gives exactly (10) with all four terms
nonnegative. The conditional-tag debit refers to the
rank extracted from the actual input law, not a
different optimizer of \(S\). Since the support itself
cannot exceed \(C\), the square term gives binary
global maximizers as in A2.7, without proving any
identity of the global maximum with the biclique
benchmark. The fractional control and direct
support-loss coefficient limitation in the prior
A3 audit are consistent with this identity; the main
sharp transfer instead used the chosen binary
approximation of §3.2.

## 4. A1.6 II and III: quantifiers at shrinking edit and finite annuli

These sharp assertions still depend on A3's sharp continuum
local ratio theorem. Subject to that dependency, I identifies
\(V_W\) with \(\mathcal P_{\mathbb F}(W)\) for every triangle-free
limit \(W\), so the continuum local-ratio result transfers.

For the finite all-large-size sharp sequence choose
\(W_j\) with positive \(d_j=D_*(W_j)\to0\) whose limiting
ratio approaches \(c_*\). For each fixed \(j\), I and the
prescribed-edit continuity/rounding estimate of A1.6 (1)
give normal orders at **every** sufficiently large \(n\)
with field-uniform score error at most \(d_j^3\) and
finite actual edit error at most \(d_j^3\).
Take increasing thresholds \(N_j\to\infty\) at which
both conditions hold. The selection
\(j(n)=\max\{j:N_j\le n\}\) has \(j(n)\to\infty\).
The finite actual edits are positive eventually since
\(d_j-d_j^3>0\); their squared ratios to \(d_j^2\)
tend to one, and the score error divided by \(d_j^2\)
is at most \(d_j\to0\). The sharp quotient therefore
converges uniformly in the field on this single
sequence of orders. The proof chooses its own size
threshold for each \(j\); it is not an assertion
about every prescribed rate \(d_n\downarrow0\).

For clarity, write the continuum local infimum
\(m(\varepsilon)=\inf_{0<D_*(W)\le\varepsilon}
(B_*-V_W)/D_*^2\). Fix \(0<r<\varepsilon\).
For the lower limit of \(R_n^-\), choose finite
annulus orders and fields approaching that limit
on a subsequence whenever it is finite.
The ratios on a fixed annulus are uniformly bounded
below by simple boundedness of the normalized
Betti score, so a negative infinite limit there
cannot arise; a positive infinite limit is harmless.
Graphon compactness gives a further free-graph
cut limit \(W\), still triangle-free.
A1.6 (1) gives \(d_n=D_n(H_f)\to D_*(W)\in[r,\varepsilon]\).
The field-uniform upper of I now proves
\[
 \liminf_n R_n^-(r,\varepsilon)\ge m(\varepsilon).
\]
No shrinking denominator is divided into a finite
error at this step.

Conversely fix \(W\) with \(0<D_*(W)<\varepsilon\).
The normal recovery orders from I exist for all large
sizes, and for each \(r<D_*(W)\) they eventually lie
in this exact annulus by (1). Their uniform-in-field
limiting score gives
\[
 \limsup_n R_n^+(r,\varepsilon)
 \le (B_*-V_W)/D_*(W)^2 .
\]
The order-wise infimum/supremum over fields in the
definitions causes no issue: the upper uses one order
with a uniform field limit; the lower is uniform also
along sequences of chosen fields. As \(r\downarrow0\)
the annulus grows, so the infima and their lower/upper
limits are nonincreasing in that direction even
with the convention \(+\infty\) for empty annuli.
Take \(r\downarrow0\) first, then apply the upper to
the arbitrarily small sharp sequence \(W_j\) lying
strictly inside \(\varepsilon\). Since \(R_n^-\le R_n^+\),
the two iterated limits are squeezed between
\(m(\varepsilon)\) and \(c_*\). Finally
\(\varepsilon\downarrow0\) and the sharp continuum
theorem give the desired equality. No exchange of
the three noncommuting limit operations was used.

## 5. Independent exact checks and remaining scope

[verify_a3_1_audit.py](verify_a3_1_audit.py) and
[certificate](certificates/a3_1_audit.log) provide
independent finite controls:
* the integer witnessed/creator unit minors on actual
  normal orders and their survival under prime fields;
* actual auxiliary-helper normal replay, including
  templates with further free suffix edges, uneven
  clone classes, and exact count lower bounds;
* finite marked lift and common-rank support-loss
  algebra, checking repeated class triples and
  conservative tags;
* exact sampling proportions and diagonal quotient
  tolerances.

These checks verify the discrete algebra and
constructive bookkeeping, not the imported
continuum representation or the binary sharp
second-order comparison. The dependency audit
does not claim reciprocal review of other members'
new manuscripts, a Lean formalization, or a
resolution of the unrestricted global conjecture.
