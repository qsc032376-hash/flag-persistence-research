# Paper A · A3 · Complete independent local-modulus argument

Junqi research supplement, based on exact PR #40 head
4137a1fc5486cf01bda590045f4d826b36c94152.
All new results and audits are confined to the Junqi A3
workstream. This is an English proof supplement and dependency
assembly, not the formal Paper A manuscript. No claim about
A4–A7, global J1, or a reciprocal Qian approval is made.

## Main theorem

Let \(F\) be the complete-bipartite profile and its unique
smaller-side maximizer be \(k=\alpha_*\in(0,1/2)\). Put
\(B_*=F(k)\), \(K=-F''(k)>0\). For the A2.7 marked
designated-prefix envelope \(V_W\) and the genuine
unordered prescribed-cut edit \(D_*(W)=D_k(W)\),
\[
 \lim_{\epsilon\downarrow0}
 \inf_{\substack{W\ \text{triangle-free graphon}\\0<D_*(W)\le\epsilon}}
 \frac{B_*-V_W}{D_*(W)^2}
 =\frac{K}{2(1+K)}.
\]
The same limit holds over binary graphons alone. The
coefficient lies strictly between .1598167563505 and
.1598167563508. For each field, the A1.6 prescribed full
free-graph limit Betti envelope has the identical sharp
local modulus. Its finite annuli and selected all-size
normal-order realization have that coefficient in the
specific limit order of A1.6. None of these assertions
requires or proves the unrestricted equality \(C=B_*\).

The following proof chain states precisely how the established
complete-core/one-root theorems and A1/A2 representation theorems
enter. The linked proofs are part of this supplement or the
exact #40 parent, not missing future work. Arithmetic replays
test finite controls; the analytic arguments carry their
continuum and compactness statements.

## A3.1: dependencies and normalization

Use the A2.7 exchangeable marked envelope, its attainment at
a prescribed prefix, exact finite lift and selected finite
recovery. Use A1.6 for cut-continuity at a prescribed target
mass and fixed-free-limit Betti transfer. See the independent
[A3.1 dependency audit](A3_1_DEPENDENCY_AUDIT.md). The
complete-biclique score, smoothness near the unique maximum,
curvature and strict one-root equality conditions are inherited
analytic inputs. The previous audit rederived the required
reference path and checked the relevant equality classification;
none is replaced by a root sampling experiment. We use
unordered masses throughout, dividing A2's ordered pair
times by two. A score uses four labels, so passing from core
mass one to whole-graph mass multiplies the core-normalized
score by \((1+t)^{-4}\), not \((1+t)^{-2}\).

## A3.2: true fixed-gap geometry

For a binary graphon at positive target edit \(e\to0\),
choose a prescribed \(k\)-cut of cost at most \(e+e^3\).
Delete labels missing more than one fixed
\(\tau_0=10^{-54}\) of their opposite side, considered
as a choice of ordinary labels only, not deletion in
the physical filtration. Their mass is at most
\(2(e+e^3)/\tau_0\). Dense opposite neighborhoods
force the remaining two parts to have no internal
originals by triangle-freeness. Assign deleted vertices
missing at most \(\tau_0\) of either retained part to
its opposite, simultaneously. Passing both tests would
create a positive triangle fiber, so the assignment
has a single meaning almost everywhere. Same-side
absorbed/retained labels share opposite original
neighbors and cannot form internal originals.

The enlarged induced core is bipartite, with sufficiently
small maximum missing degree on each side. Normalize its
mass to one, with ordinary widths \(a,b=1-a\) and missing
cross area \(D\). The residual exceptional mass is \(t\)
in these units. Each residual label has fixed gaps
\(d_A\le a-\tau_0,\ d_B\le b-\tau_0\) and its original
root product satisfies \(d_A d_B\le D\) by missing
rectangle. The original graph may be nonbipartite and
contain arbitrary admissible exceptional-exceptional
original edges; they remain in the actual chronology.

