# A3.7 · Adversarial second audit of the root and mixed clocks

Baseline #40, commit 4137a1fc5486cf01bda590045f4d826b36c94152.

**Conclusion.** I found no fatal defect in A3.3/A3.4/A3.4-JOINT
under their stated fixed-gap, near-optimal-aspect, competitive-sequence
hypotheses and the upstream complete-core/one-root equality inputs.
This is not a new unconditional proof of those upstream inputs.
The checks below deliberately construct cases that break several
tempting stronger assertions: equal *projected* contact clocks do
not determine the two-root coefficient; shrinking degree gaps do
not give uniform equality chronology; filling all holes does not
remove the designated-original shortage. These are genuine
chronologies, not disconnected optimizer choices. They are compatible
with, and clarify the scope of, the audited statements.

## 1. A real counterexample to a tempting uniformity extension

Keep the actual complete optimal core A|B, of masses a=alpha_*,
b=1-a. Let an independent exceptional class of core-relative mass
t have all its original neighbors on A, of degree d=a-delta.
Put all its A contacts in place before the ordinary internal clock
starts, first the designated originals and then the missing A
contacts. Delay within-exception edges until the end. Choose a
fixed 0<r<y_0, where the optimal ordinary path has x=0 throughout
y<y_0. For the root contacts on B, make no contact before ordinary
radius y=r, then contact all B vertices of activation rank <=r
in a burst; contact all later B vertices at their activation.

The comparison keeps the core-only score exactly B_*: every B
contact is at or after ordinary activation, and thus no live
ordinary original has a root witness. At any positive core
internal time before y=r, the A side is untouched and every
designated root-to-A original survives. At y=r positive B
contact kills these originals. The deficit in ordinary-original
event credits, relative to the canonical fast root, is exactly

    integral_0^r a[(b-y)-(b-r)]dy = a r²/2.

The rescued root-original credit on early ordinary internal
events is exactly d r²/2. Hence the actual one-root score is

    J_z = 4B_* - (a-d) r²/2 = 4B_* - delta r²/2.

Nevertheless the root's projected C_B is zero up to y=r and
its supremum discrepancy from y is r. For example set delta=t³,
D=R=0, and let t->0. This sequence is competitive to order t²:
the first-order deficit t delta r²/2 is O(t⁴), and the other
coefficients are bounded. The conditional root contact clocks
do not converge uniformly to immediate activation.
At delta=0 this is the delayed perfect clone on the equality
face; its chronology is genuinely nonunique.

This demonstrates why the fixed rho>0 in A3.3 and A3.4-JOINT
cannot be silently removed, even when D=0 and the core is
exactly optimal. It is not a counterexample to those statements:
d<=a-rho fails when delta->0. Their uniform-offender reasoning
uses compactness only on roots with an actual fixed degree gap,
and their joint coefficient uses that gap to rule out this
delayed clone limit. A variable-gap proof would need a different
argument, such as the full stop-clock correction.

There is a related quantitative failure mode. If a radial
gain is g=M on [0,r] and zero elsewhere, its unweighted
integral is Mr and its weighted moment is Mr²/2. Their ratio
after square-root normalization is sqrt(2M), independent of r.
Thus the square-root estimate in A3.3 §5 gives little-oh of
sqrt(R) only because its supremum M tends to zero. A receipt
integral of order R alone is not enough. This last example is
an exact scalar extremal-control calculation, not claimed to
be a realizable root pathology under the fixed-gap hypotheses.

## 2. The common reference clock: two equal projected profiles
   with genuinely different P2

Take the actual complete core, split A into A1,A2 of masses
a r and a(1-r) for 0<r<1. Give exceptional types E1,E2
conditional masses p,1-p with 0<p<1. Designate E1-A1,
E2-A2 and E1-E2 as originals; ordinary A-B remains original.
No designated triangle exists: the two E original neighborhoods
on A are disjoint. Put the ordinary originals first and then
all exceptional originals. Consider two different admissible
suffix schedules:

    Order I:  fill E1-A2, then E2-A1.
    Order II: fill E2-A1, then E1-A2.

Fill the remaining nonoriginal E-E pairs next, all before
ordinary internal activity; complete the optimal ordinary path
and post E-B contacts at activation. In each E1-A2 fill,
order by an auxiliary continuous key on the E1 endpoint;
in E2-A1 use the E2 endpoint key. This is a single common
actual order: for a fixed A endpoint every positive initial
part of the fill has a positive mass of contacted opposite
E endpoints. Private tie refinements may keep the same
property, or the asymptotic finite ordering may insert one
E endpoint's entire fill row at a time. Thus the relevant
original triangle witnesses appear at the start of a fill,
in the essential-threshold/disjoint-comparison sense.

Both histories have the identical projected A contact law
(all at coordinate zero), the identical B activation law,
the identical core-only score, and the same rootwise J.
Everything about the ordinary internal path is identical.
In particular for a=alpha_* these are joint maximizing
one-root face histories even though their E-E original
patterns are nontrivial. Their exact P2 values differ.

Write

    U=p a r,            V=(1-p)a(1-r),
    U'=p a(1-r),        V'=(1-p)a r,
    d=U+V, h=ab.

These are conditional E-A original and fill masses. In
Order I the E2-A2 originals die as soon as the first fill
starts, using E1-E2 originals and newly present E1-A2
edges. E1-A1 originals survive throughout that first fill,
and die at the second fill start. Thus the original-fill
part of the E-A comparison is U U'=p² a² r(1-r).
Order II has the corresponding extra V V'=(1-p)² a²
r(1-r). All original-original prefix pair credits total
d²/2. The ordinary-vs-E-E pair category contributes h/2
in both orders, including designated E-E originals and
their inverse prefix comparisons. Positive ordinary
internal time kills all such E-E originals because every
root pair shares the now-complete A contacts. There are
no other P2 original/event types with positive credit.
Hence

    P2_I  = h/2 + d²/2 + p² a² r(1-r),
    P2_II = h/2 + d²/2 + (1-p)² a² r(1-r).

For p=2/3,r=1/3 the score difference is 2a²/27.
Both comply with the A3.4-JOINT upper because
U U',V V'<=d(a-d), but they refute any attempt to
compute the exact quadratic coefficient solely from
the projected unary CDFs or one-root maximizing profiles.
This is a stress case on the fixed-gap domain too.

The section also audits the typed-limit repair used in
A3.4-JOINT. At every t>0 all the nine ordered pair-type
birth marginals are dominated by the atomless original
global birth marginal, because all three type masses are
positive. After reranking by the mixture with each vertex
type probability 1/3, every type birth marginal is
dominated by nine times the new unconditional uniform
rank measure. This is a bound **independent of t**.
A CDF plateau in the old clock may collapse times,
but for a fixed old boundary c and a disjoint sampled
event birth B, the probability of equal new CDF values
is zero (the new birth marginal is atomless). Conditional
on the first pair's marks applies because the two
independent typed pair draws use disjoint vertex labels, and
the dissociated law has independent restrictions on
disjoint label sets. The same domination holds after
weak finite-pattern limits, so neither equality boundary
in the strict credited comparison carries mass. This
validates continuity of all six two-E placements together.
The original untyped birth clock, or the projected
core-internal clock, need not have this domination for
rare typed events. The two fill schedules above exhibit
exactly what would be lost by discarding that reference.

At the limiting partial-root face, a positive ordinary
internal coordinate s is genuinely positive even on the
initial B-only interval x=0. By continuity of the core
internal CDF there is a rational reference cut below the
event with positive coordinate. Both typical E endpoints'
entire A contact sets are already present there; a
designated E-E original has a positive common A witness
fiber. Restriction to its actual pair mark (original or
not) cannot increase the null failure set. Thus no E-E
original earns against an ordinary suffix event. Similarly
an E-B event at positive coordinate cannot credit a
different root's E-A original: before that rational
cut the latter root has positive B contact mass, and the
complete ordinary A-B cross gives witnesses. The atomless
B activation distribution excludes all such positive-mass
events at coordinate zero. These are actual comparison
constraints, not consequences of knowing d_B=0 alone.

## 3. Actual signed shortage survives when M=0