Set
\[
 p_0=a/(1+t),\quad T=D+t,\quad
 h=|p_0-k|,\quad m=a-\overline d_A,\quad
 y=(D+tm)/(1+t)^2.
\]
Use \(tm=0\) at \(t=0\).
Then \(a\to k\), \(T+h=\Theta(e)\), and \(y\ge c_0T\)
for one fixed \(c_0>0\); the chosen fixed-gap threshold
does not shrink with the defect. The actual comparison
cut putting all residual vertices on the larger side
has exact cost
\[
 (D+tm+t\overline d_B)/(1+t)^2+I_E,
 \quad 0\le I_E\le t^2/[2(1+t)^2].
\]
Correcting its smaller-side mass to \(k\) costs at most
\(h(1-h)\). This gives an upper for the true infimum
\(e\), not an equality forced on that comparison cut.
All weighted geometric statements follow by nonnegative
triangle Fubini and \(xy\ge x+y-1\) on the unit square;
the binary chronology is transferred to fractional
graphons separately below. Detailed proof:
[A3.2](../A3_2.md); adversarial geometry check:
[A3.7 geometry audit](A3_7_GEOMETRY_AUDIT.md).

## A3.3: actual uniform root receipt

The arbitrary actual chronology decomposes into
\[
 P=(1+t)^4q=P_0+tJ+t^2P_2+O(t^3),
\]
counting distinct sampled labels by their memberships
in the ordinary or exceptional population. Sort
ordinary originals first in the original block if
needed, retaining every original and the full suffix;
this preserves total triangular-prefix credit. The
ordinary core quantity \(P_0\) may include early deaths
from exceptional witnesses. Let \(R=F(a)-D^2/2-P_0\).
The audited core and fill receipt gives
\[
 R\ge I_++I_-/2+.004X_D+\int Z_z\,d\sigma
\]
for each typical root \(z\), with actual internal
radius path, positive/negative inversions \(I_+,I_-\),
and actual delayed-fill integral \(X_D\). This is
one physical ordinary deficit, not a separate reserve
per witness. The per-root upper is uniform from above
at each fixed trim \(0<p<1\) along competitive sequences:
\[
 J_z\le J_f(Y)-[a-d_A(z)-4.3pa]D
          +o(D)+o(\sqrt R)+O_{p,\tau_0}(I+X_D).
\]
The selected-offender proof uses compact limiting
complete-core chronology; strict \(B\)-axis root loss
away from the full clone rules out positive limiting
\(B\)-degree only for an offending sequence, rather
than for every actual root at finite index. The fixed
\(A\)-degree gap then forces the partial-root contact
equality in the limit and uniform projected \(B\)
contact CDF. The actual order inside projected ties is
retained when integrating fills and contact events.
The early \(A\)-burst is charged against the true
original mass \(ab-D\), even if ordinary missing
pairs have already been filled. The signed excess is
paid by same-root unavailable rectangles and by the
actual shared inversion/fill reserve. The zero-radius
case avoids a division by radius; the terminal region
uses the endpoint path convergence, not an arbitrary
choice of trim. Detailed analytic proof:
[A3.3](../A3_3.md).

Averaging against the exceptional **probability** law
uses \(R\) once. It gives
\[
 J\le J_*+\sqrt{2I_f I_+}-(m-4.3pa)D
                +o(D)+o(\sqrt R)+O_{p,\tau_0}(R),
\]
where \(J_*=J_f(Y_*)\), \(I_f\) is the fixed
complete-reference sensitivity and \(I_+\le R\).
No additional charge from an independently chosen root
law or different core ranking is used.

## A3.4: uniform signed mixed term and actual double-root count

The actual optimal complete augmented split has fourth-power
score
\[
 (1+t)^4F(p_0)
 =F(a)+tJ_*+\tfrac12t^2(a+I_f)+O(t^3).
\]
The reference is the nested priority merge with new
larger-side vertices activated first. On the old core
its shifted boundary is
\[
 Y_t(x)=\frac{b-t+\sqrt{(b+t)^2-4G_a(x)}}2
      =Y_*(x)+t\,\frac{b-Y_*(x)}{2Y_*(x)-b}+O(t^2).
\]
The initial larger plateau has a positive margin,
so the expansion is uniform around the interior
optimal aspect. The derived strip-loss and contact-gain
formulas give the stated quadratic term and no hidden
root rearrangement.