Take a capped bipartite ordinary core with a positive
missing designated cross mass D small enough to satisfy
both row/column bounds. For concreteness use a thin
missing rectangle with maximum row deficiency <=epsilon
and column deficiency <=1/8; send its dimensions to
zero as needed. An independent partial A-root class has
degree d_A<a, no B originals. Put ordinary originals first,
root originals second, fill all ordinary cross holes,
then insert all remaining root A contacts. Throughout
this segment no root B contacts, no ordinary internal
events and no E-E originals are present; the graph
at each stage is bipartite.

Every root A contact in this segment sees exactly the
designated ordinary original mass h-D, where h=ab.
The nonoriginal root A contacts occur after all ordinary
holes have been filled, so their *current* missing area
M=0. Their credit still cannot be h: filled nonoriginal
edges do not become designated originals. Root originals
are alive throughout the ordinary hole fills and earn
exactly d_A D against those actual events. Relative to
the complete-core early contact contribution ah, the
net one-root signed shortage on this segment is exactly

    a(h-D)+d_A D-ah = -(a-d_A)D.

After multiplying by t this is precisely -tmD for
m=a-d_A. Additional later contributions are not asserted
to vanish; the calculation isolates the disputed early
credit on one physical chronology. In particular
completion-first schedules do not erase the mixed term
by substituting M for D, and no sum over hypothetical
root contacts is used.

The A3.3 early convex estimate is consistent with this
example. For fixed 0<theta<1, using h-D rather than L
on (1-theta) of A early contacts charges
-(1-theta)aD+o(D); the retained M fee is at most
3.3theta aD, making -[1-4.3theta]aD+o(D).
The root-original actual fill contribution is at most
(d_A+d_B)D, with d_B=o(1) on the selected offending
subsequence. These are distinct comparison types; R
is not charged again to each root. If D=0 then both
terms vanish; the independent signed-delay payments
still handle the root's own original credits.

## 4. Independent exact reference formula without P2 guessing

The reference expansion A3.4-R can be obtained directly
from the complete-biclique integral, rather than counting
possible assignments of two new labels. Use masses a,b+t,
and put all new larger-side vertices first in its activation
order. Let h=ab. For sufficiently small t>0 the augmented
larger initial pool is followed by a tail before A starts;
on the projected old clock the A/B boundary is

    Y_t=(b-t+sqrt((b+t)^2-4G_a(x)))/2.

Indeed the larger priority at old radius y on this tail
is (t+y)(b-y); equivalence to the augmented optimal path
is valid uniformly near the aspect, with the first pure
B block bounded away from zero. The old smaller initial
pool and the old larger initial pool both stay intact
under projection, so no old pooling penalty appears.
In particular any old core path with this boundary has
its complete-core reward F(a)-I(Y_t), where I is the
full smoothed inversion count on Y_t.

Now compute the **actual augmented order** integral.
Its triangular prefix is (h+at)^2/2. In the initial
new-only clique, if z is its activation radius, the
integrand is a(b+t-z) z dz. Direct integration gives

    integral_0^t a(b+t-z) z dz = h t²/2 + a t³/6.

By the end of this clique all new-to-A originals are
dead a.e. (each positively ranked new vertex has
positive earlier internal neighbors). There is no
corresponding assertion about an isolated vertex at t=0.
For the rest of the path its larger radius is z=t+y,
the live original mass is exactly L=(a-x)(b-y), and
the internal clock increment is x dx+(t+y)dy.
Summing these exact integrals gives

    (1+t)^4 F(a/(1+t))
      = F(a)-I(Y_t)+t J_f(Y_t)+a t²/2+a t³/6.           (R-exact)

Here J_f(Y_t)=ah+integral L dy, and the t² coefficient
a/2=(a²+h)/2 results directly from the prefix and pure
new clique. This identity retains the actual early new
original credit through its order-t³ contribution.
Root deaths during the new clique do not contaminate
P2; their prefix-versus-new internal portion needs
three E endpoints.

Since b²-4G_a(x) is uniformly bounded away from zero
near alpha_*<1/2, the explicit square root gives
Y_t-Y_*=t v/w+O(t²) uniformly, with w=2Y_*-b>0 and
v=b-Y_*. For small positive t, Y_t>=Y_* and both
are on the descending B tail. The exact row strips
are w deltaY²/2+deltaY³/3 for the inversion cost
and v deltaY-deltaY²/2 for the contact gain. Thus
I(Y_t)=t² I_f/2+O(t³) and J_f(Y_t)=J_*+t I_f+O(t²).
Substitution into (R-exact) gives the desired
uniform reference coefficient (a+I_f)/2; no
independent root optimization is used. The accompanying
exact reader verifies the integral identity even for
arbitrary finite axis-step old radial paths (where
F(a)-I(Y_t) is replaced by the actual ordinary-only
path integral), independently of the square-root
Taylor or the optimal priority classification.

## 5. Scale audit, including zero and extreme ratios

At fixed theta and rho, put T=D+t, m=a-E d_A.
The actual common receipt and positive-row path gain
give a competitive upper of the form

    P - Reference <= -R + C t sqrt(R) + C' t R
                         + O(T²).

Constants depend on fixed theta,rho, not on t or D/t.
Since competition bounds the left side below by
-O(T²), choose t small so C'tR<=R/2, and apply
C t sqrt(R)<=R/4+C²t². Thus R=O(T²) before any
explicit use of t o(sqrt R). This order matters:
without the receipt comparison, R/T² may be large,
e.g. the abstract scale t=T, R=T has
t sqrt(R)=T^(3/2), larger than T². Uniform-root
little-oh at the wrong scale does not suffice.

After the coarse bound, t eta_1 D, t eta_2 sqrt(R),
t C'R and O(t³) are o(T²) for fixed theta. Complete
the sharp positive-row square using I_+<=R, with no
addition of separate root receipts. The result before
theta is sent to zero is

    - (D+tm)^2/2 +4.3theta a tD + o(T²).

On D/t bounded, the quantitative competition gives
J>=J_*−O(T²/t)=J_*−o(1), and the typed one-root face
argument applies. On D/t divergent, both tD and
t² are o(T²), so a bounded P2 suffices and there is
no need for strong equality chronology. On t=0,
D>0 the capped-core receipt gives the exact D²/2
loss directly. At D=t=0 the reference equals F(a)
and no normalized division is made. For a root with
D=R=0 but t>0, the per-root comparison uses
I=X_D=0, zero live/rectangle residue, and the strict
signed initial delays; it does not replace a
positive score excess by a qualitative zero limit.

The fixed-theta upper after division by T² has
remaining 4.3theta a tD/T² <=4.3theta a/4, so the
sequence limsup can first be taken at fixed theta
and only then theta->0. In particular theta need
not tend to zero faster than a vanishing degree
gap. That would invalidate the fixed-gap estimates.
The universal local positive-part modulus follows
by choosing a sequence with normalized excess
bounded below if the asserted modulus failed;
all competitive ratio regimes admit such
subsequence treatment.

## 6. What is audited rather than presumed

This audit rechecked same-order prefix normalization,
actual fill shortage, uniform offender selection,
typed conditional independence, rare event clocks and
the reference expansion. It does not formally reprove
Aldous-Hoover representation or the full deterministic
compact-limit transfer. Its minimal substantive
upstream mathematical inputs are:

1. The complete-core optimum and unique chronological
   radius path from BIPARTITE_OPTIMUM and
   CORE_ORDER_STABILITY; the uniform aspect neighborhood
   is strictly away from a=1/2.
2. The strict one-root gap and equality classification
   (EXCEPTIONAL_PROFILE_OPTIMIZATION §2–5), including
   degree zero and arbitrary conditional unary marks.
   I inspected its chronology and comparison argument;
   I have not supplied a separate full proof of the
   comparator construction and every rational gap therein.
   This is essential, not a label imported from a ledger.
3. The typed/dissociated marked representation, rooted
   finite sampling and strict comparison transfer from
   GRAPH_LIMIT_REDUCTION, HIGH_DEGREE_EXCEPTIONS and
   the corresponding A2.7 proof. The CDF and rare-type
   checks above verify the relevant extension once that
   representation is available.
4. A3.3's actual capped-core trim and inversion receipt;
   its detailed inequalities were independently checked
   previously and the adversarial cases above do not
   eliminate its fixed-gap or same-history hypotheses.

If any of these operative statements fails in the claimed
scope, the local proof needs repair; the exact controls
here cannot replace it. In particular this audit neither
proves global J1 nor claims a variable-gap local theorem
or an exact finite radius. It finds no failure in the
particular A3.3/A3.4 deductions under the stated inputs.