It suffices to consider any order competing within
\(O(T^2)\) of that reference. Its bounded typed
coefficients give \(P_0\to B_*\); the common receipt
applies. Comparing the upper for J with the actual
reference first yields
\[
 R\le C_1t\sqrt R+C_2tR+C_3T^2,
 \quad\text{therefore }R=O(T^2)
\]
at fixed \(p,\tau_0\). Now the small root remainders
after multiplication by \(t\) are \(o(T^2)\), and
the sharp shared square is
\[
 -R+t\sqrt{2I_fI_+}
 \le -I_++t\sqrt{2I_fI_+}\le t^2I_f/2.
\]
The first coarse square is not the final bound: it
makes the error small enough for the sharp one.

When \(D/t\) is bounded, \(t>0\), competition forces
\(J\to4B_*\). Typed compactness using one common
reference mixture makes each positive type's birth
marginal atomless, so strict disjoint comparisons
pass to the same actual joint law. The actual root
equality face has all typical roots partial on A
and \(\overline d_B\to0\); no delayed full clone is
admissible under the fixed gap. All two-exception
endpoint placements, including possible exceptional
original edges, satisfy
\[
 P_2\le ab/2+(\overline d_A)^2/2+
       \overline d_A(a-\overline d_A)+o(1)
    =a/2-m^2/2+o(1).
\]
The first term combines both comparison orientations
in a common draw rather than pretending every
exceptional-exceptional pair is nonoriginal.
Two root originals against each other have at most
one direction of credit; positive core time after
all A contacts kills exceptional-exceptional originals,
and no E-A original is credited on a later E-B contact.
The actual complete reference and these constraints
attach to the same candidate typed chronology.

If \(D/t\to\infty\) then \(t^2=o(T^2)\), so bounded
\(P_2\) suffices without this equality-face conclusion.
If \(t=0\) the capped ordinary estimate is direct;
if \(D=0<t\) the bounded-ratio regime still applies.
When both are zero use the exact biclique score.
Subtracting the reference, retaining the actual early
mixed term and the same sharp square gives
\[
 (1+t)^4q-(1+t)^4F(p_0)
   \le -D^2/2-tmD-t^2m^2/2+4.3patD+o(T^2).
\]
Divide by \(T^2>0\), take the upper limit at each fixed
p and only then let \(p\downarrow0\), since
\(tD/T^2\le1/4\). Consequently
\[
 \boxed{(1+t)^4q\le(1+t)^4F(p_0)
          -(D+tm)^2/2+o(T^2).}
\]
The positive-part error is uniform along the stated
fixed-gap local domain; every hypothetical violation
would be competitive. Details: [A3.4](../A3_4.md)
and [A3.4 joint](../A3_4_JOINT.md). Boundary and
failure-mode checks: [A3.7 clock audit](A3_7_CLOCK_AUDIT.md).

## A3.5: matching actual binary sharp construction

Take whole-graph classes \(A,B,Z\) of sizes
\(a=k+\xi,\ b=1-k-\xi-r,\ r=K\xi/k\) for small
positive \(\xi\). Make only \(A\times B\) original,
with isolates Z. For every target side of mass k,
its intersection masses \(x,y,z\) yield exact cost
\[
 ab+k(1-k)-2kb+2bz+2(b-a)y+4xy.
\]
As \(a<b\), the extra terms are nonnegative and all
vanish exactly for target sides contained in A.
This checks arbitrary split isolates and common
atomless extensions, giving
\[
 D_*(W_\xi)=\xi+kr-\xi^2-\xi r
 =(1+K)\xi-(1+K/k)\xi^2.
\]
The physical order designates A-B first, then fills
A-Z as nonoriginal events, then copies the true
optimal complete biclique suffix on \(A\mid(B\cup Z)\),
placing Z first in the larger activation ranking.
The fill block contributes exact missed reference
prefix-plus-fill area \((ar)^2/2\);
the states then coincide. The larger pure initial
activation block contains the Z clique, so every
unavailable A-Z reference original is dead by internal
mass \(r^2/2\). The missing suffix area is at most
\(ar^3/2\). Thus
\[
 V_{W_\xi}\ge F(a)-(ar)^2/2-ar^3/2.
\]
The cubic remainder is uniform near \(k\), and Taylor
gives an upper quotient tending to \(K/[2(1+K)]\).
The unmodified finite fill order does not have the
smaller original designation as its actual free graph;
A1.6 helper construction is used for that transfer.
The full exact geometry, suffix, lifetime and finite
legal-order proof is [A3.5](A3_5.md).

## A3.6: coefficient, completeness and transfer

The signed upper and smoothness give
\(B_*-q\ge(Kh^2+y^2)/2+o(h^2)+o(T^2)\).
If \(T=o(h)\) then the true edit is at most \(h+o(h)\),
and the limiting lower ratio is at least \(K/2>c_*\).
In the remaining regime \(h=O(T)\), any sequence
violating a finite lower coefficient competes with
\(F(p_0)\) to \(O(T^2)\). In the bounded \(D/t\) regime
the root-face conclusion gives \(t\overline d_B=o(T)\);
when \(D/t\to\infty\) bounded degrees give the same
product estimate, and \(t=0\) is direct. Therefore
the actual comparison cut gives \(e\le h+y+o(T)\).
Because \(y\ge c_0T\), the signed remainder is
\(o((h+y)^2)\), and
\[
 Kh^2+y^2-\frac{K}{1+K}(h+y)^2
 =\frac{(Kh-y)^2}{1+K}\ge0.
\]
This bounds the actual \(D_*\) quotient from below by
\(c_*\) in the limit, after first dividing by the
positive comparison denominator. The binary example
of A3.5 supplies the opposite limit. All zero
denominators are explicitly excluded or handled before
division. Exact equality requires leading \(y=Kh\);
no classification of all attaining histories follows.

For each **fixed** weighted graphon with positive
target edit in the binary local radius, A2.7's chosen
recovering finite binary prefix and exact lift give
binary envelopes approaching it from below up to
vanishing error. A1.6 cut/edit continuity lets the
same binary neighborhood bound pass to this fixed
weighted graphon before decreasing the radius.
Hence the lower coefficient extends to fractional
graphons without any independent support-debit
quadratic loss, and the binary example already
implies the all-graphon upper. The [A3.6](A3_6.md)
proof provides the full case split, equality and
liminf/limsup arguments, exact numerical interval,
all-size diagonal and finite annuli over arbitrary
coefficient fields in the order prescribed by A1.6.
The all-size diagonal supplies a chosen sequence, not
a theorem at arbitrary rates \(D_n\downarrow0\).

## A3.7: audit and remaining boundaries

The #40 independent auditors found no substantive
defect under the explicitly stated analytic hypotheses.
This supplement rechecks the full chain adversarially,
including the independently constructed sharp family,
typed clocks, degree gap, actual cut denominator,
finite lift/recovery and field-uniform Betti transfer.
The proofs and exact readers have separate receipts;
no finite exhaustive search is used to infer a continuum
nonexistence claim.

Actual external peer document A3.5.1 at commit
751de6f487ed6ae3e5dcaed22aefc7ed63b24be6 was reviewed
in [the earlier exact edit review](../A3_7_EDIT_REVIEW.md).
The independent A3.5/A3.6 proofs here do not pretend
to be reviews of unpublished peer files. Reciprocal Qian
review of this new Junqi supplement is outstanding. See
[A3.7 status](A3_7_STATUS.md) for the explicit audit
and verification ledger. The local theorem is mathematically
distinct from the global extremal conjecture; J1 remains
paused/open, and no fixed-radius exact-coefficient or
formal verification claim is made.
